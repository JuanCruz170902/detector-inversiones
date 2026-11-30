# Detector de oportunidades — 2026-11-30

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.62
- Dólar oficial: 1625.0
- Dólar MEP: 1661.9
- Dólar CCL: 1751.3
- Riesgo país (pb): 960.0
- Inflación esperada mensual (%): 1.66
- Devaluación A3500 último mes (%): 4.43

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| T30A7 | 32.0% | TZXA7 | 2.58% | 2.12% |
| T31Y7 | 32.53% | TZXY7 | 3.8% | 2.06% |
| T30J7 | 33.2% | TZXY7 | 3.8% | 2.1% |

## Soberanos en dólares

- AL30: TIR 17.06% · duration 1.65 · paridad 78.2% · precio USD 50.05
- AL29: TIR 14.84% · duration 1.25 · paridad 85.0% · precio USD 50.99
- GD30: TIR 14.49% · duration 1.68 · paridad 81.1% · precio USD 51.93
- AE38: TIR 15.51% · duration 3.99 · paridad 67.0% · precio USD 67.05
- AL35: TIR 14.5% · duration 5.03 · paridad 64.3% · precio USD 64.26
- AL41: TIR 14.16% · duration 5.19 · paridad 60.2% · precio USD 60.25
- GD38: TIR 13.21% · duration 4.17 · paridad 72.8% · precio USD 72.77
- GD35: TIR 13.2% · duration 5.09 · paridad 68.1% · precio USD 68.1
- GD41: TIR 12.75% · duration 5.36 · paridad 64.3% · precio USD 64.35
- GD29: TIR 12.7% · duration 1.26 · paridad 87.0% · precio USD 52.21
- GD46: TIR 12.22% · duration 5.65 · paridad 65.7% · precio USD 59.72

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 2.09% mensual vs esperada 1.66%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 2.02% mensual vs 4.43% del último mes → cobertura barata.
- Brecha MEP/oficial 2.3%.
- Riesgo país 960 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T30A7 | 56884 VN | $ 79.791 | $ 209 |
| dollar_linked | D15E7 | 37 VN | $ 59.052 | $ 154 |
| cer | TZXA7 | 30223 VN | $ 39.894 | $ 104 |
| liquidez | CAUCION/FCI MM |  | $ 20.795 | $ 0 |

Paper trading: valor $ 201.704 sobre $ 200.000 aportados (+0.85%); mismos aportes en MEP: $ 190.683.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 2.09% mensual vs esperada 1.66%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 2.02% mensual vs 4.43% del último mes → cobertura barata.
- Brecha MEP/oficial 2.3%.
- Riesgo país 960 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T30A7 | 42663 VN | $ 59.843 | $ 156 |
| hard_dollar | AL30 | 48 VN | $ 39.850 | $ 104 |
| cedears_etf | SPY | 1 acciones | $ 21.400 | $ 134 |
| cedears_etf | EEM | 1 acciones | $ 20.920 | $ 131 |
| cer | TZXA7 | 15111 VN | $ 19.947 | $ 52 |
| liquidez | CAUCION/FCI MM |  | $ 37.463 | $ 0 |

Paper trading: valor $ 201.973 sobre $ 200.000 aportados (+0.99%); mismos aportes en MEP: $ 190.683.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 2.09% mensual vs esperada 1.66%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 2.02% mensual vs 4.43% del último mes → cobertura barata.
- Brecha MEP/oficial 2.3%.
- Riesgo país 960 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 23.500 | $ 147 |
| cedears | XOM | 1 acciones | $ 28.300 | $ 177 |
| cedears | SPY | 1 acciones | $ 21.400 | $ 134 |
| tasa_fija | T30A7 | 21331 VN | $ 29.921 | $ 78 |
| acciones_arg | BMA | 2 acciones | $ 18.510 | $ 116 |
| acciones_arg | GGAL | 5 acciones | $ 25.125 | $ 157 |
| liquidez | CAUCION/FCI MM |  | $ 52.436 | $ 0 |

Paper trading: valor $ 198.532 sobre $ 200.000 aportados (-0.73%); mismos aportes en MEP: $ 190.683.

