# Detector de oportunidades — 2026-12-17

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 1.5
- TNA plazo fijo prom. (%): 20.91
- Dólar oficial: 1645.0
- Dólar MEP: 1653.6
- Dólar CCL: 1746.3
- Riesgo país (pb): 877.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 4.58

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| S29E7 | 27.94% | X29E7 | 28.38% | -0.03% |
| S16F7 | 27.98% | X29E7 | 28.38% | -0.03% |
| S26F7 | 27.53% | X29E7 | 28.38% | -0.06% |
| T30A7 | 30.18% | TZXA7 | 5.7% | 1.75% |
| T31Y7 | 30.24% | TZXY7 | 6.19% | 1.72% |
| T30J7 | 31.23% | TZX27 | 5.58% | 1.83% |
| S16L7 | 31.41% | TZX27 | 5.58% | 1.84% |

## Soberanos en dólares

- AL30: TIR 15.39% · duration 1.62 · paridad 80.6% · precio USD 51.6
- AL29: TIR 13.18% · duration 1.22 · paridad 87.0% · precio USD 52.23
- GD30: TIR 12.86% · duration 1.65 · paridad 83.6% · precio USD 53.5
- GD29: TIR 10.16% · duration 1.23 · paridad 90.0% · precio USD 53.99
- AE38: TIR 14.95% · duration 3.99 · paridad 68.8% · precio USD 68.81
- AL35: TIR 13.96% · duration 5.01 · paridad 66.2% · precio USD 66.22
- AL41: TIR 13.57% · duration 5.22 · paridad 62.3% · precio USD 62.29
- GD35: TIR 12.79% · duration 5.06 · paridad 69.7% · precio USD 69.74
- GD38: TIR 12.54% · duration 4.17 · paridad 75.0% · precio USD 75.02
- GD41: TIR 12.39% · duration 5.36 · paridad 65.8% · precio USD 65.81
- GD46: TIR 11.54% · duration 5.74 · paridad 68.4% · precio USD 62.14

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.00% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.69% mensual vs 4.58% del último mes → cobertura barata.
- Brecha MEP/oficial 0.5%.
- Riesgo país 877 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 55743 VN | $ 59.952 | $ 48 |
| dollar_linked | D29E7 | 27 VN | $ 43.402 | $ 35 |
| liquidez | CAUCION/FCI MM |  | $ 46.563 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 404.031 sobre $ 400.000 aportados (+1.01%); mismos aportes en MEP: $ 388.732.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.00% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.69% mensual vs 4.58% del último mes → cobertura barata.
- Brecha MEP/oficial 0.5%.
- Riesgo país 877 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 41807 VN | $ 44.963 | $ 36 |
| cedears_etf | SPY | 2 acciones | $ 40.640 | $ 33 |
| hard_dollar | AL30 | 35 VN | $ 29.796 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 34.509 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 399.554 sobre $ 400.000 aportados (-0.11%); mismos aportes en MEP: $ 388.732.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.00% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.69% mensual vs 4.58% del último mes → cobertura barata.
- Brecha MEP/oficial 0.5%.
- Riesgo país 877 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 20.990 | $ 17 |
| cedears | AMZN | 7 acciones | $ 21.210 | $ 17 |
| cedears | EEM | 1 acciones | $ 19.510 | $ 16 |
| acciones_arg | GGAL | 3 acciones | $ 15.555 | $ 12 |
| acciones_arg | PAMP | 4 acciones | $ 18.480 | $ 15 |
| acciones_arg | BMA | 1 acciones | $ 10.130 | $ 8 |
| liquidez | CAUCION/FCI MM |  | $ 44.040 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 379.215 sobre $ 400.000 aportados (-5.20%); mismos aportes en MEP: $ 388.732.

## Alertas

