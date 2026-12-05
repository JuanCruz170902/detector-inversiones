# Detector de oportunidades — 2026-12-05

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.5
- Dólar oficial: 1645.0
- Dólar MEP: 1662.3
- Dólar CCL: 1750.6
- Riesgo país (pb): 984.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 4.56

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| T15E7 | 28.19% | X29E7 | 1.64% | 1.95% |
| S29E7 | 29.2% | X29E7 | 1.64% | 2.02% |
| S16F7 | 29.64% | X29E7 | 1.64% | 2.05% |
| S26F7 | 29.99% | X29E7 | 1.64% | 2.07% |
| T30A7 | 31.85% | TZXA7 | 4.49% | 1.96% |
| T31Y7 | 32.76% | TZXY7 | 4.52% | 2.01% |
| T30J7 | 33.19% | TZX27 | 4.1% | 2.07% |
| S16L7 | 34.09% | TZX27 | 4.1% | 2.13% |
| TY30P | 32.04% | TXMJ0 | 7.57% | 1.72% |

## Soberanos en dólares

- AL30: TIR 16.04% · duration 1.64 · paridad 79.5% · precio USD 50.88
- AL29: TIR 13.39% · duration 1.25 · paridad 86.5% · precio USD 51.9
- GD30: TIR 13.3% · duration 1.67 · paridad 82.7% · precio USD 52.94
- GD29: TIR 9.87% · duration 1.27 · paridad 90.0% · precio USD 54.0
- AE38: TIR 15.68% · duration 3.96 · paridad 66.8% · precio USD 66.8
- AL35: TIR 14.66% · duration 5.01 · paridad 64.0% · precio USD 63.95
- AL41: TIR 13.94% · duration 5.21 · paridad 61.0% · precio USD 60.98
- GD38: TIR 13.36% · duration 4.14 · paridad 72.5% · precio USD 72.49
- GD35: TIR 13.17% · duration 5.07 · paridad 68.3% · precio USD 68.3
- GD41: TIR 12.84% · duration 5.34 · paridad 64.2% · precio USD 64.17
- GD46: TIR 11.76% · duration 5.73 · paridad 67.3% · precio USD 61.21

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 2.03% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.95% mensual vs 4.56% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 984 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 60447 VN | $ 79.790 | $ 209 |
| dollar_linked | D15E7 | 37 VN | $ 59.570 | $ 156 |
| cer | TZXA7 | 30315 VN | $ 39.895 | $ 104 |
| liquidez | CAUCION/FCI MM |  | $ 20.277 | $ 0 |

Paper trading: valor $ 403.355 sobre $ 400.000 aportados (+0.84%); mismos aportes en MEP: $ 390.777.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 2.03% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.95% mensual vs 4.56% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 984 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 45335 VN | $ 59.842 | $ 156 |
| hard_dollar | AL30 | 47 VN | $ 39.710 | $ 104 |
| cedears_etf | SPY | 1 acciones | $ 21.340 | $ 133 |
| cedears_etf | EEM | 1 acciones | $ 20.660 | $ 129 |
| cer | TZXA7 | 15157 VN | $ 19.947 | $ 52 |
| liquidez | CAUCION/FCI MM |  | $ 37.926 | $ 0 |

Paper trading: valor $ 403.119 sobre $ 400.000 aportados (+0.78%); mismos aportes en MEP: $ 390.777.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 2.03% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.95% mensual vs 4.56% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 984 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 23.180 | $ 145 |
| cedears | XOM | 1 acciones | $ 28.520 | $ 178 |
| cedears | PBR | 1 acciones | $ 28.960 | $ 181 |
| tasa_fija | T31Y7 | 22667 VN | $ 29.920 | $ 78 |
| acciones_arg | GGAL | 5 acciones | $ 23.975 | $ 150 |
| acciones_arg | PAMP | 6 acciones | $ 26.130 | $ 163 |
| liquidez | CAUCION/FCI MM |  | $ 38.420 | $ 0 |

