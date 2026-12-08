# Detector de oportunidades — 2026-12-08

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.59
- Dólar oficial: 1645.0
- Dólar MEP: 1659.4
- Dólar CCL: 1749.1
- Riesgo país (pb): 923.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 6.04

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| S16F7 | 29.35% | TZXM7 | 2.54% | 1.95% |
| S26F7 | 28.46% | TZXM7 | 2.54% | 1.9% |
| T30A7 | 31.48% | TZXM7 | 2.54% | 2.09% |
| TY30P | 31.89% | TXMJ0 | 6.87% | 1.77% |

## Soberanos en dólares

- AL30: TIR 16.13% · duration 1.64 · paridad 79.5% · precio USD 50.88
- GD30: TIR 13.94% · duration 1.66 · paridad 82.0% · precio USD 52.5
- AL29: TIR 13.73% · duration 1.24 · paridad 86.3% · precio USD 51.76
- AE38: TIR 15.75% · duration 3.95 · paridad 66.7% · precio USD 66.72
- AL35: TIR 14.85% · duration 4.99 · paridad 63.5% · precio USD 63.49
- AL41: TIR 14.37% · duration 5.15 · paridad 59.9% · precio USD 59.85
- GD35: TIR 13.45% · duration 5.05 · paridad 67.5% · precio USD 67.52
- GD38: TIR 13.38% · duration 4.13 · paridad 72.5% · precio USD 72.52
- GD41: TIR 13.0% · duration 5.31 · paridad 63.8% · precio USD 63.76
- GD29: TIR 12.96% · duration 1.24 · paridad 87.0% · precio USD 52.2
- GD46: TIR 11.77% · duration 5.72 · paridad 67.4% · precio USD 61.25

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.98% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 2.00% mensual vs 6.04% del último mes → cobertura barata.
- Brecha MEP/oficial 0.9%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 45131 VN | $ 59.952 | $ 48 |
| dollar_linked | D15E7 | 27 VN | $ 43.551 | $ 35 |
| cer | TZXM7 | 12490 VN | $ 29.976 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 16.414 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 404.742 sobre $ 400.000 aportados (+1.19%); mismos aportes en MEP: $ 390.096.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.98% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 2.00% mensual vs 6.04% del último mes → cobertura barata.
- Brecha MEP/oficial 0.9%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 33848 VN | $ 44.964 | $ 36 |
| hard_dollar | AL30 | 35 VN | $ 29.508 | $ 24 |
| cedears_etf | EEM | 1 acciones | $ 20.250 | $ 16 |
| cedears_etf | SPY | 1 acciones | $ 20.980 | $ 17 |
| liquidez | CAUCION/FCI MM |  | $ 34.205 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 402.749 sobre $ 400.000 aportados (+0.69%); mismos aportes en MEP: $ 390.096.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.98% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 2.00% mensual vs 6.04% del último mes → cobertura barata.
- Brecha MEP/oficial 0.9%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | EEM | 1 acciones | $ 20.250 | $ 16 |
| cedears | SPY | 1 acciones | $ 20.980 | $ 17 |
| cedears | GOOGL | 2 acciones | $ 17.380 | $ 14 |
| tasa_fija | T31Y7 | 16924 VN | $ 22.482 | $ 18 |
| acciones_arg | GGAL | 4 acciones | $ 18.680 | $ 15 |
| acciones_arg | TRAN | 7 acciones | $ 19.530 | $ 16 |
| liquidez | CAUCION/FCI MM |  | $ 30.603 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 389.283 sobre $ 400.000 aportados (-2.68%); mismos aportes en MEP: $ 390.096.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | alcista: Precios de activos argentinos rezagados frente a la macro, con oficialismo competitivo para 2027 (2026-12-04) | alertas de país: El dólar oficial subió 6.0% en el último mes | **no** |
| S&P 500 | rebote: Baja desde 7.844 hasta 6.882; desde ahí fuerte recuperación en curso (2026-11-30) | en la propuesta (SPY); momentum 12m +26% | sí |
| Nasdaq 100 | rebote: Frenó en 24.910 (máximo 31.360) y rebota (2026-11-30) | apto pero no propuesto; momentum 12m +24% | sí |
| Bonos soberanos | alcista: Ve divergencia entre el riesgo país y la fortaleza macro; la mejora política refuerza la tesis (2026-12-04) | en la propuesta moderada (AL30, TIR 16.13%) | sí |

