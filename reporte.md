# Detector de oportunidades — 2026-12-21

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 1.5
- TNA plazo fijo prom. (%): 20.95
- Dólar oficial: 1650.0
- Dólar MEP: 1661.3
- Dólar CCL: 1748.2
- Riesgo país (pb): 805.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 3.2

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| S29E7 | 27.53% | X29E7 | 27.78% | -0.02% |
| S16F7 | 21.59% | X29E7 | 27.78% | -0.41% |
| S26F7 | 27.98% | X29E7 | 27.78% | 0.01% |
| T30A7 | 29.7% | TZXA7 | 6.54% | 1.65% |
| T31Y7 | 29.35% | TZXY7 | 5.96% | 1.68% |
| T30J7 | 30.68% | TZXY7 | 5.96% | 1.76% |

## Soberanos en dólares

- AL30: TIR 14.11% · duration 1.62 · paridad 82.2% · precio USD 52.62
- AL29: TIR 11.77% · duration 1.21 · paridad 88.5% · precio USD 53.1
- GD30: TIR 11.54% · duration 1.65 · paridad 85.3% · precio USD 54.62
- GD29: TIR 10.01% · duration 1.22 · paridad 90.2% · precio USD 54.14
- AE38: TIR 13.83% · duration 4.06 · paridad 71.7% · precio USD 71.68
- AL35: TIR 13.12% · duration 5.03 · paridad 68.8% · precio USD 68.81
- AL41: TIR 12.64% · duration 5.32 · paridad 65.1% · precio USD 65.12
- GD35: TIR 12.03% · duration 5.08 · paridad 72.3% · precio USD 72.29
- GD38: TIR 11.71% · duration 4.23 · paridad 77.5% · precio USD 77.5
- GD41: TIR 11.71% · duration 5.43 · paridad 68.1% · precio USD 68.1
- GD46: TIR 11.03% · duration 5.84 · paridad 70.3% · precio USD 63.9

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 0.78% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.85% mensual vs 3.20% del último mes → cobertura barata.
- Brecha MEP/oficial 0.7%.
- Riesgo país 805 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 55562 VN | $ 59.951 | $ 48 |
| dollar_linked | D29E7 | 27 VN | $ 43.600 | $ 35 |
| liquidez | CAUCION/FCI MM |  | $ 46.366 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 405.936 sobre $ 400.000 aportados (+1.48%); mismos aportes en MEP: $ 390.542.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 0.78% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.85% mensual vs 3.20% del último mes → cobertura barata.
- Brecha MEP/oficial 0.7%.
- Riesgo país 805 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 41671 VN | $ 44.963 | $ 36 |
| cedears_etf | SPY | 2 acciones | $ 42.840 | $ 34 |
| hard_dollar | AL30 | 34 VN | $ 29.767 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 32.336 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 405.950 sobre $ 400.000 aportados (+1.49%); mismos aportes en MEP: $ 390.542.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 0.78% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.85% mensual vs 3.20% del último mes → cobertura barata.
- Brecha MEP/oficial 0.7%.
- Riesgo país 805 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 22.130 | $ 18 |
| cedears | AMZN | 6 acciones | $ 19.620 | $ 16 |
| cedears | SPY | 1 acciones | $ 21.420 | $ 17 |
| acciones_arg | GGAL | 3 acciones | $ 17.175 | $ 14 |
| acciones_arg | PAMP | 3 acciones | $ 15.030 | $ 12 |
| acciones_arg | VALO | 36 acciones | $ 19.512 | $ 16 |
| liquidez | CAUCION/FCI MM |  | $ 35.021 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 397.472 sobre $ 400.000 aportados (-0.63%); mismos aportes en MEP: $ 390.542.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Bonos soberanos | alcista: Seguidilla de buenas noticias locales; riesgo país bajó a 816 bps (2026-12-18) | en la propuesta moderada (AL30, TIR 14.11%) | sí |
| Merval USD (CCL) | rebote: Recuperación en curso desde 1.347,7 hacia la zona de 1.530,7 USD (2026-12-21) | en la propuesta del perfil riesgoso (GGAL, PAMP, VALO) | sí |
| Merval pesos | rebote: Frenó en 77.027 y recuperación en curso (2026-12-21) | en la propuesta del perfil riesgoso (GGAL, PAMP, VALO) | sí |
| S&P 500 | cautela: Podría subir hasta 7.300-7.600, pero desde ahí espera que retome la baja hacia 7.000-6.880 o menos (2026-12-21) | en la propuesta (SPY); momentum 12m +23% | **no** |
| Nasdaq 100 | cautela: Fuerte avance semanal, pero enfrenta una resistencia importante en 28.000-29.000 (2026-12-21) | apto pero no propuesto; momentum 12m +26% | **no** |