- [ALTA] NVDA · investigación oficial: New York Attorney General Letitia James opened probe into Nvidia - CNN
- [ALTA] XOM · investigación oficial: Egypt, ExxonMobil probe accelerating plans to transport Cypriot gas - Egyptian Gazette
- [ALTA] BABA · investigación oficial: Alibaba Executive's Firm Draws Attention in Nvidia Export Probe - Mena FN
- [ALTA] WMT · investigación oficial: India court pauses probe of Walmart's Myntra after potential $535 million penalty warning - Reuters
- [ALTA] BABA · investigación oficial: Alibaba executive's firm linked to companies in Nvidia chip smuggling probe: Report - Anadolu Ajansı
- [ALTA] BABA · investigación oficial: Alibaba Faces New Scrutiny in Nvidia Chip Probe - TipRanks
- [ALTA] BABA · investigación oficial: Alibaba Executive-Linked Firm Obtained Restricted Nvidia Chips, Probe Finds - BigGo Finance
- [ALTA] NVDA · Salida o reemplazo del CEO según el 8-K: «Chief Executive Officer Compensation Jen-Hsun Huang, the Company&#8217;s President and Chief Executive Officer, resigned on November 11, 2026 due to his violati…» (8-K ítem 5.02)
- [MEDIA] AAPL · aranceles / sanciones: Tim Cook Promised to Put Apple’s Tariff Refunds Into American Manufacturing. Now, Apple Is Committing $8.5 Billion to Micron for Memory Made in Virginia
- [MEDIA] MX · El peso mexicano se debilita: +0.3% en 5 ruedas, +6.9% en un mes (afecta: EWW, MELI, WMT)
- [MEDIA] AAPL · demandas: Apple's document handling in Epic vs Apple lawsuit subject of yet another Epic complaint - AppleInsider
- [MEDIA] AAPL · demandas: Apple AirTag Lawyers Appointed to MDL Leadership Roles in Unauthorized Tracking Lawsuits - AboutLawsuits.com
- [MEDIA] MSFT · demandas: Lawsuit against Microsoft in the "kickbacks" case from Valve dismissed in court - WN Hub
- [MEDIA] GOOGL · demandas: Anthropic, OpenAI, Meta, SpaceX, Alphabet sued by four states over safety concerns - CNBC
- [MEDIA] WMT · retiro de productos: Flower Foods recalls 36 bread brands, affecting Walmart's private label, Dave's Killer Bread
- [MEDIA] WMT · demandas: Walmart sued over tariffs: Will customers get refunds? - AL.com
- [MEDIA] WMT · demandas: Texan at center of Walmart class action after $3B payout - MySA
- [MEDIA] BRKB · rebaja de analistas: Berkshire Hathaway At $500 Would Be A Christmas Gift (Rating Downgrade) (NYSE:BRK.A) - Seeking Alpha
- [MEDIA] AMZN · demandas: Amazon owes weight-loss brand $27.8 million in trademark lawsuit, US jury says - Reuters
- [MEDIA] AMZN · demandas: Amazon hit with class action lawsuit over alleged unpaid wages in Colorado - Top Class Actions
- [MEDIA] TSLA · demandas: Dad, 14-year-old son killed after Tesla doors wouldn’t open following fiery crash, lawsuit says - WCAX
- [MEDIA] TSLA · demandas: Tesla faces proposed Canadian class action lawsuit over Full Self-Driving hardware - Drive Tesla Canada
- [MEDIA] TSLA · demandas: Tesla Once Again Hit With Class Action Lawsuit in Canada - Le Guide de l'auto
- [MEDIA] TSLA · demandas: Father and 14-year-old son survived Tesla crash but burned to death after doors allegedly trapped them inside, lawsuit says - Howl.Link
- [MEDIA] AMD · rebaja de analistas: AMD Stock: Why You Should Consider Put Options (Rating Downgrade) (NASDAQ:AMD) - Seeking Alpha

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +18% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: KO.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+6%) frente a -16% en 3 meses. Puede ser el comienzo de una tendencia.
- **corrección en tendencia** · SPY corrige (RSI 30) pero sigue sobre su media de 200 ruedas y sube +17% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · DIA corrige (RSI 37) pero sigue sobre su media de 200 ruedas y sube +16% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · XLE corrige (RSI 21) pero sigue sobre su media de 200 ruedas y sube +45% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · XLF corrige (RSI 24) pero sigue sobre su media de 200 ruedas y sube +15% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · AAPL corrige (RSI 15) pero sigue sobre su media de 200 ruedas y sube +31% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · KO corrige (RSI 21) pero sigue sobre su media de 200 ruedas y sube +51% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 27) pero sigue sobre su media de 200 ruedas y sube +42% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · V corrige (RSI 35) pero sigue sobre su media de 200 ruedas y sube +46% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · CVX corrige (RSI 9) pero sigue sobre su media de 200 ruedas y sube +47% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · BRKB corrige (RSI 31) pero sigue sobre su media de 200 ruedas y sube +26% en 12 meses: posible punto de entrada.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | -2.5% | +18.1% | 2/2 | WMT, KO |
| tecnología | -5.2% | +1.2% | 6/8 | META, TSLA, AAPL |
| petróleo | -8.1% | -4.2% | 3/5 | CVX, XOM, XLE |
| energía argentina | +6.1% | -16.2% | 0/7 | CEPU, TRAN, TGNO4 |
| bancos | -5.6% | -18.3% | 2/7 | XLF, VALO, JPM |
| minería | -9.4% | -18.5% | 1/4 | BHP, NEM, FCX |
| materiales | -11.8% | -26.0% | 0/3 | BHP, FCX, VALE |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | -3.5% | -0.4% | +16.7% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | -2.7% | -1.8% | +20.7% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | -1.5% | -2.3% | +17.8% | alcista |
| Emergentes (EEM) | -4.1% | -9.9% | +18.1% | bajista |
| Argentina (acciones, en pesos) (Merval*) | +5.6% | -16.2% | -21.9% | bajista |
| Brasil (EWZ) | -6.9% | -17.6% | -3.0% | bajista |

