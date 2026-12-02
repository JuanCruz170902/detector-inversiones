# Detector de oportunidades — 2026-12-02

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.52
- Dólar oficial: 1630.0
- Dólar MEP: 1668.4
- Dólar CCL: 1752.6
- Riesgo país (pb): 985.0
- Inflación esperada mensual (%): 1.66
- Devaluación A3500 último mes (%): 5.0

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| T15E7 | 25.4% | X29E7 | -0.09% | 1.91% |
| S29E7 | 26.51% | X29E7 | -0.09% | 1.99% |
| S16F7 | 0.4% | X29E7 | -0.09% | 0.04% |
| S26F7 | 27.61% | X29E7 | -0.09% | 2.06% |
| T30A7 | 30.42% | TZXA7 | 2.71% | 2.01% |
| T31Y7 | 31.14% | TZXA7 | 2.71% | 2.06% |

## Soberanos en dólares

- AL30: TIR 17.78% · duration 1.63 · paridad 77.5% · precio USD 49.594
- AL29: TIR 15.42% · duration 1.24 · paridad 84.5% · precio USD 50.71
- GD30: TIR 15.26% · duration 1.66 · paridad 80.3% · precio USD 51.39
- GD29: TIR 13.98% · duration 1.25 · paridad 85.8% · precio USD 51.51
- AE38: TIR 16.38% · duration 3.92 · paridad 65.2% · precio USD 65.15
- AL35: TIR 15.34% · duration 4.99 · paridad 62.0% · precio USD 62.0
- AL41: TIR 14.76% · duration 5.12 · paridad 58.7% · precio USD 58.69
- GD35: TIR 13.98% · duration 5.05 · paridad 65.8% · precio USD 65.82
- GD38: TIR 13.92% · duration 4.1 · paridad 71.0% · precio USD 70.97
- GD41: TIR 13.52% · duration 5.26 · paridad 62.1% · precio USD 62.11
- GD46: TIR 12.86% · duration 5.52 · paridad 63.7% · precio USD 57.87

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.68% mensual vs esperada 1.66%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 1.65% mensual vs 5.00% del último mes → cobertura barata.
- Brecha MEP/oficial 2.4%.
- Riesgo país 985 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 65329 VN | $ 69.817 | $ 183 |
| tasa_fija | T31Y7 | 45164 VN | $ 59.842 | $ 156 |
| dollar_linked | D15E7 | 37 VN | $ 59.311 | $ 155 |
| liquidez | CAUCION/FCI MM |  | $ 10.535 | $ 0 |

Paper trading: valor $ 402.091 sobre $ 400.000 aportados (+0.52%); mismos aportes en MEP: $ 392.211.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.68% mensual vs esperada 1.66%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 1.65% mensual vs 5.00% del último mes → cobertura barata.
- Brecha MEP/oficial 2.4%.
- Riesgo país 985 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 37331 VN | $ 39.896 | $ 104 |
| tasa_fija | T31Y7 | 30109 VN | $ 39.894 | $ 104 |
| hard_dollar | AL30 | 48 VN | $ 39.298 | $ 103 |
| cedears_etf | EEM | 1 acciones | $ 20.780 | $ 130 |
| cedears_etf | SPY | 1 acciones | $ 21.450 | $ 134 |
| liquidez | CAUCION/FCI MM |  | $ 38.107 | $ 0 |

Paper trading: valor $ 400.868 sobre $ 400.000 aportados (+0.22%); mismos aportes en MEP: $ 392.211.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.68% mensual vs esperada 1.66%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 1.65% mensual vs 5.00% del último mes → cobertura barata.
- Brecha MEP/oficial 2.4%.
- Riesgo país 985 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | XOM | 1 acciones | $ 28.680 | $ 179 |
| cedears | CVX | 1 acciones | $ 23.600 | $ 147 |
| cedears | PBR | 1 acciones | $ 29.520 | $ 184 |
| tasa_fija | T31Y7 | 22582 VN | $ 29.921 | $ 78 |
| acciones_arg | GGAL | 5 acciones | $ 22.938 | $ 143 |
| acciones_arg | BMA | 2 acciones | $ 17.840 | $ 111 |
| liquidez | CAUCION/FCI MM |  | $ 46.658 | $ 0 |

