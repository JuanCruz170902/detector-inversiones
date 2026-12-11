# Detector de oportunidades — 2026-12-11

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.75
- Dólar oficial: 1655.0
- Dólar MEP: 1659.1
- Dólar CCL: 1756.3
- Riesgo país (pb): 923.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 5.36

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| T15E7 | 27.14% | X29E7 | 1.49% | 1.9% |
| S29E7 | 28.05% | X29E7 | 1.49% | 1.96% |
| S16F7 | 28.67% | X29E7 | 1.49% | 2.0% |
| S26F7 | 28.72% | X29E7 | 1.49% | 2.0% |
| T30A7 | 31.15% | TZXA7 | 4.77% | 1.89% |
| T31Y7 | 32.76% | TZXY7 | 5.34% | 1.95% |
| T30J7 | 32.93% | TZX27 | 5.07% | 1.98% |
| S16L7 | 33.88% | TZX27 | 5.07% | 2.04% |
| TY30P | 31.92% | TXMJ0 | 7.46% | 1.72% |

## Soberanos en dólares

- AL30: TIR 15.62% · duration 1.63 · paridad 80.2% · precio USD 51.31
- GD30: TIR 13.43% · duration 1.66 · paridad 82.7% · precio USD 52.95
- AL29: TIR 12.84% · duration 1.23 · paridad 87.2% · precio USD 52.32
- GD29: TIR 11.5% · duration 1.24 · paridad 88.5% · precio USD 53.1
- AE38: TIR 15.53% · duration 3.96 · paridad 67.3% · precio USD 67.3
- AL35: TIR 14.55% · duration 5.0 · paridad 64.4% · precio USD 64.4
- AL41: TIR 14.27% · duration 5.15 · paridad 60.2% · precio USD 60.2
- GD35: TIR 13.18% · duration 5.06 · paridad 68.4% · precio USD 68.4
- GD38: TIR 12.93% · duration 4.16 · paridad 73.8% · precio USD 73.8
- GD41: TIR 12.77% · duration 5.33 · paridad 64.5% · precio USD 64.51
- GD46: TIR 11.88% · duration 5.69 · paridad 67.0% · precio USD 60.95

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.96% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.74% mensual vs 5.36% del último mes → cobertura barata.
- Brecha MEP/oficial 0.2%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 45171 VN | $ 59.951 | $ 48 |
| dollar_linked | D15E7 | 27 VN | $ 43.646 | $ 35 |
| cer | TZXY7 | 23102 VN | $ 29.975 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 16.322 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 403.344 sobre $ 400.000 aportados (+0.84%); mismos aportes en MEP: $ 390.025.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.96% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.74% mensual vs 5.36% del último mes → cobertura barata.
- Brecha MEP/oficial 0.2%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 33878 VN | $ 44.963 | $ 36 |
| hard_dollar | AL30 | 35 VN | $ 29.701 | $ 24 |
| cedears_etf | EEM | 1 acciones | $ 20.000 | $ 16 |
| cedears_etf | SPY | 1 acciones | $ 20.590 | $ 16 |
| liquidez | CAUCION/FCI MM |  | $ 34.654 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 400.607 sobre $ 400.000 aportados (+0.15%); mismos aportes en MEP: $ 390.025.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.96% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.74% mensual vs 5.36% del último mes → cobertura barata.
- Brecha MEP/oficial 0.2%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | XOM | 1 acciones | $ 28.200 | $ 23 |
| cedears | CVX | 1 acciones | $ 22.970 | $ 18 |
| tasa_fija | T31Y7 | 16939 VN | $ 22.481 | $ 18 |
| acciones_arg | GGAL | 4 acciones | $ 19.500 | $ 16 |
| acciones_arg | PAMP | 4 acciones | $ 17.830 | $ 14 |
| acciones_arg | BMA | 2 acciones | $ 19.000 | $ 15 |
| liquidez | CAUCION/FCI MM |  | $ 19.915 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 389.449 sobre $ 400.000 aportados (-2.64%); mismos aportes en MEP: $ 390.025.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Bonos soberanos | alcista: Ve divergencia entre el riesgo país y la fortaleza macro; la mejora política refuerza la tesis (2026-12-04) | en la propuesta moderada (AL30, TIR 15.62%) | sí |
| Merval USD (CCL) | alcista: Precios de activos argentinos rezagados frente a la macro, con oficialismo competitivo para 2027 (2026-12-04) | alertas de país: El dólar oficial subió 5.4% en el último mes | **no** |

## Alertas

