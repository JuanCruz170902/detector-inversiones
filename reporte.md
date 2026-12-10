# Detector de oportunidades — 2026-12-10

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.75
- Dólar oficial: 1650.0
- Dólar MEP: 1674.4
- Dólar CCL: 1755.2
- Riesgo país (pb): 911.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 5.31

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| T15E7 | 27.74% | X29E7 | 1.07% | 1.97% |
| S29E7 | 28.71% | X29E7 | 1.07% | 2.03% |
| S16F7 | 29.83% | X29E7 | 1.07% | 2.11% |
| S26F7 | 29.76% | X29E7 | 1.07% | 2.1% |
| T30A7 | 31.25% | TZXA7 | 3.43% | 2.0% |
| T31Y7 | 32.9% | TZXY7 | 4.71% | 2.01% |
| T30J7 | 32.96% | TZXY7 | 4.71% | 2.01% |
| TY30P | 31.88% | TXMJ0 | 7.16% | 1.74% |

## Soberanos en dólares

- AL30: TIR 15.73% · duration 1.63 · paridad 80.0% · precio USD 51.21
- GD30: TIR 13.99% · duration 1.65 · paridad 82.0% · precio USD 52.5
- AL29: TIR 13.11% · duration 1.23 · paridad 86.9% · precio USD 52.15
- GD29: TIR 11.04% · duration 1.25 · paridad 88.9% · precio USD 53.36
- AE38: TIR 15.39% · duration 3.97 · paridad 67.6% · precio USD 67.6
- AL35: TIR 14.47% · duration 5.0 · paridad 64.6% · precio USD 64.6
- AL41: TIR 13.98% · duration 5.19 · paridad 61.0% · precio USD 60.98
- GD35: TIR 13.1% · duration 5.06 · paridad 68.6% · precio USD 68.62
- GD38: TIR 13.03% · duration 4.15 · paridad 73.5% · precio USD 73.5
- GD41: TIR 12.56% · duration 5.36 · paridad 65.2% · precio USD 65.15
- GD46: TIR 11.9% · duration 5.69 · paridad 67.0% · precio USD 60.88

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 2.03% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.97% mensual vs 5.31% del último mes → cobertura barata.
- Brecha MEP/oficial 1.5%.
- Riesgo país 911 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 45229 VN | $ 59.951 | $ 48 |
| dollar_linked | D15E7 | 27 VN | $ 43.538 | $ 35 |
| cer | TZXY7 | 23058 VN | $ 29.975 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 16.429 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 403.533 sobre $ 400.000 aportados (+0.88%); mismos aportes en MEP: $ 393.622.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 2.03% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.97% mensual vs 5.31% del último mes → cobertura barata.
- Brecha MEP/oficial 1.5%.
- Riesgo país 911 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 33922 VN | $ 44.964 | $ 36 |
| hard_dollar | AL30 | 35 VN | $ 29.715 | $ 24 |
| cedears_etf | EEM | 1 acciones | $ 20.650 | $ 17 |
| cedears_etf | SPY | 1 acciones | $ 21.160 | $ 17 |
| liquidez | CAUCION/FCI MM |  | $ 33.418 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 403.105 sobre $ 400.000 aportados (+0.78%); mismos aportes en MEP: $ 393.622.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 2.03% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.97% mensual vs 5.31% del último mes → cobertura barata.
- Brecha MEP/oficial 1.5%.
- Riesgo país 911 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | EEM | 1 acciones | $ 20.650 | $ 17 |
| cedears | SPY | 1 acciones | $ 21.160 | $ 17 |
| cedears | GOOGL | 2 acciones | $ 17.110 | $ 14 |
| tasa_fija | T31Y7 | 16961 VN | $ 22.482 | $ 18 |
| acciones_arg | GGAL | 4 acciones | $ 19.090 | $ 15 |
| acciones_arg | BMA | 2 acciones | $ 18.560 | $ 15 |
| liquidez | CAUCION/FCI MM |  | $ 30.853 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 391.847 sobre $ 400.000 aportados (-2.04%); mismos aportes en MEP: $ 393.622.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | alcista: Precios de activos argentinos rezagados frente a la macro, con oficialismo competitivo para 2027 (2026-12-04) | alertas de país: El dólar oficial subió 5.3% en el último mes | **no** |
| S&P 500 | rebote: Baja desde 7.844 hasta 6.882; desde ahí fuerte recuperación en curso (2026-11-30) | en la propuesta (SPY); momentum 12m +23% | sí |
| Nasdaq 100 | rebote: Frenó en 24.910 (máximo 31.360) y rebota (2026-11-30) | apto pero no propuesto; momentum 12m +22% | sí |
| Bonos soberanos | alcista: Ve divergencia entre el riesgo país y la fortaleza macro; la mejora política refuerza la tesis (2026-12-04) | en la propuesta moderada (AL30, TIR 15.73%) | sí |