Paper trading: valor $ 391.867 sobre $ 400.000 aportados (-2.03%); mismos aportes en MEP: $ 390.777.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | alcista: Precios de activos argentinos rezagados frente a la macro, con oficialismo competitivo para 2027 (2026-12-04) | en la propuesta del perfil riesgoso (GGAL, PAMP) | sí |
| Merval pesos | bajista: Perforó el soporte de 82.000-80.000 puntos (retroceso del 61,8%) (2026-11-25) | en la propuesta del perfil riesgoso (GGAL, PAMP) | **no** |
| S&P 500 | rebote: Baja desde 7.844 hasta 6.882; desde ahí fuerte recuperación en curso (2026-11-30) | en la propuesta (SPY); momentum 12m +31% | sí |
| Nasdaq 100 | rebote: Frenó en 24.910 (máximo 31.360) y rebota (2026-11-30) | apto pero no propuesto; momentum 12m +31% | sí |
| Petróleo | neutral: WTI en 82,46 (2026-11-27) | en la propuesta (XOM, CVX, PBR); momentum 12m +62% | parcial |
| Bonos soberanos | alcista: Ve divergencia entre el riesgo país y la fortaleza macro; la mejora política refuerza la tesis (2026-12-04) | en la propuesta moderada (AL30, TIR 16.04%) | sí |
| Dólar (tipo de cambio) | alcista: Presión sobre el tipo de cambio por el contexto internacional (2026-11-27) | cobertura barata: el detector suma dollar linked | sí |

## Alertas

