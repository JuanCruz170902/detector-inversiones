"""Seguimiento de papeles y búsqueda de oportunidades.

Todo es genérico (para cualquier papel del universo): la cartera real del usuario NO está en este repo público.
El informe privado cruza este resultado con su cartera.

1. semaforo()      — estado de cada papel: ok / vigilar / revisar, con los motivos (tendencia, caída desde
                     máximos, momentum, alertas propias o de su país/sector).
2. sectores()      — momentum mediano por sector (config/exposicion.yaml) y mercados() por país/región
                     (config/universo.yaml → mercados): dónde hay crecimiento y dónde se enfría.
3. alertas_sector() — caída o suba fuerte de un sector en el día (mediana de la variación de sus papeles).
4. oportunidades() — (a) sectores y mercados en crecimiento: los 2 mejores por momentum de 3 meses (si suben
                         más de 5%), y los que aceleran (mejor momentum de 1 mes que de 3 meses, en positivo);
                     (b) corrección en tendencia: papel sobre su media de 200 ruedas, con momentum de 12 meses
                         positivo, RSI bajo (< 40) y sin alertas altas;
                     (c) papeles que entraron hoy al top del ranking y no estaban ayer.
Las reglas y umbrales están en config/perfiles.yaml → seguimiento.
"""
from __future__ import annotations

import math
import statistics

from . import alertas as AL

NOMBRES_SECTOR = {
    "bancos": "bancos", "tecnologia": "tecnología", "salud": "salud", "consumo": "consumo masivo",
    "consumo_discrecional": "consumo discrecional", "industria": "industria", "servicios_publicos": "servicios públicos",
    "materiales": "materiales", "mineria": "minería", "oro": "oro", "petroleo": "petróleo",
    "energia_ar": "energía argentina",
}
DEFAULT = {
    "caida_desde_max_vigilar": -0.12,   # caída desde el máximo de 6 meses
    "caida_desde_max_revisar": -0.20,
    "ret_1m_vigilar": -0.08,
    "rsi_oportunidad": 40,
    "sector_dia_media": -0.03,          # mediana de la variación diaria del sector
    "sector_dia_alta": -0.05,
    "sector_dia_suba": 0.04,
}


def _ok(x) -> bool:
    return x is not None and not (isinstance(x, float) and math.isnan(x))


def sectores_de(expo: dict) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for t, tags in expo.items():
        for s in tags or []:
            if s in NOMBRES_SECTOR:
                out.setdefault(s, []).append(t)
    return out


def semaforo(met: dict[str, dict | None], por_tk: dict[str, list[dict]], cfg: dict | None = None) -> dict[str, dict]:
    cfg = {**DEFAULT, **(cfg or {})}
    out = {}
    for t, m in met.items():
        if not m:
            continue
        motivos_v, motivos_r = [], []
        if m.get("sobre_sma200") is False:
            motivos_v.append("debajo de su media de 200 ruedas (tendencia bajista)")
        dd = m.get("dist_max_6m")   # distancia actual al máximo de 6 meses
        if _ok(dd) and dd <= cfg["caida_desde_max_revisar"] and m.get("sobre_sma200") is False:
            motivos_r.append(f"está {dd:.0%} debajo de su máximo de 6 meses y perdió la tendencia")
        elif _ok(dd) and dd <= cfg["caida_desde_max_vigilar"]:
            motivos_v.append(f"está {dd:.0%} debajo de su máximo de 6 meses")
        if _ok(m.get("ret_1m")) and m["ret_1m"] <= cfg["ret_1m_vigilar"]:
            motivos_v.append(f"bajó {m['ret_1m']:.0%} en el último mes")
        if _ok(m.get("ret_3m")) and _ok(m.get("ret_12m")) and m["ret_3m"] < 0 < m["ret_12m"]:
            motivos_v.append("el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo")
        for a in por_tk.get(t, []):
            txt = f"alerta {a['nivel']} ({a['tipo']}): {a['texto']}"
            if a["nivel"] == "alta" and a["tipo"] in ("evento", "noticia", "contable", "sector"):
                motivos_r.append(txt)
            elif a["nivel"] in ("alta", "media"):
                motivos_v.append(txt)
        estado = "revisar" if motivos_r else ("vigilar" if motivos_v else "ok")
        out[t] = {"estado": estado, "motivos": motivos_r + motivos_v,
                  **{k: (round(v, 4) if isinstance(v, float) and not math.isnan(v) else v)
                     for k, v in m.items() if k in ("precio", "fecha", "ret_1m", "ret_3m", "ret_12m", "rsi14",
                                                     "sobre_sma200", "max_dd_6m", "dist_max_6m", "vol_anual")}}
    return out