### Papeles a revisar (semáforo rojo)

- BABA: está -31% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Alibaba Executive's Firm Draws Attention in Nvidia Export Probe - Mena FN; alerta alta (noticia): investigación oficial: Alibaba executive's firm linked to companies in Nvidia chip smuggling probe: Report - Anadolu Ajansı
- BBAR: está -50% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BHP: está -22% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- BMA: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BYMA: está -32% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CRES: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -11% en el último mes
- EDN: está -43% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EWZ: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- FCX: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -15% en el último mes
- GGAL: está -39% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- GOOGL: está -22% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (noticia): demandas: Anthropic, OpenAI, Meta, SpaceX, Alphabet sued by four states over safety concerns - CNBC
- MELI: está -22% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El peso mexicano se debilita: +0.3% en 5 ruedas, +6.9% en un mes
- NVDA: está -44% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: New York Attorney General Letitia James opened probe into Nvidia - CNN; alerta alta (evento): Salida o reemplazo del CEO según el 8-K: «Chief Executive Officer Compensation Jen-Hsun Huang, the Company&#8217;s President and Chief Executive Officer, resigned on November 11, 2026 due to his violati…» (8-K ítem 5.02)
- PBR: está -39% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -14% en el último mes
- SUPV: está -46% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGSU2: está -24% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TRAN: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- VALE: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -12% en el último mes
- VALO: está -21% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- WMT: alerta alta (noticia): investigación oficial: India court pauses probe of Walmart's Myntra after potential $535 million penalty warning - Reuters; alerta media (pais): El peso mexicano se debilita: +0.3% en 5 ruedas, +6.9% en un mes; alerta media (noticia): retiro de productos: Flower Foods recalls 36 bread brands, affecting Walmart's private label, Dave's Killer Bread
- XOM: alerta alta (noticia): investigación oficial: Egypt, ExxonMobil probe accelerating plans to transport Cypriot gas - Egyptian Gazette; está -17% debajo de su máximo de 6 meses; bajó -10% en el último mes
- YPFD: está -36% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 20.3 | – |
| BMA (Macro Bank Inc.) | 2024-12-31 20-F | – | 8% | – | último dato en la SEC: 2024-12-31 |
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 14.1 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
- AMZN: Cathie Wood’s ARK Invest Loads Up On ABSI Stock For A Second Day, Offloads NVDA, AMZN, META, PLTR, SHOP (Yahoo Finance, 2026-12-17)
- AMZN: MacKenzie Scott Just Gave Feeding America $1 Billion, About 1% of What Her Amazon Shares From the Jeff Bezos Divorce Would Be Worth Today. Here’s What a 66-Year-Old Who Bought Amazon That Day Saves by Giving the Way She Does (Yahoo Finance, 2026-12-17)
- AMZN: Amazon, Microsoft Join Google, Meta In Trump’s AI Safety Pact: What It Means For Big Tech (Yahoo Finance, 2026-12-17)
- BMA: IRSA, Banco Macro, Loma Negra y Transener recompran acciones con Merval 40% abajo de su pico en dólares - Bloomberg Línea (Bloomberg Línea, 2026-12-15)
- BMA: Siete empresas del Merval salieron a recomprar sus acciones - Diario Mendoza (Diario Mendoza, 2026-12-15)
- BMA: Empresas argentinas recompran acciones para frenar las caídas - Impacto Castex (Impacto Castex, 2026-12-15)
- CVX: Chevron (CVX) Gets Texas Approval For 2.7 Gigawatt Power Plant In Permian Basin (Yahoo Finance, 2026-12-17)
- CVX: Exxon Mobil Stocks Move Lower After Signing Iraq Term Sheet for Majnoon Oilfield (Yahoo Finance, 2026-12-16)
- CVX: Musk: EVs Win on Efficiency “Even if the Whole Grid Is Powered by Hydrocarbons.” Bad News for Exxon and Chevron (Yahoo Finance, 2026-12-16)
- PAMP: Pampa se anticipa a las privatizaciones y acuerda comprarle a AES acciones en tres centrales eléctricas - Bloomberg Línea (Bloomberg Línea, 2026-12-15)
- PAMP: La empresa estadounidense AES reduce su presencia en Argentina y vende acciones de termoeléctricas a Pampa Energía - Perfil (Perfil, 2026-12-14)
- PAMP: Pampa Energía aumentó su participación en dos termoeléctricas que serán privatizadas a comienzos de 2027 - Infobae (Infobae, 2026-12-14)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +47.8% | +45.1% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +83.3% | +70.7% (SPY) | -20.6% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +42.3% | +83.8% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +47.8% | 23.2% | -14.5% | 2.06 | +45.1% | 1.54 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +39.9% | 22.1% | -19.6% | 1.8 | +45.1% | 1.54 |
| moderado_cedears_etf | 6m+12m / vol | +45.3% | 22.4% | -15.9% | 2.02 | +45.1% | 1.54 |
| moderado_cedears_etf | actual, top 5 | +60.5% | 20.4% | -12.3% | 2.96 | +70.7% | 2.11 |
| moderado_cedears_etf | actual, sin filtros | +44.9% | 24.8% | -14.4% | 1.81 | +45.1% | 1.54 |
| riesgoso_cedears | actual (12m) | +83.3% | 45.6% | -20.6% | 1.83 | +70.7% | 2.11 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +50.1% | 39.3% | -20.4% | 1.27 | +70.7% | 2.11 |
| riesgoso_cedears | 6m+12m / vol | +69.6% | 34.3% | -14.5% | 2.03 | +70.7% | 2.11 |
| riesgoso_cedears | actual, top 5 | +78.8% | 44.6% | -14.8% | 1.76 | +70.7% | 2.11 |
| riesgoso_cedears | actual, sin filtros | +86.1% | 45.7% | -16.9% | 1.88 | +70.7% | 2.11 |
| riesgoso_acciones_arg | actual (12m) | +42.3% | 63.1% | -50.7% | 0.67 | +83.8% | 1.35 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +25.7% | 51.6% | -58.9% | 0.5 | +83.8% | 1.35 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +83.8% | 1.35 |
| riesgoso_acciones_arg | actual, top 5 | +50.5% | 55.9% | -52.9% | 0.9 | +83.8% | 1.35 |
| riesgoso_acciones_arg | actual, sin filtros | +43.7% | 57.5% | -51.6% | 0.76 | +83.8% | 1.35 |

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
- calendario_balances: ok (nasdaq, 78 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: fallaron 13: XLK, XLV, XLI, XLU, XLP, XLY, XLB, GLD
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 26 con noticias)
- alertas: ok (8 altas, 41 medias, 13 bajas)
- bcra_badlar_serie: ok
