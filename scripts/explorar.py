"""Relevamiento de fuentes para el sistema de alertas (corre en GitHub Actions)."""
import json
import os
from pathlib import Path

import requests

OUT = Path("docs/data/explorar")
OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": os.environ.get("SEC_USER_AGENT", "detector-inversiones research-bot"), "Accept-Encoding": "gzip, deflate"}
NAV = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36"}
res = {}


def probar(nombre, url, headers=NAV, fn=None, recorte=800, **kw):
    try:
        r = requests.get(url, headers=headers, timeout=(5, 20), **kw)
        res[nombre] = {"status": r.status_code, "bytes": len(r.content),
                       "muestra": fn(r) if fn and r.ok else r.text[:recorte]}
    except Exception as e:  # noqa: BLE001
        res[nombre] = {"error": str(e)[:300]}


def subm(r):
    rec = r.json()["filings"]["recent"]
    idx = [i for i, f in enumerate(rec["form"]) if f.startswith("8-K")][:6]
    return [{k: rec[k][i] for k in ("form", "filingDate", "items", "primaryDocument", "accessionNumber")} for i in idx]


probar("sec_nvda_8k", "https://data.sec.gov/submissions/CIK0001045810.json", UA, subm)
probar("sec_meli_8k", "https://data.sec.gov/submissions/CIK0001099590.json", UA, subm)
probar("fred_dgs10", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10", fn=lambda r: r.text[-300:])
probar("fred_hy", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=BAMLH0A0HYM2", fn=lambda r: r.text[-300:])
probar("fred_vix", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS", fn=lambda r: r.text[-300:])
probar("cboe_vix", "https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv", fn=lambda r: r.text[-300:])
probar("frankfurter", "https://api.frankfurter.app/latest?from=USD&to=BRL,MXN,CNY,CLP,EUR", fn=lambda r: r.json())
probar("frankfurter_serie", "https://api.frankfurter.app/2026-10-01..?from=USD&to=BRL", fn=lambda r: list(r.json().get("rates", {}).items())[-5:])
probar("bcra_reservas", "https://api.bcra.gob.ar/estadisticas/v4.0/Monetarias/1?limit=5", verify=False, fn=lambda r: r.json())
probar("gnews_alerta", "https://news.google.com/rss/search?q=Nvidia+CEO+investigation&hl=en-US&gl=US&ceid=US:en", recorte=600)
(OUT / "alertas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
print({k: v.get("status", v.get("error")) for k, v in res.items()})
