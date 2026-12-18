# Detector de oportunidades — 2026-12-18

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 1.5
- TNA plazo fijo prom. (%): 20.93
- Dólar oficial: 1645.0
- Dólar MEP: 1678.5
- Dólar CCL: 1746.7
- Riesgo país (pb): 816.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 4.21

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| S29E7 | 27.82% | X29E7 | 27.91% | -0.01% |
| S16F7 | 28.29% | X29E7 | 27.91% | 0.02% |
| S26F7 | 27.91% | X29E7 | 27.91% | 0.0% |
| T30A7 | 29.84% | TZXA7 | 5.95% | 1.71% |
| T31Y7 | 30.02% | TZXY7 | 6.04% | 1.71% |
| T30J7 | 30.83% | TZX27 | 5.85% | 1.78% |
| S16L7 | 31.25% | TZX27 | 5.85% | 1.81% |
| TY30P | 31.45% | TXMJ0 | 7.31% | 1.71% |

## Soberanos en dólares

- AL30: TIR 13.6% · duration 1.64 · paridad 82.7% · precio USD 52.95
- GD30: TIR 12.12% · duration 1.65 · paridad 84.5% · precio USD 54.1
- AL29: TIR 11.77% · duration 1.22 · paridad 88.4% · precio USD 53.05
- GD29: TIR 10.22% · duration 1.23 · paridad 90.0% · precio USD 53.97
- AE38: TIR 14.3% · duration 4.03 · paridad 70.4% · precio USD 70.41
- AL35: TIR 13.45% · duration 5.03 · paridad 67.7% · precio USD 67.74
- AL41: TIR 12.97% · duration 5.29 · paridad 64.1% · precio USD 64.06
- GD35: TIR 12.18% · duration 5.08 · paridad 71.7% · precio USD 71.72
- GD38: TIR 12.03% · duration 4.21 · paridad 76.5% · precio USD 76.5
- GD41: TIR 11.75% · duration 5.43 · paridad 67.9% · precio USD 67.9
- GD46: TIR 11.28% · duration 5.79 · paridad 69.3% · precio USD 63.0

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.00% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.77% mensual vs 4.21% del último mes → cobertura barata.
- Brecha MEP/oficial 2.0%.
- Riesgo país 816 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 55681 VN | $ 59.952 | $ 48 |
| dollar_linked | D29E7 | 27 VN | $ 43.405 | $ 35 |
| liquidez | CAUCION/FCI MM |  | $ 46.560 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 404.303 sobre $ 400.000 aportados (+1.08%); mismos aportes en MEP: $ 394.586.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.00% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.77% mensual vs 4.21% del último mes → cobertura barata.
- Brecha MEP/oficial 2.0%.
- Riesgo país 816 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 41760 VN | $ 44.963 | $ 36 |
| hard_dollar | AL30 | 34 VN | $ 29.648 | $ 24 |
| cedears_etf | EEM | 1 acciones | $ 20.080 | $ 16 |
| cedears_etf | SPY | 1 acciones | $ 20.910 | $ 17 |
| liquidez | CAUCION/FCI MM |  | $ 34.307 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 403.168 sobre $ 400.000 aportados (+0.79%); mismos aportes en MEP: $ 394.586.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.00% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.77% mensual vs 4.21% del último mes → cobertura barata.
- Brecha MEP/oficial 2.0%.
- Riesgo país 816 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 21.370 | $ 17 |
| cedears | AMZN | 7 acciones | $ 21.945 | $ 18 |
| cedears | EEM | 1 acciones | $ 20.080 | $ 16 |
| acciones_arg | GGAL | 3 acciones | $ 16.155 | $ 13 |
| acciones_arg | TRAN | 6 acciones | $ 18.720 | $ 15 |
| acciones_arg | PAMP | 4 acciones | $ 19.260 | $ 15 |
| liquidez | CAUCION/FCI MM |  | $ 32.376 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 387.669 sobre $ 400.000 aportados (-3.08%); mismos aportes en MEP: $ 394.586.

## Alertas