Paper trading: valor $ 390.426 sobre $ 400.000 aportados (-2.39%); mismos aportes en MEP: $ 392.211.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | rebote: Frenó la caída en 1.232,3 USD y rebotó en la semana (2026-11-30) | en la propuesta del perfil riesgoso (BMA, GGAL) | sí |
| Merval pesos | bajista: Perforó el soporte de 82.000-80.000 puntos (retroceso del 61,8%) (2026-11-25) | en la propuesta del perfil riesgoso (BMA, GGAL) | **no** |
| S&P 500 | rebote: Baja desde 7.844 hasta 6.882; desde ahí fuerte recuperación en curso (2026-11-30) | en la propuesta (SPY); momentum 12m +28% | sí |
| Nasdaq 100 | rebote: Frenó en 24.910 (máximo 31.360) y rebota (2026-11-30) | apto pero no propuesto; momentum 12m +29% | sí |
| Petróleo | neutral: WTI en 82,46 (2026-11-27) | en la propuesta (XOM, CVX, PBR); momentum 12m +57% | parcial |
| Bonos soberanos | cautela: El contexto internacional golpeó a la deuda soberana (2026-11-27) | en la propuesta moderada (AL30, TIR 17.78%) | **no** |
| Dólar (tipo de cambio) | alcista: Presión sobre el tipo de cambio por el contexto internacional (2026-11-27) | cobertura barata: el detector suma dollar linked | sí |

## Alertas