- [ALTA] NVDA · investigación oficial: Jensen Huang said 'I do not recall' 138 times in Nvidia spy-probe testimony
- [ALTA] NVDA · investigación oficial: In new SEC filing, Nvidia faults its own bosses as Huang probe continues - TechCrunch
- [ALTA] NVDA · investigación oficial: Budd says lawmakers need to continue probe into Nvidia, Huang — and what Trump administration knew - WRAL
- [ALTA] MSFT · investigación oficial: Opera urges CADE to escalate Microsoft probe - Global Competition Review
- [ALTA] NVDA · investigación oficial: Nvidia says ‘senior management failed’ to report relationships, internal probe is ongoing - NBC News
- [ALTA] NVDA · investigación oficial: NVIDIA delays quarterly filing amid Huang probe and control failures - Yahoo Finance
- [ALTA] NVDA · investigación oficial: Nvidia delays SEC filing after Jensen Huang probe uncovered reporting failures - Business Insider
- [ALTA] META · investigación oficial: EU Escalates Meta Probe Over AI Scams on Facebook, Instagram - Bloomberg.com
- [ALTA] AMD · fraude / irregularidades contables: Advanced Micro Devices, Inc. Investigation Continues: Investors May Contact Kirby McInerney LLP, a Securities Fraud Law Firm, If You Lost Money On Your AMD Investments - TMX Newsfile
- [ALTA] BABA · fraude / irregularidades contables: Alibaba faces a securities-fraud class action alleging it misrepresented export-control risks tied to Megaspeed. - Pluang
- [MEDIA] BR · El real brasileño se debilita: +3.7% en 5 ruedas, +3.6% en un mes (afecta: EEM, EWZ, MELI, PBR)
- [MEDIA] AAPL · demandas: Apple Loses Early Appeal Bid in Apple Pay Fees Lawsuit - MacRumors
- [MEDIA] AAPL · demandas: Leaker Jon Prosser Seeks Year-Long Delay in Apple’s iOS 26 Leaks Lawsuit - iPhone in Canada
- [MEDIA] GOOGL · demandas: A lawsuit alleges Alphabet’s June 2026 offering documents misled investors about financial results and trends. - Pluang
- [MEDIA] TSLA · demandas: Tesla loses tentative ruling in CA racial bias lawsuit - Automotive World
- [MEDIA] TSLA · demandas: Manitoba ordered to produce record of decision in Tesla rebate lawsuit - Drive Tesla Canada
- [MEDIA] KO · demandas: Johnny Cash Estate Settles Lawsuit With Coca-Cola Over Soundalike Ad - Rolling Stone
- [MEDIA] KO · demandas: Johnny Cash estate drops lawsuit against Coca-Cola over soundalike ad - Reuters
- [MEDIA] KO · demandas: Johnny Cash Estate and Coca-Cola Agree to End Lawsuit Over Soundalike Commercial - Billboard
- [MEDIA] KO · demandas: Case Closed: Johnny Cash’s Estate & Coca-Cola Agree To Dismiss Vocal Impersonation Lawsuit - Whiskey Riff
- [MEDIA] KO · demandas: Johnny Cash Estate and Coca-Cola Settle Lawsuit Over Soundalike Voice in College Football Ad Campaign - KarloBag.eu
- [MEDIA] KO · demandas: Johnny Cash Estate Reaches Final Verdict With Coca-Cola in Vocal Impersonation Lawsuit - American Songwriter
- [MEDIA] AAPL · demandas: Apple's lawsuit against leaker Jon Prosser could extend into 2028 without trial - AppleInsider
- [MEDIA] AAPL · demandas: Quinn Emanuel secures pro hac vice admission for OpenAI counsel in Apple lawsuit - ETLegalWorld
- [MEDIA] AMZN · regulación / multas: Role Reversal: New Jersey AG Uses Antitrust Law to Challenge Amazon’s Response to Driver Organizing - The National Law Review

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 15.6 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
| PBR (Petrobras - Petroleo Brasileiro Sa) | 2025-06-30 20-F | 16.0% | 19% | – | ventas -14% interanual; último dato en la SEC: 2025-06-30 |
| XOM (Exxonmobil Holdings Corp) | 2026-09-30 10-Q | 10.2% | 15% | 16.7 | – |
- CVX: Syria owes Marie Colvin's family $302.5M for her 2012 killing. Now their lawyer has Chevron, Visa, Mastercard on notice (Yahoo Finance, 2026-12-04)
- CVX: Chevron Stock And Oil Majors Facing A New Test From Shipping Risks (Yahoo Finance, 2026-12-04)
- CVX: XOM's Strong Balance Sheet Offers a Cushion Against Oil Volatility (Yahoo Finance, 2026-12-04)
- PAMP: Gráfico de acciones interactivo de Pampa Energia SA(9PAA.HA) - Yahoo (Yahoo, 2026-12-02)
- PBR: 5 High Dividend Stocks Picked By Billionaire Ray Dalio (Yahoo Finance, 2026-12-05)
- PBR: KNOT Offshore Partners posts lower Q3 profit and raises payout again (Yahoo Finance, 2026-12-04)
- PBR: NYSE Remembers Investing Icon Warren Buffett: NYSE Content Update (Yahoo Finance, 2026-12-02)
- XOM: ExxonMobil (XOM) Targets Data Center Power With Carbon Capture (Yahoo Finance, 2026-12-03)
- XOM: Which Funds With Oil And Gas Exposure Fit The Iran Oil Risk? (Yahoo Finance, 2026-12-02)
- XOM: XOM's Strong Balance Sheet Offers a Cushion Against Oil Volatility (Yahoo Finance, 2026-12-04)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +42.9% | +47.2% (SPY) | -17.6% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +79.2% | +72.9% (SPY) | -17.6% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +32.7% | +82.3% (igual peso del universo) | -56.3% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +42.9% | 22.6% | -17.6% | 1.89 | +47.2% | 1.63 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +31.4% | 21.7% | -27.4% | 1.44 | +47.2% | 1.63 |
| moderado_cedears_etf | 6m+12m / vol | +39.3% | 21.9% | -18.9% | 1.79 | +47.2% | 1.63 |
| moderado_cedears_etf | actual, top 5 | +58.2% | 20.0% | -13.6% | 2.91 | +72.9% | 2.19 |
| moderado_cedears_etf | actual, sin filtros | +42.4% | 24.2% | -16.3% | 1.75 | +47.2% | 1.63 |
| riesgoso_cedears | actual (12m) | +79.2% | 45.1% | -17.6% | 1.76 | +72.9% | 2.19 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +39.2% | 39.2% | -25.8% | 1.0 | +72.9% | 2.19 |
| riesgoso_cedears | 6m+12m / vol | +60.7% | 34.0% | -15.8% | 1.78 | +72.9% | 2.19 |
| riesgoso_cedears | actual, top 5 | +74.1% | 44.2% | -15.4% | 1.68 | +72.9% | 2.19 |
| riesgoso_cedears | actual, sin filtros | +80.7% | 45.5% | -17.6% | 1.78 | +72.9% | 2.19 |
| riesgoso_acciones_arg | actual (12m) | +32.7% | 63.1% | -56.3% | 0.52 | +82.3% | 1.32 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +15.4% | 51.6% | -65.0% | 0.3 | +82.3% | 1.32 |
| riesgoso_acciones_arg | 6m+12m / vol | +36.8% | 53.3% | -55.6% | 0.69 | +82.3% | 1.32 |
| riesgoso_acciones_arg | actual, top 5 | +41.7% | 55.9% | -57.5% | 0.75 | +82.3% | 1.32 |
| riesgoso_acciones_arg | actual, sin filtros | +34.9% | 57.5% | -57.3% | 0.61 | +82.3% | 1.32 |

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
- calendario_balances: ok (nasdaq, 152 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 30 con noticias)
- alertas: ok (10 altas, 35 medias, 13 bajas)
- bcra_badlar_serie: ok
