"""Research de IEB+ (informes de especialistas) como insumo del detector.

Los informes se leen desde la cuenta del usuario con el navegador de Claude: una tarea programada en su
computadora, solo lectura, actualiza docs/data/ieb_research.json. Acá se cruzan las visiones de los
especialistas con las señales del propio detector.

Formato de ieb_research.json:
{"actualizado": "...", "informes": [{"fecha", "tipo", "titulo", "autor", "resumen", "pdf",
  "vistas": [{"activo": "S&P 500", "sesgo": "alcista|rebote|bajista|neutral|cautela", "texto": "..."}]}]}

El sesgo es siempre sobre el PRECIO del activo: para el dólar, "alcista" = sube el dólar (favorece la cobertura).
"""
from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path

RUTA = Path(__file__).resolve().parent.parent / "docs" / "data" / "ieb_research.json"

# activo nombrado por IEB → cómo lo mira el detector
ACTIVOS = {
    "s&p 500": ("cedear", ["SPY"]), "sp500": ("cedear", ["SPY"]), "nasdaq 100": ("cedear", ["QQQ"]),
    "nasdaq100": ("cedear", ["QQQ"]), "dow jones": ("cedear", ["DIA"]), "russell 2000": ("cedear", ["IWM"]),
    "emergentes": ("cedear", ["EEM"]), "brasil": ("cedear", ["EWZ"]),
    "merval": ("acciones_arg", None), "merval usd (ccl)": ("acciones_arg", None), "merval pesos": ("acciones_arg", None),
    "acciones argentinas": ("acciones_arg", None), "bancos argentinos": ("acciones_arg", ["GGAL", "BMA", "BBAR", "SUPV"]),
    "energía argentina": ("acciones_arg", ["YPFD", "PAMP", "TGSU2", "CEPU", "VIST"]),
    "petróleo": ("cedear", ["XLE", "XOM", "CVX", "PBR"]),
    "bonos soberanos": ("hard_dollar", None), "bonos en dólares": ("hard_dollar", None),
    "tipo de cambio": ("dollar_linked", None), "dólar": ("dollar_linked", None), "dólar (tipo de cambio)": ("dollar_linked", None),
    "tasa fija": ("tasa_fija", None), "lecaps": ("tasa_fija", None), "cer": ("cer", None),
}
ACCIONES_AR = {"GGAL", "BMA", "BBAR", "SUPV", "YPFD", "PAMP", "TGSU2", "CEPU", "VIST", "TXAR", "ALUA", "LOMA", "CRES",
               "EDN", "BYMA", "COME", "TRAN", "VALO", "MIRG", "TGNO4"}
SESGO_NUM = {"alcista": 1, "rebote": 1, "bajista": -1, "cautela": -0.5, "neutral": 0}


def cargar() -> dict | None:
    if not RUTA.exists():
        return None
    return json.loads(RUTA.read_text(encoding="utf-8"))


def _postura_detector(clase: str, tickers: list[str] | None, res: dict) -> tuple[float, str]:
    """Postura del detector sobre un activo: +1 favorable, 0 neutral, −1 desfavorable, con explicación."""
    perfiles = res.get("perfiles", {})
    en_prop = {x["ticker"] for p in perfiles.values() for x in p["propuesta"]["posiciones"] if x.get("ticker")}
    sen = (res.get("curvas") or {}).get("senales") or {}
    if clase == "cedear" and tickers:
        filas = {}
        for p in perfiles.values():
            for b in ("cedears_etf", "cedears"):
                for r in p["candidatos"].get(b, []):
                    filas.setdefault(r["ticker"], r)
        vistos = [filas[t] for t in tickers if t in filas]
        if not vistos:
            return 0, "sin datos en el detector"
        aptos = [r for r in vistos if r.get("apto")]
        propuestos = [r["ticker"] for r in vistos if r["ticker"] in en_prop]
        mom = [r.get("ret_12m") for r in vistos if r.get("ret_12m") is not None]
        txt_mom = f"momentum 12m {sum(mom) / len(mom):+.0%}" if mom else "momentum s/d"
        if propuestos:
            return 1, f"en la propuesta ({', '.join(propuestos)}); {txt_mom}"
        if aptos:
            return 0.5, f"apto pero no propuesto; {txt_mom}"
        motivos = "; ".join(sorted({r.get('motivo_descarte') or '' for r in vistos} - {''}))[:80]
        return -1, f"descartado ({motivos}); {txt_mom}"
    if clase == "acciones_arg":
        props = [t for t in en_prop if t in ACCIONES_AR]
        if tickers:
            props = [t for t in props if t in tickers]
        al_pais = [a for a in res.get("alertas", []) if a.get("sujeto") == "AR" and a["nivel"] in ("alta", "media")]
        if al_pais:
            return -0.5, f"alertas de país: {al_pais[0]['texto'][:60]}"
        return (1, f"en la propuesta del perfil riesgoso ({', '.join(sorted(props))})") if props else (0, "no está en las propuestas")
    if clase == "hard_dollar":
        hd = [x for p in perfiles.values() for x in p["propuesta"]["posiciones"] if x.get("bucket") == "hard_dollar"]
        return (1, f"en la propuesta moderada ({hd[0]['ticker']}, TIR {hd[0].get('tir')}%)") if hd else (0, "sin posición")
    if clase == "dollar_linked":
        e = (sen.get("dl") or {}).get("estado")
        return {"barata": (1, "cobertura barata: el detector suma dollar linked"),
                "cara": (-1, "cobertura cara: el detector la reduce")}.get(e, (0, "cobertura en precio neutral"))
    if clase in ("tasa_fija", "cer"):
        pref = (sen.get("breakeven") or {}).get("prefiere")
        if pref == clase:
            return 1, f"el detector prefiere {clase.replace('_', ' ')} (breakeven)"
        if pref in ("tasa_fija", "cer"):
            return -1, f"el detector prefiere {pref.replace('_', ' ')}"
        return 0, "breakeven neutral"
    return 0, "sin equivalente en el detector"


def comparar(res: dict, dias: int = 10) -> dict | None:
    data = cargar()
    if not data:
        return None
    limite = (date.today() - timedelta(days=dias)).isoformat()
    recientes = [i for i in data.get("informes", []) if (i.get("fecha") or "") >= limite]
    filas = []
    for inf in recientes:
        for v in inf.get("vistas", []):
            clave = v["activo"].lower().strip()
            clase, tick = ACTIVOS.get(clave, (None, None))
            if clase is None and v["activo"].strip().isupper():      # ticker puntual de BYMA
                t = v["activo"].strip()
                clase, tick = ("acciones_arg" if t in ACCIONES_AR else "cedear"), [t]
            if clase is None:
                filas.append({**v, "fecha": inf["fecha"], "informe": inf["titulo"], "detector": "sin equivalente", "coincide": None})
                continue
            pd_, txt = _postura_detector(clase, tick, res)
            s = SESGO_NUM.get(v.get("sesgo", "neutral"), 0)
            if s * pd_ > 0:
                coincide = "sí"
            elif s * pd_ < 0:
                coincide = "no"
            else:
                coincide = "parcial"          # uno de los dos es neutral
            filas.append({**v, "fecha": inf["fecha"], "informe": inf["titulo"], "detector": txt, "coincide": coincide})
    # la vista más reciente por activo
    ultimas = {}
    for f in sorted(filas, key=lambda f: f["fecha"]):
        ultimas[f["activo"].lower()] = f
    return {"actualizado": data.get("actualizado"), "informes": data.get("informes", [])[:8],
            "comparacion": list(ultimas.values())}