## Alertas

- [ALTA] GOOGL · investigación oficial: Weekly Recap: Alphabet launched Gemini Titanium and Google's AI content use faces EU probe - TradingView
- [ALTA] NVDA · investigación oficial: Singapore launches new probe into Megaspeed, company at center of Nvidia scandal - NBC News
- [ALTA] NVDA · investigación oficial: The criminal 'fixer' helping the DOJ with its Nvidia chip-smuggling investigation - Business Insider
- [ALTA] NVDA · investigación oficial: Singapore appoints inspector to probe Megaspeed in Nvidia chip scandal - France 24
- [ALTA] YPFD · investigación oficial: Robo a la YPF de Tres Puentes: declararon los imputados y negaron su participación - La Unión Digital
- [ALTA] META · investigación oficial: How UK WhatsApp AI Probe Will Impact Meta (META) Investors - Simply Wall St
- [ALTA] META · investigación oficial: What Does Meta (META) Face From A New UK WhatsApp AI Probe? - Yahoo Finance
- [MEDIA] AAPL · demandas: Apple lawsuit: How to claim part of $250m iPhone 16 settlement - The Independent
- [MEDIA] MSFT · demandas: Sony avoided a lawsuit over tariffs in the US — Microsoft as well - Game World Observer
- [MEDIA] NVDA · aranceles / sanciones: US Senate passes chip export controls amid Nvidia scandal - Al Jazeera
- [MEDIA] TSLA · demandas: Tesla Door Lawsuit: 2 Dead in Georgia Crash - shattered.io
- [MEDIA] TSLA · demandas: Dad and 14-Year-Old Son Died in Fiery Crash After Tesla Doors Wouldn’t Open, Lawsuit Alleges - People.com
- [MEDIA] TSLA · demandas: Tesla's 'Defective' Doors Trapped Father, 14-Year-Old Son In Burning Car, Lawsuit Claims - NDTV
- [MEDIA] AAPL · demandas: Apple iPhone lawsuit claim deadline is Monday. How to file in Florida - The Florida Times-Union
- [MEDIA] MSFT · demandas: CPI | Slack Challenges Microsoft’s Defense in UK Antitrust Lawsuit - PYMNTS.com
- [MEDIA] WMT · demandas: Escorted Out of Walmart Over One Missing $15 Item, She Claims Loss Prevention Got It Wrong — Could This End in a Lawsuit? - www.mcgoo.com.au
- [MEDIA] BABA · demandas: Alibaba (BABA) Faces Four State Lawsuit Over Advanced AI Models - Yahoo Finance
- [MEDIA] BABA · demandas: Alibaba Group Holding Limited Notice of January 19, 2027 Application Deadline for Class Action Lawsuit - Contact Lewis Kahn, Esq. at Kahn Swick & Foti, LLC, Before Application Deadline - PR Newswire
- [MEDIA] AAPL · demandas: Amazon class action lawsuit claims Apple deal inflated iPad buy box prices - Top Class Actions
- [MEDIA] AMZN · rebaja de analistas: Amazon: Mamdani's New York Could Set A Costly Precedent (Rating Downgrade) (NASDAQ:AMZN) - Seeking Alpha
- [MEDIA] AMZN · demandas: Amazon class action lawsuit claims Apple deal inflated iPad buy box prices - Top Class Actions
- [MEDIA] AMZN · demandas: Amazon must face class action over non-FDA approved supplements - Top Class Actions
- [MEDIA] TSLA · demandas: Tesla Model 3 Doors Trapped Father and Son in Fire, Lawsuit Claims - Autoblog
- [MEDIA] KO · demandas: Class action lawsuit claims Coca-Cola violated TCPA by texting after opt-out requests - Top Class Actions
- [MEDIA] WMT · demandas: Wage theft alleged in Walmart class action over off-the-clock work - Top Class Actions

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +19% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: WMT, KO.
- **sector en crecimiento** · Sector tecnología: +12% en 3 meses (mediana), 6/8 papeles en tendencia alcista. Mejores: TSLA, AMZN.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+17%) frente a -11% en 3 meses. Puede ser el comienzo de una tendencia.
- **mercado en crecimiento** · EE.UU. (S&P 500): +6% en 3 meses y en tendencia alcista (medido en pesos, vía SPY).
- **mercado en crecimiento** · EE.UU. tecnología (Nasdaq 100): +5% en 3 meses y en tendencia alcista (medido en pesos, vía QQQ).
- **corrección en tendencia** · XLF corrige (RSI 35) pero sigue sobre su media de 200 ruedas y sube +19% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · AAPL corrige (RSI 32) pero sigue sobre su media de 200 ruedas y sube +40% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · KO corrige (RSI 28) pero sigue sobre su media de 200 ruedas y sube +53% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 27) pero sigue sobre su media de 200 ruedas y sube +45% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JPM corrige (RSI 29) pero sigue sobre su media de 200 ruedas y sube +11% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · WMT corrige (RSI 30) pero sigue sobre su media de 200 ruedas y sube +22% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · CVX corrige (RSI 30) pero sigue sobre su media de 200 ruedas y sube +52% en 12 meses: posible punto de entrada.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | -2.1% | +18.8% | 2/2 | WMT, KO |
| tecnología | +4.6% | +11.8% | 6/8 | TSLA, META, AMZN |
| petróleo | -4.1% | -0.2% | 3/5 | CVX, XOM, XLE |
| energía argentina | +17.4% | -11.4% | 0/7 | TRAN, TGNO4, CEPU |
| minería | -2.5% | -12.6% | 2/4 | BHP, NEM, FCX |
| bancos | +2.8% | -13.0% | 2/7 | XLF, VALO, JPM |
| materiales | -3.9% | -19.3% | 1/3 | BHP, FCX, VALE |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | +2.5% | +5.5% | +22.6% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | +6.7% | +5.5% | +26.2% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | +2.0% | +2.8% | +22.6% | alcista |
| Emergentes (EEM) | +1.1% | -5.1% | +21.5% | bajista |
| Argentina (acciones, en pesos) (Merval*) | +15.6% | -11.4% | -21.6% | bajista |
| Brasil (EWZ) | -0.6% | -13.9% | -0.8% | bajista |