def sectores(met: dict[str, dict | None], expo: dict) -> list[dict]:
    out = []
    for s, tks in sectores_de(expo).items():
        ms = [(t, met[t]) for t in tks if met.get(t)]
        r3 = [m["ret_3m"] for _, m in ms if _ok(m.get("ret_3m"))]
        r1 = [m["ret_1m"] for _, m in ms if _ok(m.get("ret_1m"))]
        if len(r3) < 2:
            continue
        sobre = sum(1 for _, m in ms if m.get("sobre_sma200"))
        out.append({"sector": s, "nombre": NOMBRES_SECTOR[s], "n": len(ms),
                    "ret_1m": round(statistics.median(r1), 4) if r1 else None,
                    "ret_3m": round(statistics.median(r3), 4),
                    "en_tendencia": f"{sobre}/{len(ms)}",
                    "mejores": [t for t, m in sorted(ms, key=lambda x: -(x[1].get("ret_3m") or -9))[:3]]})
    return sorted(out, key=lambda x: -x["ret_3m"])


def mercados(met: dict[str, dict | None], mapa: dict[str, str], acciones_arg: list[str] | None = None) -> list[dict]:
    out = []
    for t, nombre in (mapa or {}).items():
        m = met.get(t)
        if m and _ok(m.get("ret_3m")):
            out.append({"mercado": nombre, "ticker": t, "ret_1m": _r(m.get("ret_1m")), "ret_3m": _r(m["ret_3m"]),
                        "ret_12m": _r(m.get("ret_12m")), "en_tendencia": m.get("sobre_sma200")})
    arg = [met[t] for t in acciones_arg or [] if met.get(t) and _ok(met[t].get("ret_3m"))]
    if len(arg) >= 3:
        med = lambda k: _r(statistics.median([m[k] for m in arg if _ok(m.get(k))]))  # noqa: E731
        out.append({"mercado": "Argentina (acciones, en pesos)", "ticker": "Merval*", "ret_1m": med("ret_1m"),
                    "ret_3m": med("ret_3m"), "ret_12m": med("ret_12m"),
                    "en_tendencia": sum(1 for m in arg if m.get("sobre_sma200")) > len(arg) / 2})
    return sorted(out, key=lambda x: -x["ret_3m"])


def _r(x):
    return round(float(x), 4) if _ok(x) else None


def alertas_sector(filas: list[dict], expo: dict, cfg: dict | None = None) -> list[dict]:
    """Movimiento fuerte de un sector en el día, con la variación de los paneles de BYMA (en pesos)."""
    cfg = {**DEFAULT, **(cfg or {})}
    var = {}
    for f in filas or []:
        t, v = f.get("symbol") or f.get("ticker"), f.get("pct_change", f.get("var_dia"))
        try:
            var[t] = float(v) / 100   # data912 da la variación en %
        except (TypeError, ValueError):
            continue
    out = []
    for s, tks in sectores_de(expo).items():
        vs = [var[t] for t in tks if t in var]
        if len(vs) < 2:
            continue
        med = statistics.median(vs)
        peor = min(tks, key=lambda t: var.get(t, 9))
        nom = NOMBRES_SECTOR[s]
        if med <= cfg["sector_dia_alta"]:
            out.append(AL.alerta("sector", "alta", s, f"Caída fuerte del sector {nom} hoy: {med:+.1%} mediana "
                                 f"({len(vs)} papeles; el peor {peor} {var[peor]:+.1%})", fuente="BYMA (data912)"))
        elif med <= cfg["sector_dia_media"]:
            out.append(AL.alerta("sector", "media", s, f"El sector {nom} cae hoy {med:+.1%} mediana "
                                 f"({len(vs)} papeles; el peor {peor} {var[peor]:+.1%})", fuente="BYMA (data912)"))
        elif med >= cfg["sector_dia_suba"]:
            out.append(AL.alerta("sector", "baja", s, f"El sector {nom} sube fuerte hoy: {med:+.1%} mediana "
                                 f"({len(vs)} papeles)", fuente="BYMA (data912)"))
    return out