## Alertas

- [ALTA] NVDA · investigación oficial: Rep. Jim Himes wants Nvidia probe to focus on Alice Huang - Quartz
- [ALTA] V · fraude / irregularidades contables: Card-not-present fraud is evolving. Is payment security keeping up? - Payments Dive
- [ALTA] V · fraude / irregularidades contables: Visa Launches Threat Intelligence Platform to Strengthen Cyber and Fraud Defense - ANTARA News
- [ALTA] V · fraude / irregularidades contables: ‘CAN’T BE TRUE’: Investigation reveals visa fraud in Texas as ghost offices are uncovered - News24
- [ALTA] V · fraude / irregularidades contables: ‘ASLEEP AT THE WHEEL’: Prior US administrations let immigration fraud flourish as visa fraud is called out - News24
- [ALTA] NVDA · investigación oficial: Trump, Vance golf in Florida before Nvidia intervention probe - Korea JoongAng Daily
- [ALTA] NVDA · investigación oficial: Republicans plan aggressive probe of Nvidia CEO Jensen Huang over Chinese spy breach - Washington Times
- [ALTA] V · fraude / irregularidades contables: FIA arrests suspect in Rs 700,000 Portugal work visa fraud case - | Associated Press Of Pakistan
- [ALTA] WMT · fraude / irregularidades contables: Amazon, Walmart AI detect 'made in USA' fraud but do not flag it, study says - Awani International
- [ALTA] V · fraude / irregularidades contables: Visa deploys AI bots to fight holiday fraud - cbs8.com
- [ALTA] V · fraude / irregularidades contables: Inside Visa's innovation center, where AI battles bots to combat payment fraud - CBS News
- [ALTA] NVDA · Salida o reemplazo del CEO (8-K ítem 5.02)
- [ALTA] KO · Salida o reemplazo del CFO (8-K ítem 5.02)
- [ALTA] V · Salida o reemplazo del CEO (8-K ítem 5.02)
- [MEDIA] AAPL · demandas: OpenAI Countersues Apple over Trade Secret Theft Lawsuit, as Apple's Partner Disputes Repeat - https://economy.ac/
- [MEDIA] NVDA · aranceles / sanciones: NVIDIA Announces Expanded National Security and Export Controls Compliance Programs
- [MEDIA] BABA · aranceles / sanciones: Asian stocks caught between U.S. export controls and China localisation
- [MEDIA] BABA · demandas: INVESTOR ALERT: Alibaba Group Holding Limited Investors with Substantial Losses May Seek to Lead Class Action Lawsuit Before January 19, 2027 Deadline - BABA - PR Newswire
- [MEDIA] BABA · demandas: Alibaba Group Shareholder Alert: ClaimsFiler Reminds Investors With Losses In Excess Of $100,000 Of Lead Plaintiff Deadline In Class Action Lawsuit Against Alibaba Group Holding Limited - BABA - PR Newswire
- [MEDIA] MSFT · rebaja de analistas: AMD's 3.8% Rebound Comes With a Downgrade, a Microsoft Milestone and a Firmware Headache - ad-hoc-news.de
- [MEDIA] GOOGL · demandas: GOOGL UPCOMING DEADLINE: Faruqi & Faruqi, LLP Reminds Alphabet Investors of Securities Class Action Lawsuit Deadline on November 30, 2026 - PR Newswire
- [MEDIA] MSFT · rebaja de analistas: AMD's Dual Narrative: A 3.8% Rebound, a Downgrade, and Microsoft's Helios Endorsement - ad-hoc-news.de
- [MEDIA] GOOGL · demandas: Class action lawsuit filed against Alphabet ove... - Pluang
- [MEDIA] MSFT · rebaja de analistas: Analysts Upgrade Nvidia and Alphabet, Downgrade Microsoft and Sandisk - www.tokenpost.com
- [MEDIA] AMD · rebaja de analistas: Advanced Micro Devices downgraded by Erste Group - Quantisnow

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| BMA (Macro Bank Inc.) | 2024-12-31 20-F | – | 8% | – | último dato en la SEC: 2024-12-31 |
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 15.7 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| XOM (Exxonmobil Holdings Corp) | 2026-09-30 10-Q | 10.2% | 15% | 16.6 | – |
- BMA: Gráfico y cotización de BMA: NYSE:BMA - TradingView (TradingView, 2026-11-26)
- BMA: Banco Macro reinventa la relación con sus clientes: mientras más elegís Macro, más subís tu nivel, con mejores descuentos, límites, tasas y experiencias exclusivas - La Gaceta (La Gaceta, 2026-11-26)
- CVX: Better Dividend Stock for Retirees: Chevron vs. Noble (Yahoo Finance, 2026-11-30)
- CVX: Coca-Cola, Chevron and Caterpillar Keep Raising Dividends Through Different Economic Cycles (Yahoo Finance, 2026-11-30)
- CVX: Trump’s Team Urged Iraq and Venezuela to Weigh Quitting OPEC. Exxon and Chevron Face “Really Bullish Crude Volatility” (Yahoo Finance, 2026-11-30)
- GGAL: Galicia revela cuánto podría bajar la mora en 2027: el repunte que ve en préstamos - www.noticiasdebariloche.com.ar (www.noticiasdebariloche.com.ar, 2026-11-27)
- XOM: How Is ExxonMobil’s Stock Performance Compared to Other Oil & Gas Stocks (Yahoo Finance, 2026-11-27)
- XOM: XOM Boosts Angola Prospects With Kizomba Redevelopment & New Discovery (Yahoo Finance, 2026-11-27)
- XOM: ExxonMobil Holdings Corporation (XOM) is Attracting Investor Attention: Here is What You Should Know (Yahoo Finance, 2026-11-27)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-11-30 | +44.7% | +48.8% (SPY) | -17.6% |
| riesgoso_cedears | 2023-02-28 a 2026-11-30 | +82.5% | +75.1% (SPY) | -17.6% |
| riesgoso_acciones_arg | 2022-12-31 a 2026-11-30 | +35.4% | +90.5% (igual peso del universo) | -57.3% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +44.7% | 22.8% | -17.6% | 1.96 | +48.8% | 1.67 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +32.5% | 21.9% | -27.4% | 1.48 | +48.8% | 1.67 |
| moderado_cedears_etf | 6m+12m / vol | +40.7% | 22.1% | -18.9% | 1.84 | +48.8% | 1.67 |
| moderado_cedears_etf | actual, top 5 | +59.7% | 20.0% | -13.6% | 2.98 | +75.1% | 2.24 |
| moderado_cedears_etf | actual, sin filtros | +44.2% | 24.4% | -16.3% | 1.81 | +48.8% | 1.67 |
| riesgoso_cedears | actual (12m) | +82.5% | 45.4% | -17.6% | 1.82 | +75.1% | 2.24 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +41.2% | 39.6% | -25.8% | 1.04 | +75.1% | 2.24 |
| riesgoso_cedears | 6m+12m / vol | +63.5% | 34.2% | -15.8% | 1.85 | +75.1% | 2.24 |
| riesgoso_cedears | actual, top 5 | +76.9% | 44.5% | -15.4% | 1.73 | +75.1% | 2.24 |
| riesgoso_cedears | actual, sin filtros | +83.3% | 45.9% | -17.6% | 1.82 | +75.1% | 2.24 |
| riesgoso_acciones_arg | actual (12m) | +35.4% | 63.4% | -57.3% | 0.56 | +90.5% | 1.44 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +18.7% | 51.6% | -64.5% | 0.36 | +90.5% | 1.44 |
| riesgoso_acciones_arg | 6m+12m / vol | +40.1% | 53.4% | -55.8% | 0.75 | +90.5% | 1.44 |
| riesgoso_acciones_arg | actual, top 5 | +47.9% | 56.7% | -58.5% | 0.84 | +90.5% | 1.44 |
| riesgoso_acciones_arg | actual, sin filtros | +37.6% | 57.8% | -58.3% | 0.65 | +90.5% | 1.44 |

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
- calendario_balances: ok (nasdaq, 202 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 27 con noticias)
- alertas: ok (14 altas, 24 medias, 10 bajas)
- bcra_badlar_serie: ok