### Papeles a revisar (semáforo rojo)

- BABA: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (noticia): demandas: Alibaba (BABA) Faces Four State Lawsuit Over Advanced AI Models - Yahoo Finance
- BBAR: está -48% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BMA: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BYMA: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CRES: está -27% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EDN: está -37% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EWZ: está -26% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- FCX: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- GGAL: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- GOOGL: alerta alta (noticia): investigación oficial: Weekly Recap: Alphabet launched Gemini Titanium and Google's AI content use faces EU probe - TradingView; debajo de su media de 200 ruedas (tendencia bajista); está -17% debajo de su máximo de 6 meses
- MELI: está -20% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- META: alerta alta (noticia): investigación oficial: How UK WhatsApp AI Probe Will Impact Meta (META) Investors - Simply Wall St; alerta alta (noticia): investigación oficial: What Does Meta (META) Face From A New UK WhatsApp AI Probe? - Yahoo Finance; alerta media (contable): Piotroski F 3/7: fundamentos en deterioro
- NVDA: está -36% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Singapore launches new probe into Megaspeed, company at center of Nvidia scandal - NBC News; alerta alta (noticia): investigación oficial: The criminal 'fixer' helping the DOJ with its Nvidia chip-smuggling investigation - Business Insider
- PBR: está -35% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -43% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- VALE: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- YPFD: está -31% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Robo a la YPF de Tres Puentes: declararon los imputados y negaron su participación - La Unión Digital; debajo de su media de 200 ruedas (tendencia bajista)

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 21.7 | – |
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 14.9 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
| VALO () | –  | – | – | – | – |
- AMZN: Amazon Eyes 960 MW Nuclear Power Project With Vistra (Yahoo Finance, 2026-12-21)
- AMZN: Vistra Soars 6% on 20-Year Amazon Nuclear Deal and 12-Reactor Beaver Valley Study (Yahoo Finance, 2026-12-21)
- AMZN: Dan Ives Says Market Is Mispricing These 5 AI Tech Winners For 2027 — Names MSFT, PLTR, AAPL, CRWD, AMZN (Yahoo Finance, 2026-12-21)
- CVX: Better Dividend Stock for Retirees: Altria vs. Chevron (Yahoo Finance, 2026-12-20)
- CVX: Iraq Clears Preliminary Oilfield Deals for Exxon and Chevron Tied to Oil Prices. With Crude Sliding, That Cuts Both Ways (Yahoo Finance, 2026-12-20)
- CVX: Chevron (CVX) Signs Iraq Oilfield Deal Covering Three Major Southern Fields (Yahoo Finance, 2026-12-20)
- PAMP: La apuesta de Mindlin por Pampa Energía: más acciones y un nuevo negocio que podría representar un tercio del EBIDTA - Bloomberg Línea (Bloomberg Línea, 2026-12-18)
- PAMP: Pampa Energía sube un 49% tras señal de infravaloración de InvestingPro Por Investing.com - Investing.com España (Investing.com España, 2026-12-18)
- VALO: Asesoramos a VALO en la emisión de ONs por US$29.963.651 - Bruchou & Funes de Rioja (Bruchou & Funes de Rioja, 2026-12-18)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +49.0% | +47.0% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +84.7% | +72.6% (SPY) | -18.0% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +44.0% | +86.0% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +49.0% | 22.9% | -14.5% | 2.14 | +47.0% | 1.62 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +41.5% | 21.8% | -19.6% | 1.9 | +47.0% | 1.62 |
| moderado_cedears_etf | 6m+12m / vol | +46.9% | 22.0% | -15.9% | 2.13 | +47.0% | 1.62 |
| moderado_cedears_etf | actual, top 5 | +62.0% | 20.1% | -12.3% | 3.09 | +72.6% | 2.18 |
| moderado_cedears_etf | actual, sin filtros | +46.0% | 24.5% | -14.4% | 1.88 | +47.0% | 1.62 |
| riesgoso_cedears | actual (12m) | +84.7% | 45.4% | -18.0% | 1.87 | +72.6% | 2.18 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +50.8% | 39.2% | -20.4% | 1.3 | +72.6% | 2.18 |
| riesgoso_cedears | 6m+12m / vol | +70.0% | 34.2% | -14.5% | 2.05 | +72.6% | 2.18 |
| riesgoso_cedears | actual, top 5 | +80.1% | 44.5% | -14.4% | 1.8 | +72.6% | 2.18 |
| riesgoso_cedears | actual, sin filtros | +88.9% | 45.5% | -16.9% | 1.96 | +72.6% | 2.18 |
| riesgoso_acciones_arg | actual (12m) | +44.0% | 63.1% | -50.7% | 0.7 | +86.0% | 1.38 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.2% | 51.6% | -58.2% | 0.51 | +86.0% | 1.38 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +86.0% | 1.38 |
| riesgoso_acciones_arg | actual, top 5 | +52.3% | 55.9% | -52.9% | 0.94 | +86.0% | 1.38 |
| riesgoso_acciones_arg | actual, sin filtros | +45.4% | 57.5% | -51.6% | 0.79 | +86.0% | 1.38 |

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
- calendario_balances: error: nasdaq: Nasdaq no respondió; alpha_vantage: sin ALPHAVANTAGE_API_KEY
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: fallaron 13: XLK, XLV, XLI, XLU, XLP, XLY, XLB, GLD
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 29 con noticias); 1 errores
- alertas: ok (7 altas, 33 medias, 11 bajas)
- bcra_badlar_serie: ok