## Alertas

- [ALTA] NVDA · investigación oficial: Nvidia's Jensen Huang pay slashed to $1 amid SEC investigation - InvestmentNews
- [ALTA] META · investigación oficial: Meta Faces UK Antitrust Probe Over Alleged Restrictions on Rival AI Assistants in WhatsApp
- [ALTA] NVDA · Salida o reemplazo del CEO según el 8-K: «Chief Executive Officer Compensation Jen-Hsun Huang, the Company&#8217;s President and Chief Executive Officer, resigned on November 11, 2026 due to his violati…» (8-K ítem 5.02)
- [ALTA] AMZN · fraude / irregularidades contables: Former Amazon Employee Pleads Guilty to $24M Invoice Fraud Scheme - edhat
- [ALTA] NVDA · investigación oficial: Rounds zeroes in on Commerce Department in Nvidia probe - Semafor
- [ALTA] NVDA · investigación oficial: DOJ charges multiple in Nvidia chips probe - 11Alive.com
- [ALTA] META · investigación oficial: UK CMA launches antitrust probe into Meta blocking rival AI agents on WhatsApp - MLQ.ai
- [ALTA] TSLA · investigación oficial: Tesla avoids recall of 2.2 million vehicles after federal acceleration probe - Austin American-Statesman
- [ALTA] AMD · fraude / irregularidades contables: AMD Investors Have Opportunity to Join Advanced Micro Devices, Inc. Fraud Investigation with SBS Law - GlobeNewswire
- [ALTA] WMT · fraude / irregularidades contables: Six face Florida fraud charges involving fake SNAP, EBT cards at Walmart - Florida Today
- [ALTA] WMT · investigación oficial: The Biz: Bad Bunny Leads Spotify Rankings; Goldenvoice, Coachella Sue Walmart; State AGs Probe LN Data Breach - Pollstar News
- [ALTA] MSFT · investigación oficial: Dutch Organizations Petition Dutch Gov’t to Probe Microsoft’s Work with Israel - Democracy Now!
- [ALTA] WMT · fraude / irregularidades contables: Uthmeier announces charges against 6 in Walmart, Sam’s Club EBT fraud scheme - Florida’s Voice
- [MEDIA] NVDA · demandas: Nvidia customer Super Micro fired employee who flagged China chip deal, lawsuit alleges - NBC News
- [MEDIA] MX · El peso mexicano se debilita: +0.9% en 5 ruedas, +6.1% en un mes (afecta: MELI, WMT)
- [MEDIA] AR · El dólar oficial subió 5.3% en el último mes (afecta: AE38, AL29, AL30, AL35, AL41, ALUA, BBAR, BMA, BYMA, CEPU, COME, CRES, EDN, GD30, GD46, GGAL, LOMA, MELI, MIRG, PAMP, SUPV, TGNO4, TGSU2, TRAN, TXAR, VALO, YPFD)
- [MEDIA] AAPL · demandas: Judge orders ex-Apple executive to revisit his handling of 600 files in OpenAI lawsuit - 9to5Mac
- [MEDIA] AAPL · demandas: Own an iPhone? Time Is Running Out for You to Claim Up to $95 From Apple’s AI Lawsuit Settlement - money.com
- [MEDIA] MSFT · demandas: Microsoft and 2 AI Firms Hit with Class-Action Lawsuit Over Data Center Noise - LevelUp
- [MEDIA] TSLA · demandas: Tesla fires worker who flagged supervisor’s AI stalking, lawsuit claims - Human Resources Director
- [MEDIA] TSLA · demandas: Tesla facing wrongful death lawsuit for fiery Thomas County crash in 2024 - WCTV
- [MEDIA] BABA · demandas: A securities lawsuit alleges Alibaba misled inv... - Pluang
- [MEDIA] NVDA · Piotroski F 3/8: fundamentos en deterioro
- [MEDIA] NVDA · ganancias con poca caja (accruals 18% del activo)
- [MEDIA] NVDA · créditos por ventas crecen 49 pp más que las ventas

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| BMA (Macro Bank Inc.) | 2024-12-31 20-F | – | 8% | – | último dato en la SEC: 2024-12-31 |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| GOOGL (Alphabet Inc.) | 2026-09-30 10-Q | 50.0% | 35% | 14.8 | – |
- BMA: El valor razonable de InvestingPro anticipó la caída del 37% de Banco Macro Por Investing.com - Investing.com España (Investing.com España, 2026-12-08)
- GGAL: Las acciones argentinas vuelan en la Bolsa, pero el riesgo país cruza una barrera clave - Rosario3 (Rosario3, 2026-12-09)
- GGAL: La señal de sobrevaloración de InvestingPro en Grupo Galicia anticipa una caída del 41% Por Investing.com - Investing.com España (Investing.com España, 2026-12-07)
- GOOGL: Strong Fundamentals, Shaky Sentiment: Navigating the Market-Earnings Divide (Yahoo Finance, 2026-12-09)
- GOOGL: Why the Fed may be 'fighting the wrong battle' with higher rates (Yahoo Finance, 2026-12-10)
- GOOGL: N-able Expands Cove Data Protection to Google Workspace, Simplifying Backup and Recovery (Yahoo Finance, 2026-12-10)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +50.2% | +46.8% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +87.1% | +72.5% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +41.8% | +82.3% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +50.2% | 22.7% | -14.5% | 2.21 | +46.8% | 1.62 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +41.9% | 21.8% | -19.6% | 1.93 | +46.8% | 1.62 |
| moderado_cedears_etf | 6m+12m / vol | +47.3% | 22.0% | -15.9% | 2.15 | +46.8% | 1.62 |
| moderado_cedears_etf | actual, top 5 | +62.2% | 20.0% | -12.3% | 3.1 | +72.5% | 2.18 |
| moderado_cedears_etf | actual, sin filtros | +47.3% | 24.3% | -14.4% | 1.95 | +46.8% | 1.62 |
| riesgoso_cedears | actual (12m) | +87.1% | 45.1% | -16.9% | 1.93 | +72.5% | 2.18 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.2% | 39.2% | -20.4% | 1.31 | +72.5% | 2.18 |
| riesgoso_cedears | 6m+12m / vol | +71.2% | 34.0% | -14.5% | 2.09 | +72.5% | 2.18 |
| riesgoso_cedears | actual, top 5 | +82.3% | 44.2% | -14.4% | 1.86 | +72.5% | 2.18 |
| riesgoso_cedears | actual, sin filtros | +87.6% | 45.5% | -16.9% | 1.92 | +72.5% | 2.18 |
| riesgoso_acciones_arg | actual (12m) | +41.8% | 63.1% | -50.7% | 0.66 | +82.3% | 1.32 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.3% | 51.6% | -58.2% | 0.51 | +82.3% | 1.32 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +82.3% | 1.32 |
| riesgoso_acciones_arg | actual, top 5 | +50.0% | 55.9% | -52.9% | 0.89 | +82.3% | 1.32 |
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
- calendario_balances: ok (nasdaq, 125 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 30 con noticias)
- alertas: ok (13 altas, 35 medias, 10 bajas)
- bcra_badlar_serie: ok