def oportunidades(met: dict[str, dict | None], por_tk: dict[str, list[dict]], expo: dict,
                  top_hoy: list[str] | None = None, top_ayer: list[str] | None = None,
                  sec: list[dict] | None = None, mer: list[dict] | None = None, cfg: dict | None = None) -> list[dict]:
    cfg = {**DEFAULT, **(cfg or {})}
    out = []
    altas = {t for t, al in por_tk.items() if any(a["nivel"] == "alta" and a["tipo"] in ("evento", "noticia", "contable") for a in al)}
    # (a) sectores y mercados en crecimiento
    sec = sec if sec is not None else sectores(met, expo)
    for s in sec[:2]:
        if s["ret_3m"] > 0.05:
            mejores = [t for t in s["mejores"] if t not in altas]
            out.append({"tipo": "sector en crecimiento", "sujeto": s["nombre"], "tickers": mejores,
                        "texto": f"Sector {s['nombre']}: {s['ret_3m']:+.0%} en 3 meses (mediana), {s['en_tendencia']} papeles "
                                 f"en tendencia alcista. Mejores: {', '.join(mejores)}."})
    for s in sec[2:]:
        if s.get("ret_1m") and s["ret_1m"] > 0.04 and s["ret_1m"] > s["ret_3m"] / 3 * 1.5:
            out.append({"tipo": "sector que acelera", "sujeto": s["nombre"], "tickers": s["mejores"],
                        "texto": f"Sector {s['nombre']}: acelera en el último mes ({s['ret_1m']:+.0%}) frente a "
                                 f"{s['ret_3m']:+.0%} en 3 meses. Puede ser el comienzo de una tendencia."})
    for m in (mer or [])[:2]:
        if m["ret_3m"] > 0.05 and m.get("en_tendencia"):
            out.append({"tipo": "mercado en crecimiento", "sujeto": m["mercado"], "tickers": [m["ticker"]],
                        "texto": f"{m['mercado']}: {m['ret_3m']:+.0%} en 3 meses y en tendencia alcista "
                                 f"(medido en pesos, vía {m['ticker']})."})
    # (b) corrección dentro de una tendencia alcista
    for t, m in met.items():
        if not m or t in altas:
            continue
        if (m.get("sobre_sma200") and _ok(m.get("rsi14")) and m["rsi14"] < cfg["rsi_oportunidad"]
                and _ok(m.get("ret_12m")) and m["ret_12m"] > 0.10):
            out.append({"tipo": "corrección en tendencia", "sujeto": t, "tickers": [t],
                        "texto": f"{t} corrige (RSI {m['rsi14']:.0f}) pero sigue sobre su media de 200 ruedas "
                                 f"y sube {m['ret_12m']:+.0%} en 12 meses: posible punto de entrada."})
    # (c) entradas nuevas al top del ranking
    if top_hoy and top_ayer is not None:
        for t in top_hoy:
            if t not in top_ayer and t not in altas:
                out.append({"tipo": "nuevo en el top", "sujeto": t, "tickers": [t],
                            "texto": f"{t} entró hoy entre los mejores del ranking de momentum del detector."})
    return out