- [ALTA] AAPL · investigación oficial: Apple Shares Probe Support as Signals Stay Cautious - TradingPedia
- [ALTA] NVDA · investigación oficial: Nvidia Stock Faces Export Probe And AI Project Funding Risks - Yahoo Finance
- [ALTA] NVDA · investigación oficial: Nvidia's Jensen Huang pay slashed to $1 amid SEC investigation - InvestmentNews
- [ALTA] NVDA · Salida o reemplazo del CEO según el 8-K: «Chief Executive Officer Compensation Jen-Hsun Huang, the Company&#8217;s President and Chief Executive Officer, resigned on November 11, 2026 due to his violati…» (8-K ítem 5.02)
- [ALTA] AMZN · fraude / irregularidades contables: Former Amazon Employee Pleads Guilty to $24M Invoice Fraud Scheme - edhat
- [ALTA] NVDA · investigación oficial: Nvidia saga continues as DOJ reportedly opens probe into Alice Huang - Mashable
- [ALTA] TSLA · investigación oficial: Tesla avoids recall of 2.2 million vehicles after federal acceleration probe - Austin American-Statesman
- [ALTA] AMD · fraude / irregularidades contables: AMD Investors Have Opportunity to Join Advanced Micro Devices, Inc. Fraud Investigation with SBS Law - StreetInsider
- [ALTA] WMT · fraude / irregularidades contables: Six face Florida fraud charges involving fake SNAP, EBT cards at Walmart - Florida Today
- [ALTA] WMT · investigación oficial: The Biz: Bad Bunny Leads Spotify Rankings; Goldenvoice, Coachella Sue Walmart; State AGs Probe LN Data Breach - Pollstar News
- [ALTA] WMT · fraude / irregularidades contables: Uthmeier announces charges against 6 in Walmart, Sam’s Club EBT fraud scheme - Florida’s Voice
- [ALTA] WMT · fraude / irregularidades contables: Florida AG: 6 charged in fraud scheme involving fake EBT cards at Walmart - WFLA
- [MEDIA] TSLA · rebaja de analistas: UBER Stock Nears Two-Year Low As Wells Fargo Warns Of Waymo, Tesla Competition — Downgrades Lyft
- [MEDIA] GLOBAL · VIX en 26.2: volatilidad alta (más de 25) (afecta: renta variable)
- [MEDIA] GLOBAL · VIX subió 42% en 5 ruedas (afecta: renta variable)
- [MEDIA] MX · El peso mexicano se debilita: +0.8% en 5 ruedas, +6.0% en un mes (afecta: MELI, WMT)
- [MEDIA] AR · El dólar oficial subió 5.4% en el último mes (afecta: AE38, AL29, AL30, AL35, AL41, ALUA, BBAR, BMA, BYMA, CEPU, COME, CRES, EDN, GD30, GD46, GGAL, LOMA, MELI, MIRG, PAMP, SUPV, TGNO4, TGSU2, TRAN, TXAR, VALO, YPFD)
- [MEDIA] AAPL · demandas: Apple iPhone lawsuit claim deadline: eligibility, settlement and payouts - Beinsure
- [MEDIA] META · regulación / multas: Why Is Meta Platforms (META) Under UK Antitrust Scrutiny Over AI Assistants? - Simply Wall St
- [MEDIA] TSLA · demandas: Tesla Settles Dry-Electrode Battery Lawsuit With Matthews International - BASENOR
- [MEDIA] TSLA · demandas: Tesla Model X Sudden Acceleration Lawsuit Alleges Vehicle Defects Caused Serious Crash Injuries - AboutLawsuits.com
- [MEDIA] AMD · rebaja de analistas: Advanced Micro Devices (NASDAQ:AMD) Shares Down 6.9% on Analyst Downgrade - MarketBeat
- [MEDIA] KO · rebaja de analistas: FTSE 100 movers: Coca-Cola HBC surges; Experian hit by downgrade - London South East
- [MEDIA] NVDA · demandas: Nvidia faces shareholder class-action lawsuit over CEO rehiring and alleged concealed affairs - KTVU
- [MEDIA] TSLA · demandas: Tesla fires worker who flagged supervisor’s AI stalking, lawsuit claims - Human Resources Director

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| BMA (Macro Bank Inc.) | 2024-12-31 20-F | – | 8% | – | último dato en la SEC: 2024-12-31 |
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 15.4 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
| XOM (Exxonmobil Holdings Corp) | 2026-09-30 10-Q | 10.2% | 15% | 16.5 | – |
- BMA: Banco Macro S.A.: precio objetivo a 12 meses sube a $99.67; potencial subida del 85% - TradingView (TradingView, 2026-12-11)
- BMA: El valor razonable de InvestingPro anticipó la caída del 37% de Banco Macro Por Investing.com - Investing.com España (Investing.com España, 2026-12-08)
- BMA: Banco Macro S.A.: precio objetivo a 12 meses sube a $99.67; potencial subida del 85% - TradingView (TradingView, 2026-12-11)
- CVX: Oil and gas industry reaps $1 trillion windfall from Iran war, Wood Mackenzie says (Yahoo Finance, 2026-12-10)
- CVX: Oil Prices Sink, Sending Chevron and Exxon Stocks Lower. There Are 2 Reasons Why. (Yahoo Finance, 2026-12-11)
- CVX: Should You Buy Chevron Stock At About $210? (Yahoo Finance, 2026-12-11)
- GGAL: Qué proyecta el grupo financiero de Costantini para acciones de Galicia - iProfesional (iProfesional, 2026-12-10)
- GGAL: Las acciones argentinas vuelan en la Bolsa, pero el riesgo país cruza una barrera clave - Rosario3 (Rosario3, 2026-12-09)
- PAMP: Las acciones de Pampa Energia caen a mínimos de 52 semanas en 60,04 dólares - Investing.com España (Investing.com España, 2026-12-08)
- PAMP: Con el aval de Energía, TGS sumará 4,5 millones de m³ diarios al Gasoducto Perito Moreno y Pampa se quedará con 4,3 millones para su planta de urea - Shale24 (Shale24, 2026-12-07)
- XOM: ExxonMobil Holdings (XOM) Wins Guyana Approval For New Border Offshore Block (Yahoo Finance, 2026-12-10)
- XOM: ExxonMobil Weighs Cepu Block Exit as Pertamina Eyes its Stake (Yahoo Finance, 2026-12-09)
- XOM: ConocoPhillips Stock Rallies 41% in a Year: Is It Time to Buy? (Yahoo Finance, 2026-12-09)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +48.3% | +45.6% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +86.3% | +71.3% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +41.7% | +82.3% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +48.3% | 23.1% | -14.5% | 2.09 | +45.6% | 1.57 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +40.8% | 21.9% | -19.6% | 1.86 | +45.6% | 1.57 |
| moderado_cedears_etf | 6m+12m / vol | +46.1% | 22.2% | -15.9% | 2.08 | +45.6% | 1.57 |
| moderado_cedears_etf | actual, top 5 | +60.9% | 20.3% | -12.3% | 3.0 | +71.3% | 2.13 |
| moderado_cedears_etf | actual, sin filtros | +45.4% | 24.6% | -14.4% | 1.84 | +45.6% | 1.57 |
| riesgoso_cedears | actual (12m) | +86.3% | 45.2% | -16.9% | 1.91 | +71.3% | 2.13 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.0% | 39.2% | -20.4% | 1.3 | +71.3% | 2.13 |
| riesgoso_cedears | 6m+12m / vol | +70.7% | 34.1% | -14.5% | 2.07 | +71.3% | 2.13 |
| riesgoso_cedears | actual, top 5 | +81.7% | 44.3% | -14.4% | 1.84 | +71.3% | 2.13 |
| riesgoso_cedears | actual, sin filtros | +85.9% | 45.7% | -16.9% | 1.88 | +71.3% | 2.13 |
| riesgoso_acciones_arg | actual (12m) | +41.7% | 63.1% | -50.7% | 0.66 | +82.3% | 1.32 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.3% | 51.6% | -58.2% | 0.51 | +82.3% | 1.32 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +82.3% | 1.32 |
| riesgoso_acciones_arg | actual, top 5 | +49.9% | 55.9% | -52.9% | 0.89 | +82.3% | 1.32 |
| riesgoso_acciones_arg | actual, sin filtros | +43.2% | 57.5% | -51.6% | 0.75 | +82.3% | 1.32 |

## Estado de fuentes

- argdatos_inflacion: ok
- argdatos_plazo_fijo: ok
- argdatos_dolares: ok
- argdatos_riesgo_pais: ok
- argdatos_bonos_cer: ok
- argdatos_letras: ok
- bcra_a3500_serie: ok
- bcra: ok
- data912_mep: ok
- calendario_balances: ok (nasdaq, 116 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 29 con noticias)
- alertas: ok (12 altas, 35 medias, 14 bajas)
- bcra_badlar_serie: ok