- [ALTA] WMT · investigación oficial: Santa Fe police probe pedestrian fatality in Walmart parking lot - Santa Fe New Mexican
- [ALTA] NVDA · investigación oficial: Lutnick open to DOJ investigation of Nvidia CEO - NewsNation
- [ALTA] NVDA · investigación oficial: Lutnick Says Nvidia Risks Penalties, Huang Affair Merits Probe - Bloomberg
- [ALTA] NVDA · investigación oficial: Senators promise Nvidia probe will continue after Lutnick shifts blame - The Christian Science Monitor
- [ALTA] NVDA · investigación oficial: Nvidia saga continues as DOJ reportedly opens probe into Alice Huang - Mashable
- [ALTA] NVDA · investigación oficial: Jacky Liang murder case, G20 deals, Nvidia probe: 7 US-China relations reads - South China Morning Post
- [ALTA] TSLA · investigación oficial: Tesla Robotaxi School Zone Probe: 73% Concerned - shattered.io
- [ALTA] XOM · investigación oficial: Egypt, ExxonMobil probe accelerating plans to transport Cypriot gas - Egyptian Gazette
- [ALTA] WMT · investigación oficial: India court pauses probe of Walmart's Myntra after potential $535 million penalty warning - Reuters
- [ALTA] BABA · investigación oficial: Alibaba executive's firm linked to companies in Nvidia chip smuggling probe: Report - Anadolu Ajansı
- [ALTA] BABA · investigación oficial: Alibaba Faces New Scrutiny in Nvidia Chip Probe - TipRanks
- [ALTA] BABA · investigación oficial: Alibaba Executive-Linked Firm Obtained Restricted Nvidia Chips, Probe Finds - BigGo Finance
- [ALTA] BABA · investigación oficial: Alibaba (BABA) Executive Ties Under Scrutiny in Nvidia Chip Diversion Probe - GuruFocus
- [ALTA] NVDA · Salida o reemplazo del CEO según el 8-K: «Chief Executive Officer Compensation Jen-Hsun Huang, the Company&#8217;s President and Chief Executive Officer, resigned on November 11, 2026 due to his violati…» (8-K ítem 5.02)
- [MEDIA] AAPL · demandas: PSA: it’s your last chance to submit a claim in Apple’s $250 million iPhone AI lawsuit - TechRadar
- [MEDIA] MSFT · demandas: InsideNoVa joins copyright lawsuit against OpenAI, Microsoft - InsideNoVa
- [MEDIA] GOOGL · demandas: GOOGL, GOOG, GOOGM, GOOGN Investors Have Opportunity to Lead Alphabet Inc. Securities Lawsuit - PR Newswire
- [MEDIA] AMZN · demandas: RelaxCube Steam Sauna Fire Lawsuit Alleges Defective Product Sold by Amazon Caused Extensive Property Damage - AboutLawsuits.com
- [MEDIA] AMZN · posible salida del CEO / CFO (verificar; si es oficial aparece en el 8-K): Amazon Pay's India CEO resigns - marketscreener.com
- [MEDIA] BABA · demandas: A lawsuit alleges Alibaba misled investors abou... - Pluang
- [MEDIA] AAPL · demandas: Apple's document handling in Epic vs Apple lawsuit subject of yet another Epic complaint - AppleInsider
- [MEDIA] GOOGL · demandas: Anthropic, OpenAI, Meta, SpaceX, Alphabet sued by four states over safety concerns - CNBC
- [MEDIA] WMT · demandas: Walmart sued over tariffs: Will customers get refunds? - Lehighvalleylive.com
- [MEDIA] WMT · demandas: Texan at center of Walmart class action after $3B payout - MySA
- [MEDIA] WMT · demandas: Walmart Stock Falls For Fifth Session As $2.9 Billion Tariff Refund Lawsuit Raises Investor Concerns - Kotak Neo

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +17% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: KO.
- **sector en crecimiento** · Sector tecnología: +9% en 3 meses (mediana), 6/8 papeles en tendencia alcista. Mejores: META, AMD.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+17%) frente a -13% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector bancos: acelera en el último mes (+4%) frente a -17% en 3 meses. Puede ser el comienzo de una tendencia.
- **corrección en tendencia** · SPY corrige (RSI 40) pero sigue sobre su media de 200 ruedas y sube +21% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · XLE corrige (RSI 30) pero sigue sobre su media de 200 ruedas y sube +47% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · XLF corrige (RSI 21) pero sigue sobre su media de 200 ruedas y sube +17% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · AAPL corrige (RSI 18) pero sigue sobre su media de 200 ruedas y sube +33% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · KO corrige (RSI 21) pero sigue sobre su media de 200 ruedas y sube +51% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 21) pero sigue sobre su media de 200 ruedas y sube +41% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JPM corrige (RSI 20) pero sigue sobre su media de 200 ruedas y sube +11% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · CVX corrige (RSI 19) pero sigue sobre su media de 200 ruedas y sube +49% en 12 meses: posible punto de entrada.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | -3.0% | +16.7% | 2/2 | WMT, KO |
| tecnología | +2.7% | +9.5% | 6/8 | META, TSLA, AMD |
| petróleo | -4.3% | -1.1% | 3/5 | CVX, XLE, XOM |
| energía argentina | +17.4% | -12.8% | 0/7 | TRAN, CEPU, TGNO4 |
| minería | -2.5% | -13.9% | 1/4 | BHP, NEM, FCX |
| bancos | +4.2% | -16.8% | 2/7 | VALO, XLF, JPM |
| materiales | -3.5% | -20.5% | 0/3 | BHP, FCX, VALE |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | +0.9% | +3.1% | +20.7% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | +4.8% | +2.9% | +23.5% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | +0.8% | +0.4% | +22.3% | alcista |
| Emergentes (EEM) | +1.6% | -5.0% | +22.7% | alcista |
| Argentina (acciones, en pesos) (Merval*) | +13.9% | -12.8% | -22.8% | bajista |
| Brasil (EWZ) | -0.5% | -14.2% | +0.3% | bajista |