## Alertas

- [ALTA] AAPL · investigación oficial: State Attorneys General Launch Probe Into Apple Watch’s Always-Listening AI Features - Gadget Review
- [ALTA] AMZN · fraude / irregularidades contables: Meta, Amazon Accused of Infringing Click Fraud Detection Tech - Bloomberg Law News
- [ALTA] NVDA · investigación oficial: Nvidia board sued for reinstating Jensen Huang before its probe concluded - Quartz
- [ALTA] NVDA · investigación oficial: Nvidia saga continues as DOJ reportedly opens probe into Alice Huang - Mashable
- [ALTA] TSLA · investigación oficial: Tesla Resubmits FSD Exemption Request to South Korea's Transport Ministry Two Weeks After Rejection — But NHTSA Defect Probe Data Is Missing Again - BigGo Finance
- [ALTA] WMT · investigación oficial: Why Walmart, United And More Are Under FTC Investigation For Surveillance Pricing - Engadget
- [MEDIA] GOOGL · demandas: A lawsuit alleges Alphabet’s June 2026 offering... - Pluang
- [MEDIA] NVDA · demandas: Nvidia 10-Q Delay: Some Board Members Reportedly Seek More Time Ahead Of Wednesday Deadline Amid Investor Lawsuit
- [MEDIA] NVDA · demandas: Nvidia Board Sued Over Jensen Huang’s Return as Investor Says CEO’s ‘Word Is Now in Question’
- [MEDIA] TSLA · demandas: Tesla Loses Tentative Ruling in California Racial Bias Lawsuit, Facing Uncapped Damages By Lynn - AUTO Connected Car News
- [MEDIA] MX · El peso mexicano se debilita: +0.5% en 5 ruedas, +6.4% en un mes (afecta: MELI, WMT)
- [MEDIA] AR · El dólar oficial subió 6.0% en el último mes (afecta: AE38, AL29, AL30, AL35, AL41, ALUA, BBAR, BMA, BYMA, CEPU, COME, CRES, EDN, GD30, GD46, GGAL, LOMA, MELI, MIRG, PAMP, SUPV, TGNO4, TGSU2, TRAN, TXAR, VALO, YPFD)
- [MEDIA] JPM · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- [MEDIA] AAPL · demandas: Apple maneuvers in wallet lawsuit - Yahoo Finance
- [MEDIA] MSFT · demandas: Microsoft Faces Federal Class Action Lawsuit over $17.4 Billion Vineland Data Center Deal - Construction Review
- [MEDIA] NVDA · demandas: Nvidia's 'secret agreement,' shareholder lawsuit send stock lower - Yahoo Finance
- [MEDIA] NVDA · demandas: Nvidia Board Sued by Investor for Rehiring Huang After Affairs - Bloomberg.com
- [MEDIA] TSLA · rebaja de analistas: Tesla Gets Baird Downgrade, JPMorgan Target Cut After SpaceX Talks End - Electric Vehicles
- [MEDIA] TSLA · rebaja de analistas: Tesla Received Its First Rating Downgrade Following the Collapse of the Deal with SpaceX - Oninvest
- [MEDIA] TSLA · rebaja de analistas: Tesla (NASDAQ:TSLA) Shares Gap Down on Analyst Downgrade - MarketBeat
- [MEDIA] TSLA · rebaja de analistas: Tesla (NASDAQ:TSLA) Stock Price Down 10.4% After Analyst Downgrade - MarketBeat
- [MEDIA] KO · demandas: One year on, Johnny Cash estate and Coca-Cola end ELVIS Act lawsuit over ‘sound-alike’ singer in ad - Music Business Worldwide
- [MEDIA] BABA · demandas: A securities lawsuit alleges Alibaba failed to ... - Pluang
- [MEDIA] BABA · demandas: A lawsuit alleges Alibaba misled investors abou... - Pluang
- [MEDIA] AAPL · demandas: Apple Loses Early Appeal Bid in Multibillion-Dollar US Banks Lawsuit Over Apple Pay Fees - Andro-News

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| GOOGL (Alphabet Inc.) | 2026-09-30 10-Q | 50.0% | 35% | 15.0 | – |
| TRAN () | –  | – | – | – | – |
- GGAL: La señal de sobrevaloración de InvestingPro en Grupo Galicia anticipa una caída del 41% Por Investing.com - Investing.com España (Investing.com España, 2026-12-07)
- GGAL: Las acciones de empresas argentinas muestran mayoría de bajas en Nueva York y sube el riesgo país - Diario Neuquino (Diario Neuquino, 2026-12-07)
- GOOGL: Wall Street is sorting the AI trade by who can pay for it (Yahoo Finance, 2026-12-07)
- GOOGL: Why Did Bitcoin Fall Harder Than Ethereum on Quantum Fears? Tom Lee Explains (Yahoo Finance, 2026-12-08)
- GOOGL: Silicon Labs launches Find Ecosystem solutions with certification for Apple Find My and planned support for Google's Find Hub (Yahoo Finance, 2026-12-08)
- TRAN: Las acciones de Thien Long se dispararon hasta alcanzar el precio máximo tras una elevada oferta de un socio japonés. - Vietnam.vn (Vietnam.vn, 2026-12-07)
- TRAN: El secretario del partido, Tran Luu Quang, habla sobre la "cifra récord sin precedentes" de Ciudad Ho Chi Minh. - Vietnam.vn (Vietnam.vn, 2026-12-07)
- TRAN: El secretario del partido, Tran Luu Quang, dice: "No pregunten '¿se puede hacer?, ¿se puede lograr?'" - Vietnam.vn (Vietnam.vn, 2026-12-07)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +48.6% | +46.4% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +87.1% | +72.1% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +41.2% | +81.6% (igual peso del universo) | -50.8% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +48.6% | 23.0% | -14.5% | 2.11 | +46.4% | 1.6 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +41.3% | 21.8% | -19.6% | 1.89 | +46.4% | 1.6 |
| moderado_cedears_etf | 6m+12m / vol | +46.7% | 22.1% | -15.9% | 2.12 | +46.4% | 1.6 |
| moderado_cedears_etf | actual, top 5 | +61.2% | 20.2% | -12.3% | 3.03 | +72.1% | 2.16 |
| moderado_cedears_etf | actual, sin filtros | +45.6% | 24.6% | -14.4% | 1.86 | +46.4% | 1.6 |
| riesgoso_cedears | actual (12m) | +87.1% | 45.1% | -16.9% | 1.93 | +72.1% | 2.16 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.4% | 39.2% | -20.4% | 1.31 | +72.1% | 2.16 |
| riesgoso_cedears | 6m+12m / vol | +71.4% | 34.0% | -14.5% | 2.1 | +72.1% | 2.16 |
| riesgoso_cedears | actual, top 5 | +82.1% | 44.2% | -14.4% | 1.86 | +72.1% | 2.16 |
| riesgoso_cedears | actual, sin filtros | +87.5% | 45.5% | -16.9% | 1.92 | +72.1% | 2.16 |
| riesgoso_acciones_arg | actual (12m) | +41.2% | 63.1% | -50.8% | 0.65 | +81.6% | 1.31 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.5% | 51.6% | -58.2% | 0.51 | +81.6% | 1.31 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +81.6% | 1.31 |
| riesgoso_acciones_arg | actual, top 5 | +49.4% | 55.9% | -53.0% | 0.88 | +81.6% | 1.31 |
| riesgoso_acciones_arg | actual, sin filtros | +42.7% | 57.5% | -51.7% | 0.74 | +81.6% | 1.31 |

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
- calendario_balances: ok (nasdaq, 161 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 26 con noticias)
- alertas: ok (6 altas, 36 medias, 14 bajas)
- bcra_badlar_serie: ok