- [ALTA] AAPL · investigación oficial: Media Research Center renews call for FTC investigation into Apple News - Mezha.net
- [ALTA] NVDA · investigación oficial: Nvidia counsel Teter sits for Capitol Hill grilling as lawmakers probe Huang spy scandal - CNBC
- [ALTA] NVDA · investigación oficial: DOJ Subpoenas Nvidia in Criminal Investigation Into Chip Smuggling to China - Law Commentary
- [ALTA] NVDA · investigación oficial: Nvidia subpoenaed by Justice Department as part of investigation into alleged China AI chip smuggling: Sources - ABC News - Breaking News, Latest News and Videos
- [ALTA] NVDA · investigación oficial: U.S. prosecutors subpoenaed Nvidia as witness in China chip-smuggling probe - Quartz
- [ALTA] NVDA · investigación oficial: US Justice Department send subpoenas to Nvidia for help with probe into chip smuggling to China - The Jerusalem Post
- [ALTA] AMD · investigación oficial: NVIDIA Falls 3% as DOJ Subpoenas It in China Chip-Smuggling Probes; Intel Slips 3% Despite Topping a $5B Custom Chip Run Rate, AMD Dips
- [ALTA] BABA · fraude / irregularidades contables: Alibaba faces a securities-fraud class action alleging it misrepresented export-control risks tied to Megaspeed. - Pluang
- [ALTA] NVDA · investigación oficial: California attorney general says he'll pursue Nvidia probe, with or without a Trump pardon for Jensen Huang - CBS News
- [ALTA] NVDA · investigación oficial: Rubio indicates ongoing probe into Nvidia chip diversion to Chinese entities - The Hill
- [ALTA] BABA · fraude / irregularidades contables: BABA Shareholder Notice: Alibaba Investors that Suffered Losses are Reminded of the January 19 Deadline in the Pending Securities Fraud Class Action - PR Newswire
- [ALTA] BABA · investigación oficial: Megaspeed's $13.3-bn AI trail: China links, Alibaba deals, Nvidia chips and a widening US probe - The Times of India
- [MEDIA] AAPL · demandas: Apple lawsuit claims OpenAI stole 481 trade secrets to power its hardware push: 'This is the tip of the iceberg' - Yahoo Finance
- [MEDIA] JNJ · recorte de proyecciones: Why Did Johnson & Johnson (NYSE:JNJ) Cut Its Outlook for Ollin Deal? - Kalkine Media
- [MEDIA] WMT · aranceles / sanciones: Trump Says “Don’t Let the Dummies Fool You” on Tariffs. Walmart Gets Until February
- [MEDIA] WMT · demandas: Coachella Valley Music Festival files lawsuit against 'serial infringer' Walmart: docs - WKRC
- [MEDIA] BRKB · demandas: California lawsuit accuses Berkshire Hathaway-owned truck stop company of gas price manipulation - KCRA
- [MEDIA] AAPL · demandas: U.S. banks lawsuit over Apple Pay fees remains class action case - AppleInsider
- [MEDIA] AMZN · demandas: Perplexity fends off some claims in Amazon lawsuit over AI shopping agents - Reuters
- [MEDIA] AMZN · rebaja de analistas: Amazon's AWS Is Growing AT 39% YoY, But It Is Losing Market Share (Rating Downgrade) - Seeking Alpha
- [MEDIA] AMZN · demandas: Electric Heating Pad Lawsuit Alleges Amazon Sold Defective Product That Caused Third-Degree Burns - AboutLawsuits.com
- [MEDIA] WMT · demandas: Judge weighs arguments over lawsuit against Walmart in Crocker family abuse case - WTOC
- [MEDIA] TSLA · demandas: Tesla, Hertz and Uber sued over US$4.2 billion EV deal - Drive Tesla Canada
- [MEDIA] CVX · rebaja de analistas: Chevron: Profit Levels Are Likely Peaking Despite Strong Production Numbers (Downgrade) - Seeking Alpha
- [MEDIA] NVDA · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| BMA (Macro Bank Inc.) | 2024-12-31 20-F | – | 8% | – | último dato en la SEC: 2024-12-31 |
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 15.9 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PBR (Petrobras - Petroleo Brasileiro Sa) | 2025-06-30 20-F | 16.0% | 19% | – | ventas -14% interanual; último dato en la SEC: 2025-06-30 |
| XOM (Exxonmobil Holdings Corp) | 2026-09-30 10-Q | 10.2% | 15% | 16.9 | – |
- BMA: Datos clave: Los préstamos de Banco Macro caen un 3%; recompra acciones y cierra sucursales - TradingView (TradingView, 2026-12-01)
- BMA: Informe de resultados de Banco Macro: el beneficio del tercer trimestre cae, pero las acciones suben - Investing.com España (Investing.com España, 2026-11-30)
- BMA: Datos clave: Los préstamos de Banco Macro caen un 3%; recompra acciones y cierra sucursales - TradingView (TradingView, 2026-12-01)
- CVX: $1 Million in These 4 Berkshire Dividend Stocks Could Pay $20,650 a Year Tax-Free in a Roth IRA (Yahoo Finance, 2026-12-02)
- CVX: 3 Berkshire Stocks That Carry Buffett's Legacy Forward (Yahoo Finance, 2026-12-02)
- CVX: The Zacks Analyst Blog Highlights Chevron, Lam Research, BlackRock and Utah Medical (Yahoo Finance, 2026-12-02)
- PBR: NYSE Remembers Investing Icon Warren Buffett: NYSE Content Update (Yahoo Finance, 2026-12-02)
- PBR: Petrobras Eyes Logistics Expansion to Tap Brazil's Fuel Demand (Yahoo Finance, 2026-12-01)
- PBR: Brazil ties Venezuela's $1bn debt to energy deals as Petrobras eyes return (Yahoo Finance, 2026-12-02)
- XOM: Will ExxonMobil's Growth Strategy Boost Cash Flows Through 2030? (Yahoo Finance, 2026-12-02)
- XOM: Exxon's Windfall Oil Profits Reward Its CEO's Contrarian Bets (Yahoo Finance, 2026-12-01)
- XOM: Did Dividend Hike Just Shift ExxonMobil's (XOM) Investment Narrative? (Yahoo Finance, 2026-12-01)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +43.4% | +47.8% (SPY) | -17.6% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +79.2% | +73.4% (SPY) | -17.6% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +33.3% | +82.0% (igual peso del universo) | -56.3% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +43.4% | 22.6% | -17.6% | 1.92 | +47.8% | 1.66 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +31.8% | 21.7% | -27.4% | 1.47 | +47.8% | 1.66 |
| moderado_cedears_etf | 6m+12m / vol | +39.8% | 21.9% | -18.9% | 1.82 | +47.8% | 1.66 |
| moderado_cedears_etf | actual, top 5 | +58.7% | 19.9% | -13.6% | 2.95 | +73.4% | 2.21 |
| moderado_cedears_etf | actual, sin filtros | +42.9% | 24.2% | -16.3% | 1.77 | +47.8% | 1.66 |
| riesgoso_cedears | actual (12m) | +79.2% | 45.1% | -17.6% | 1.76 | +73.4% | 2.21 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +38.7% | 39.2% | -25.8% | 0.99 | +73.4% | 2.21 |
| riesgoso_cedears | 6m+12m / vol | +60.2% | 34.1% | -15.8% | 1.76 | +73.4% | 2.21 |
| riesgoso_cedears | actual, top 5 | +73.9% | 44.2% | -15.4% | 1.67 | +73.4% | 2.21 |
| riesgoso_cedears | actual, sin filtros | +81.2% | 45.5% | -17.6% | 1.79 | +73.4% | 2.21 |
| riesgoso_acciones_arg | actual (12m) | +33.3% | 63.1% | -56.3% | 0.53 | +82.0% | 1.32 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +15.4% | 51.6% | -65.0% | 0.3 | +82.0% | 1.32 |
| riesgoso_acciones_arg | 6m+12m / vol | +36.8% | 53.3% | -55.6% | 0.69 | +82.0% | 1.32 |
| riesgoso_acciones_arg | actual, top 5 | +42.3% | 55.9% | -57.5% | 0.76 | +82.0% | 1.32 |
| riesgoso_acciones_arg | actual, sin filtros | +35.5% | 57.5% | -57.3% | 0.62 | +82.0% | 1.32 |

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
- calendario_balances: ok (nasdaq, 212 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 27 con noticias)
- alertas: ok (12 altas, 26 medias, 14 bajas)
- bcra_badlar_serie: ok