### Papeles a revisar (semáforo rojo)

- BABA: está -30% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Alibaba executive's firm linked to companies in Nvidia chip smuggling probe: Report - Anadolu Ajansı; alerta alta (noticia): investigación oficial: Alibaba Faces New Scrutiny in Nvidia Chip Probe - TipRanks
- BBAR: está -49% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BMA: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BYMA: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CRES: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EDN: está -42% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EWZ: está -27% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- FCX: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- GGAL: está -37% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- MELI: está -21% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- NVDA: está -38% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Lutnick open to DOJ investigation of Nvidia CEO - NewsNation; alerta alta (noticia): investigación oficial: Lutnick Says Nvidia Risks Penalties, Huang Affair Merits Probe - Bloomberg
- PBR: está -36% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -44% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TRAN: está -20% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TSLA: alerta alta (noticia): investigación oficial: Tesla Robotaxi School Zone Probe: 73% Concerned - shattered.io; está -12% debajo de su máximo de 6 meses; alerta media (noticia): demandas: Dad, 14-year-old son killed after Tesla doors wouldn’t open following fiery crash, lawsuit says - KWQC
- VALE: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- WMT: alerta alta (noticia): investigación oficial: Santa Fe police probe pedestrian fatality in Walmart parking lot - Santa Fe New Mexican; alerta alta (noticia): investigación oficial: India court pauses probe of Walmart's Myntra after potential $535 million penalty warning - Reuters; alerta media (noticia): demandas: Walmart sued over tariffs: Will customers get refunds? - Lehighvalleylive.com
- XOM: alerta alta (noticia): investigación oficial: Egypt, ExxonMobil probe accelerating plans to transport Cypriot gas - Egyptian Gazette; está -16% debajo de su máximo de 6 meses; el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- YPFD: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 21.0 | – |
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 14.4 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
| TRAN () | –  | – | – | – | – |
- AMZN: NYC passes Mamdani-backed bill that Amazon said will make it move delivery operations out of the city (Yahoo Finance, 2026-12-17)
- AMZN: Amazon faces new NYC delivery curbs as lawmakers pass Mamdani-backed bill (Yahoo Finance, 2026-12-17)
- AMZN: Amazon’s Mix of Enterprise, Frontier Models and Custom Chips Is “Underappreciated by the Market,” per Eric Sheridan. Time to Buy? (Yahoo Finance, 2026-12-17)
- CVX: Here's Why Chevron (CVX) Gained But Lagged the Market Today (Yahoo Finance, 2026-12-17)
- CVX: How Power Plant Approval At Chevron (CVX) Has Changed Its Investment Story (Yahoo Finance, 2026-12-17)
- CVX: Chevron Stocks Rise 2.06% as Gulf Tanker Attacks Lift Oil Prices (Yahoo Finance, 2026-12-17)
- PAMP: Pampa se anticipa a las privatizaciones y acuerda comprarle a AES acciones en tres centrales eléctricas - Bloomberg Línea (Bloomberg Línea, 2026-12-15)
- PAMP: La empresa estadounidense AES reduce su presencia en Argentina y vende acciones de termoeléctricas a Pampa Energía - Perfil (Perfil, 2026-12-14)
- PAMP: Pampa Energía aumentó su participación en dos termoeléctricas que serán privatizadas a comienzos de 2027 - Infobae (Infobae, 2026-12-14)
- TRAN: El presidente de la Asamblea Nacional, Tran Thanh Man, afirma: Mejorar la vida de las personas es el principal indicador clave de rendimiento. - Vietnam.vn (Vietnam.vn, 2026-12-17)
- TRAN: El presidente de la compañía gastó dinero en comprar acciones a más de cuatro veces su precio de mercado. - Vietnam.vn (Vietnam.vn, 2026-12-14)
- TRAN: El presidente de la Asamblea Nacional, Tran Thanh Man, declaró: "Para 2027, la Asamblea Nacional debe reafirmar su papel a través de la calidad y los resultados finales". - Vietnam.vn (Vietnam.vn, 2026-12-17)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +48.9% | +46.3% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +83.8% | +72.0% (SPY) | -19.6% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +44.0% | +85.2% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +48.9% | 22.9% | -14.5% | 2.13 | +46.3% | 1.6 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +40.9% | 21.9% | -19.6% | 1.87 | +46.3% | 1.6 |
| moderado_cedears_etf | 6m+12m / vol | +46.3% | 22.1% | -15.9% | 2.09 | +46.3% | 1.6 |
| moderado_cedears_etf | actual, top 5 | +61.6% | 20.2% | -12.3% | 3.06 | +72.0% | 2.16 |
| moderado_cedears_etf | actual, sin filtros | +46.0% | 24.5% | -14.4% | 1.88 | +46.3% | 1.6 |
| riesgoso_cedears | actual (12m) | +83.8% | 45.5% | -19.6% | 1.84 | +72.0% | 2.16 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +50.3% | 39.3% | -20.4% | 1.28 | +72.0% | 2.16 |
| riesgoso_cedears | 6m+12m / vol | +69.5% | 34.3% | -14.5% | 2.03 | +72.0% | 2.16 |
| riesgoso_cedears | actual, top 5 | +79.2% | 44.6% | -14.4% | 1.78 | +72.0% | 2.16 |
| riesgoso_cedears | actual, sin filtros | +88.2% | 45.5% | -16.9% | 1.94 | +72.0% | 2.16 |
| riesgoso_acciones_arg | actual (12m) | +44.0% | 63.1% | -50.7% | 0.7 | +85.2% | 1.37 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.1% | 51.6% | -58.4% | 0.51 | +85.2% | 1.37 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +85.2% | 1.37 |
| riesgoso_acciones_arg | actual, top 5 | +52.4% | 55.9% | -52.9% | 0.94 | +85.2% | 1.37 |
| riesgoso_acciones_arg | actual, sin filtros | +45.5% | 57.5% | -51.6% | 0.79 | +85.2% | 1.37 |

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
- sec_y_noticias: ok (30 balances, 26 con noticias)
- alertas: ok (14 altas, 37 medias, 14 bajas)
- bcra_badlar_serie: ok
