"""Sistema de alerta temprana.

Cuatro familias de alertas, cada una con nivel alta / media / baja:
1. eventos  — hechos relevantes oficiales de la SEC (8-K): salida del CEO, balances no confiables, cambio de
               auditor, quiebra, ciberataque, deterioros, deslistado.
2. noticias — titulares de los últimos días clasificados por palabras de riesgo (investigación, fraude, demanda,
               renuncia, recorte de proyecciones, rebaja de calificación...), en inglés y español.
3. contables — deterioro en los balances (Altman Z'', Piotroski F, calidad de ganancias, cobertura de intereses,
               dilución, caída de márgenes) calculado en empresas.py.
4. mercado / país — VIX, monedas emergentes (real, peso mexicano, yuan), riesgo país, brecha, reservas del BCRA,
               con la exposición de cada instrumento a cada país o sector (config/exposicion.yaml).

Uso:
    python -m src.alertas        # chequeo rápido intradiario: eventos, noticias de riesgo, mercado; avisa lo nuevo
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import requests
import yaml

from . import empresas as EMP
from . import fuentes as F
from .balances import a_eeuu

RAIZ = Path(__file__).resolve().parent.parent
RUTA = RAIZ / "docs" / "data" / "alertas.json"
ART = timezone(timedelta(hours=-3))
NIVELES = {"alta": 3, "media": 2, "baja": 1}

# ---------------------------------------------------------------- 1. eventos SEC (8-K)
ITEMS_8K = {
    "1.03": ("alta", "Quiebra o concurso preventivo"),
    "4.02": ("alta", "La empresa avisa que balances anteriores no son confiables (reexpresión)"),
    "3.01": ("alta", "Aviso de deslistado o incumplimiento de normas de cotización"),
    "2.04": ("alta", "Evento que acelera o incrementa una deuda"),
    "1.05": ("media", "Incidente de ciberseguridad relevante"),
    "4.01": ("media", "Cambio de auditor"),
    "2.06": ("media", "Deterioro (impairment) de activos"),
    "2.05": ("media", "Reestructuración: cierre de unidades o despidos"),
    "5.01": ("media", "Cambio de control de la empresa"),
    "5.02": ("baja", "Cambios en directorio o ejecutivos"),
    "1.02": ("baja", "Terminación de un contrato relevante"),
    "3.03": ("baja", "Cambio en derechos de los accionistas"),
}
RE_CEO = re.compile(r"(chief executive officer|\bCEO\b|chief financial officer|\bCFO\b)", re.I)
RE_SALIDA = re.compile(r"(resign|step(ped|s)? down|terminat|depart|separat|leave of absence|retire|removed)", re.I)


def eventos_sec(tickers: list[str], dias: int = 10) -> list[dict]:
    out = []
    limite = (date.today() - timedelta(days=dias)).isoformat()
    for t in tickers:
        t_us = a_eeuu(t)
        info = EMP.ciks().get((t_us or "").upper())
        if not info:
            continue
        cik = info[0]
        try:
            r = requests.get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json", headers=EMP.UA_SEC, timeout=20)
            r.raise_for_status()
            rec = r.json()["filings"]["recent"]
        except Exception:  # noqa: BLE001
            continue
        for i, form in enumerate(rec["form"]):
            if rec["filingDate"][i] < limite:
                break
            if not form.startswith("8-K"):
                continue
            items = [x.strip() for x in (rec["items"][i] or "").split(",") if x.strip()]
            url = (f"https://www.sec.gov/Archives/edgar/data/{cik}/{rec['accessionNumber'][i].replace('-', '')}/"
                   f"{rec['primaryDocument'][i]}")
            for it in items:
                if it not in ITEMS_8K:
                    continue
                nivel, texto = ITEMS_8K[it]
                if it == "5.02":
                    nivel, texto = _detalle_502(url, nivel, texto)
                out.append(alerta("evento", nivel, t, f"{texto} (8-K ítem {it})", fuente="SEC EDGAR",
                                  fecha=rec["filingDate"][i], link=url))
        time.sleep(0.12)
    return out


def _detalle_502(url: str, nivel: str, texto: str) -> tuple[str, str]:
    """Lee el 8-K: si en una MISMA oración se habla de la salida del CEO o del CFO, es alerta alta.
    Un nombramiento o una salida de un director es media/baja."""
    try:
        r = requests.get(url, headers=EMP.UA_SEC, timeout=20)
        txt = re.sub(r"<[^>]+>", " ", r.text)
        txt = re.sub(r"\s+", " ", txt)
        m = re.search(r"Item\s*5\.02(.{0,4000})", txt, re.I)
        tramo = m.group(1) if m else txt[:5000]
        oraciones = re.split(r"(?<=[.;])\s+", tramo)
        for o in oraciones:
            if RE_CEO.search(o) and RE_SALIDA.search(o) and not re.search(r"\bformer\b|\bprior\b|previously", o, re.I):
                cargo = "CEO" if re.search(r"chief executive officer|\bCEO\b", o, re.I) else "CFO"
                return "alta", f"Salida o reemplazo del {cargo} según el 8-K: «{o[:160].strip()}…»"
        if any(RE_SALIDA.search(o) for o in oraciones):
            return "media", "Renuncia o salida de un director o ejecutivo"
        if any(re.search(r"appoint|elected|named", o, re.I) for o in oraciones):
            return "baja", "Nombramiento de director o ejecutivo"
    except Exception:  # noqa: BLE001
        pass
    return nivel, texto


# ---------------------------------------------------------------- 2. noticias de riesgo
PALABRAS = [  # (patrón, nivel, etiqueta)
    (r"(accus|alleg|charg|indict|securities|accounting|imputad|acusad|denuncia).{0,30}(fraud|fraude)|fraud.{0,20}(charges|probe|investigation|allegations|scheme)|fraude contable|irregularidades contables|accounting irregular|restate[sd]? (its )?(financial|earnings|results)", "alta", "fraude / irregularidades contables"),
    (r"\b(SEC|DOJ|FTC|CNV)\b.{0,40}(probe|investigat|charges|subpoena|sanci)|investigaci[oó]n (penal|judicial|de la sec)|\bprobe\b|subpoena|indicted|imputad", "alta", "investigación oficial"),
    (r"bankrupt|chapter 11|quiebra|concurso preventivo|default|cesaci[oó]n de pagos|incumpl", "alta", "quiebra / default"),
    (r"short seller|short report|hindenburg|muddy waters", "alta", "informe de vendedores en corto"),
    (r"\b(CEO|chief executive|presidente ejecutivo|CFO)\b.{0,40}(resign|ousted|fired|steps? down|departs?|leave|renuncia|despid|deja el cargo)|(resign|ousted|fired|renuncia).{0,40}\b(CEO|CFO)\b", "media", "posible salida del CEO / CFO (verificar; si es oficial aparece en el 8-K)"),
    (r"guidance cut|cuts? (its )?(outlook|guidance|forecast)|lowers? (its )?(outlook|guidance|forecast)|profit warning|recorta (sus )?proyecciones|baja (su|sus) (pron[oó]stico|proyecci)", "media", "recorte de proyecciones"),
    (r"downgrade|rebaja (la )?calificaci|cut to (sell|underperform|neutral)|recomendaci[oó]n de venta", "media", "rebaja de analistas"),
    (r"lawsuit|class action|sued|demanda colectiva|demanda (millonaria|judicial)|juicio", "media", "demandas"),
    (r"antitrust|monopol|antimonopolio|regulator(s|y) (block|fine)|multa", "media", "regulación / multas"),
    (r"recall|retiro (del mercado|de productos)", "media", "retiro de productos"),
    (r"data breach|hack(ed|eo)|ciberataque|ransomware", "media", "ciberataque"),
    (r"layoffs?|despidos|job cuts", "baja", "despidos"),
    (r"tariff|aranceles|export (ban|controls)|controles a la exportaci|sanctions|sanciones", "media", "aranceles / sanciones"),
    (r"plunge|plummet|tumble|crash|se desploma|se derrumba|cae m[aá]s de", "baja", "caída fuerte de precio"),
]
PALABRAS_C = [(re.compile(p, re.I), n, e) for p, n, e in PALABRAS]
# estudios jurídicos que salen a buscar demandantes después de una caída: es ruido, no un hecho nuevo
# empresas cuyo nombre es una palabra común: la noticia tiene que referirse claramente a la empresa
AMBIGUOS = {
    "V": re.compile(r"Visa (Inc|Inc\.|Inc,|shares|stock|CEO|CFO|earnings|revenue|network|and Mastercard)|Visa's|NYSE: ?V\b|\(V\)|Mastercard and Visa", re.I),
    "META": re.compile(r"Meta (Platforms|shares|stock|CEO|earnings)|Meta's|Zuckerberg|Facebook|Instagram|WhatsApp|NASDAQ: ?META|\(META\)", re.I),
}
RE_ABOGADOS = re.compile(r"lead plaintiff|reminds investors|investor alert|shareholder alert|class action (lawsuit )?deadline|"
                         r"faruqi|rosen law|pomerantz|levi & korsinsky|bragar|claimsfiler|kessler topaz|bernstein liebhard|"
                         r"glancy|robbins geller|investors who lost|with losses", re.I)


def clasificar_titular(titulo: str) -> tuple[str, str] | None:
    if RE_ABOGADOS.search(titulo):
        return ("baja", "estudios jurídicos buscan demandantes (suele seguir a una caída)")
    mejor = None
    for rx, nivel, etiqueta in PALABRAS_C:
        if rx.search(titulo) and (mejor is None or NIVELES[nivel] > NIVELES[mejor[0]]):
            mejor = (nivel, etiqueta)
    return mejor


def noticias_riesgo(tickers: list[str], titulares_previos: dict[str, list] | None = None, dias: int = 3) -> list[dict]:
    """Busca en Google News titulares con palabras de riesgo por empresa, más los titulares ya relevados."""
    out = []
    for t in tickers:
        titulares = list((titulares_previos or {}).get(t) or [])
        t_us = a_eeuu(t)
        nombre = EMP.NOMBRES_AR.get(t_us or "", None) or (EMP.ciks().get((t_us or "").upper(), (0, t))[1] if t_us else t)
        nombre = re.sub(r"\b(inc|corp|corporation|co|ltd|sa|s\.a\.|holdings?|plc|group)\b\.?", "", nombre, flags=re.I).strip(" ,.")
        q = f'"{nombre}" (investigation OR fraud OR lawsuit OR resigns OR downgrade OR guidance OR probe OR investigación OR renuncia OR demanda)'
        try:
            hl = "es-419&gl=AR&ceid=AR:es-419" if t_us in EMP.NOMBRES_AR or t_us is None else "en-US&gl=US&ceid=US:en"
            titulares += EMP._rss(f"https://news.google.com/rss/search?q={requests.utils.quote(q)}&hl={hl}", 8, dias)
        except Exception:  # noqa: BLE001
            pass
        corto = nombre.split()[0] if nombre else t
        variantes = {corto, corto.upper(), corto.capitalize(), (t_us or t)}
        # sensible a mayúsculas a propósito: "Visa" (la empresa) no es "visa" (migratoria)
        rx_nombre = re.compile(r"\b(" + "|".join(re.escape(v) for v in variantes) + r")\b")
        vistos = set()
        for n in titulares:
            if not rx_nombre.search(n.get("titulo", "")):   # la noticia tiene que nombrar a la empresa
                continue
            if t_us in AMBIGUOS and not AMBIGUOS[t_us].search(n.get("titulo", "")):
                continue
            c = clasificar_titular(n.get("titulo", ""))
            clave = n.get("titulo", "")[:60]
            if c and clave not in vistos:
                vistos.add(clave)
                out.append(alerta("noticia", c[0], t, f"{c[1]}: {n['titulo']}", fuente=n.get("fuente"),
                                  fecha=n.get("fecha"), link=n.get("link")))
        time.sleep(0.3)
    return out


# ---------------------------------------------------------------- 3. contables
def contables(empresas: dict) -> list[dict]:
    out = []
    for t, e in (empresas or {}).items():
        for s in (e.get("salud") or {}).get("senales", []):
            nivel = s["nivel"] if EMP.reciente(e) else "baja"      # con datos viejos, solo informativo
            out.append(alerta("contable", nivel, t, s["texto"], fuente=f"SEC {e.get('formulario', '')} hasta {e.get('periodo_hasta')}",
                              fecha=e.get("ultimo_balance")))
    return out


# ---------------------------------------------------------------- 4. mercado y países
def vix() -> list[float]:
    r = requests.get("https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv", headers=EMP.NAV, timeout=20)
    r.raise_for_status()
    filas = list(csv.reader(io.StringIO(r.text)))[1:]
    return [float(f[4]) for f in filas[-30:]]


def monedas(dias: int = 40) -> dict[str, list[tuple[str, float]]]:
    desde = (date.today() - timedelta(days=dias)).isoformat()
    r = requests.get(f"https://api.frankfurter.app/{desde}..?from=USD&to=BRL,MXN,CNY", timeout=20)
    r.raise_for_status()
    rates = sorted(r.json()["rates"].items())
    return {m: [(d, v[m]) for d, v in rates if m in v] for m in ("BRL", "MXN", "CNY")}


PAIS_MONEDA = {"BRL": ("BR", "real brasileño"), "MXN": ("MX", "peso mexicano"), "CNY": ("CN", "yuan")}


def mercado(macro: dict | None = None, riesgo_pais_serie: list | None = None, reservas: list | None = None) -> list[dict]:
    out = []
    try:
        v = vix()
        u, hace5 = v[-1], v[-6]
        if u >= 30:
            out.append(alerta("mercado", "alta", "GLOBAL", f"VIX en {u:.1f}: pánico en Wall Street (más de 30)", fuente="CBOE"))
        elif u >= 25:
            out.append(alerta("mercado", "media", "GLOBAL", f"VIX en {u:.1f}: volatilidad alta (más de 25)", fuente="CBOE"))
        if hace5 and u / hace5 - 1 > 0.30:
            out.append(alerta("mercado", "media", "GLOBAL", f"VIX subió {u / hace5 - 1:.0%} en 5 ruedas", fuente="CBOE"))
    except Exception:  # noqa: BLE001
        pass
    try:
        for m, serie in monedas().items():
            if len(serie) < 21:
                continue
            u = serie[-1][1]
            d5, d20 = u / serie[-6][1] - 1, u / serie[-21][1] - 1
            pais, nombre = PAIS_MONEDA[m]
            # USD/moneda sube = la moneda local se devalúa
            if d5 > 0.06 or d20 > 0.10:
                out.append(alerta("pais", "alta", pais, f"Devaluación del {nombre}: {d5:+.1%} en 5 ruedas, {d20:+.1%} en un mes", fuente="BCE (Frankfurter)"))
            elif d5 > 0.03 or d20 > 0.06:
                out.append(alerta("pais", "media", pais, f"El {nombre} se debilita: {d5:+.1%} en 5 ruedas, {d20:+.1%} en un mes", fuente="BCE (Frankfurter)"))
            elif d5 < -0.04:
                out.append(alerta("pais", "baja", pais, f"El {nombre} se aprecia fuerte: {d5:+.1%} en 5 ruedas", fuente="BCE (Frankfurter)"))
    except Exception:  # noqa: BLE001
        pass
    # Argentina
    macro = macro or {}
    if riesgo_pais_serie and len(riesgo_pais_serie) > 6:
        s = sorted(riesgo_pais_serie, key=lambda x: x["fecha"])
        u, h5 = float(s[-1]["valor"]), float(s[-6]["valor"])
        if u / h5 - 1 > 0.20:
            out.append(alerta("pais", "alta", "AR", f"Riesgo país salta {u / h5 - 1:+.0%} en 5 ruedas ({h5:.0f} → {u:.0f} pb)", fuente="ArgentinaDatos"))
        elif u / h5 - 1 > 0.10:
            out.append(alerta("pais", "media", "AR", f"Riesgo país sube {u / h5 - 1:+.0%} en 5 ruedas ({h5:.0f} → {u:.0f} pb)", fuente="ArgentinaDatos"))
    if macro.get("dolar_oficial") and macro.get("dolar_mep"):
        b = macro["dolar_mep"] / macro["dolar_oficial"] - 1
        if b > 0.25:
            out.append(alerta("pais", "alta", "AR", f"Brecha cambiaria {b:.0%}", fuente="ArgentinaDatos"))
        elif b > 0.15:
            out.append(alerta("pais", "media", "AR", f"Brecha cambiaria {b:.0%}", fuente="ArgentinaDatos"))
    if reservas and len(reservas) > 15:
        s = sorted(reservas, key=lambda x: x["fecha"])
        u, h = s[-1]["valor"], s[max(0, len(s) - 21)]["valor"]
        if u / h - 1 < -0.08:
            out.append(alerta("pais", "alta", "AR", f"Reservas del BCRA caen {u / h - 1:.1%} en un mes (US$ {u:,.0f} M)", fuente="BCRA"))
        elif u / h - 1 < -0.04:
            out.append(alerta("pais", "media", "AR", f"Reservas del BCRA caen {u / h - 1:.1%} en un mes (US$ {u:,.0f} M)", fuente="BCRA"))
    if (macro.get("devaluacion_reciente_mensual") or 0) > 5:
        out.append(alerta("pais", "media", "AR", f"El dólar oficial subió {macro['devaluacion_reciente_mensual']:.1f}% en el último mes", fuente="BCRA"))
    return out


# ---------------------------------------------------------------- utilidades
def alerta(tipo, nivel, sujeto, texto, fuente=None, fecha=None, link=None) -> dict:
    fecha = fecha or date.today().isoformat()
    base = f"{tipo}|{sujeto}|{re.sub(r'[0-9.,%+-]', '', texto)[:80]}" if tipo in ("mercado", "pais", "contable", "sector") else f"{tipo}|{sujeto}|{texto[:120]}|{fecha}"
    return {"id": hashlib.sha1(base.encode()).hexdigest()[:12], "tipo": tipo, "nivel": nivel, "sujeto": sujeto,
            "texto": texto, "fuente": fuente, "fecha": fecha, "link": link}


def exposicion() -> dict[str, list[str]]:
    ruta = RAIZ / "config" / "exposicion.yaml"
    return yaml.safe_load(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}


def afectados(a: dict, expo: dict[str, list[str]]) -> list[str]:
    """Instrumentos alcanzados por una alerta de país o sector."""
    if a["tipo"] in ("pais", "mercado", "sector"):
        if a["sujeto"] == "GLOBAL":
            return ["renta variable"]
        return sorted(t for t, paises in expo.items() if a["sujeto"] in paises)
    return [a["sujeto"]]


def por_ticker(alertas: list[dict], expo: dict) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for a in alertas:
        for t in afectados(a, expo):
            out.setdefault(t, []).append(a)
    return out


def ordenar(alertas: list[dict]) -> list[dict]:
    vistos, unicas = set(), []
    for a in alertas:
        if a["id"] not in vistos:
            vistos.add(a["id"])
            unicas.append(a)
    unicas.sort(key=lambda a: a["fecha"] or "", reverse=True)          # más recientes primero
    return sorted(unicas, key=lambda a: -NIVELES[a["nivel"]])           # y por gravedad (orden estable)


def cargar() -> dict:
    return json.loads(RUTA.read_text(encoding="utf-8")) if RUTA.exists() else {"vistas": {}, "actuales": []}


def registrar(nuevas: list[dict], expo: dict) -> tuple[dict, list[dict]]:
    """Guarda las alertas actuales y devuelve las que no se habían visto antes (para avisar)."""
    est = cargar()
    ahora = datetime.now(ART).isoformat(timespec="minutes")
    primeras = []
    for a in nuevas:
        a["afecta"] = afectados(a, expo)
        if a["id"] not in est["vistas"]:
            est["vistas"][a["id"]] = ahora
            primeras.append(a)
        a["vista_desde"] = est["vistas"][a["id"]]
    # olvidar ids de más de 60 días
    limite = (datetime.now(ART) - timedelta(days=60)).isoformat()
    est["vistas"] = {k: v for k, v in est["vistas"].items() if v >= limite}
    est["actuales"] = ordenar(nuevas)
    est["actualizado"] = ahora
    RUTA.parent.mkdir(parents=True, exist_ok=True)
    RUTA.write_text(json.dumps(est, ensure_ascii=False, indent=1), encoding="utf-8")
    return est, primeras


def tickers_seguidos() -> list[str]:
    """Universo de renta variable + posiciones de la prueba semanal + propuestas del día."""
    universo = yaml.safe_load((RAIZ / "config" / "universo.yaml").read_text(encoding="utf-8"))
    tick = list(universo["cedears"]) + list(universo["acciones_arg"])
    for ruta in ("prueba_semanal.json", "latest.json"):
        p = RAIZ / "docs" / "data" / ruta
        if p.exists():
            d = json.loads(p.read_text(encoding="utf-8"))
            for c in (d.get("carteras") or {}).values():
                tick += [x["ticker"] for x in c["posiciones"]]
            for pf in (d.get("perfiles") or {}).values():
                tick += [x["ticker"] for x in pf["propuesta"]["posiciones"] if x.get("ticker")]
    etfs = set(universo.get("cedears_etf", [])) | {"XLE", "XLF"}
    return [t for t in dict.fromkeys(tick) if t and "/" not in t and t not in etfs and not re.match(r"^[A-Z]\d{2}[A-Z]\d$|^(AL|GD|AE|TZX|TX)", t)]


def _cfg_seguimiento() -> dict:
    p = yaml.safe_load((RAIZ / "config" / "perfiles.yaml").read_text(encoding="utf-8"))
    return p.get("seguimiento", {})


def chequeo_rapido() -> tuple[dict, list[dict]]:
    """Corrida intradiaria: eventos SEC, noticias de riesgo y mercado/país. Conserva las contables del día."""
    tick = tickers_seguidos()
    previo = cargar()
    contables_previas = [a for a in previo.get("actuales", []) if a["tipo"] == "contable"]
    macro, rp, res = {}, None, None
    latest = RAIZ / "docs" / "data" / "latest.json"
    if latest.exists():
        macro = json.loads(latest.read_text(encoding="utf-8")).get("macro", {})
    try:
        rp = F._get(F.ARGDATOS + "/finanzas/indices/riesgo-pais")[-30:]
    except Exception:  # noqa: BLE001
        pass
    try:
        res = F.bcra_serie(1, 45)
    except Exception:  # noqa: BLE001
        pass
    sector, precios = [], {}
    try:
        from . import seguimiento as SEG   # import local: seguimiento importa este módulo
        filas = F.panel("cedears") + F.panel("acciones")
        sector = SEG.alertas_sector(filas, exposicion(), _cfg_seguimiento())
        universo = yaml.safe_load((RAIZ / "config" / "universo.yaml").read_text(encoding="utf-8"))
        seguidos = set(exposicion()) | {t for k in ("cedears_etf", "cedears", "acciones_arg", "radar") for t in universo.get(k, [])}
        filas = [f for f in filas if f.get("symbol") in seguidos]
        try:   # renta fija en pesos (sin las especies en dólares)
            filas += [f for f in F.panel("letras") + F.panel("bonos") if not str(f.get("symbol", "")).endswith(("D", "C"))]
        except Exception:  # noqa: BLE001
            pass
        for f in filas:   # precio y variación del día (en %), para el seguimiento de la cartera (privado)
            t, c = f.get("symbol"), f.get("c")
            if t and c:
                precios[t] = {"precio": c, "var_dia": f.get("pct_change")}
    except Exception:  # noqa: BLE001
        pass
    nuevas = eventos_sec(tick) + noticias_riesgo(tick) + mercado(macro, rp, res) + sector + contables_previas
    est, primeras = registrar(nuevas, exposicion())
    if precios:
        est["precios_dia"] = {"hora": datetime.now(ART).isoformat(timespec="minutes"), "precios": precios}
        RUTA.write_text(json.dumps(est, ensure_ascii=False, indent=1), encoding="utf-8")
    return est, primeras


def texto_aviso(primeras: list[dict], minimo: str = "media") -> str | None:
    relevantes = [a for a in primeras if NIVELES[a["nivel"]] >= NIVELES[minimo]]
    if not relevantes:
        return None
    L = []
    for a in ordenar(relevantes)[:15]:
        icono = {"alta": "🔴", "media": "🟠", "baja": "⚪"}[a["nivel"]]
        af = ", ".join(a.get("afecta") or [])[:120]
        linea = f"- {icono} **{a['sujeto']}** · {a['texto']}"
        if af and af != a["sujeto"]:
            linea += f" — afecta: {af}"
        if a.get("link"):
            linea += f" ([fuente]({a['link']}))"
        L.append(linea)
    return "\n".join(L)


if __name__ == "__main__":
    est, primeras = chequeo_rapido()
    aviso = texto_aviso(primeras)
    print(f"{len(est['actuales'])} alertas vigentes, {len(primeras)} nuevas")
    if aviso:
        (RAIZ / "aviso.md").write_text(aviso, encoding="utf-8")
        print(aviso)
    sys.exit(0)
