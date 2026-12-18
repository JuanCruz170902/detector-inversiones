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

- AL30: TIR 13.55% · duration 1.64 · paridad 82.8% · precio USD 52.99
- GD30: TIR 11.15% · duration 1.66 · paridad 85.8% · precio USD 54.89
- AL29: TIR 11.01% · duration 1.23 · paridad 89.2% · precio USD 53.5
- GD29: TIR 9.61% · duration 1.24 · paridad 90.6% · precio USD 54.34
- AE38: TIR 13.83% · duration 4.07 · paridad 71.6% · precio USD 71.6
- AL35: TIR 13.13% · duration 5.04 · paridad 68.7% · precio USD 68.72
- AL41: TIR 12.63% · duration 5.33 · paridad 65.1% · precio USD 65.08
- GD35: TIR 12.05% · duration 5.09 · paridad 72.1% · precio USD 72.14
- GD38: TIR 11.72% · duration 4.24 · paridad 77.4% · precio USD 77.4
- GD41: TIR 11.62% · duration 5.45 · paridad 68.3% · precio USD 68.33
- GD46: TIR 11.02% · duration 5.85 · paridad 70.2% · precio USD 63.85

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.00% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.66% mensual vs 4.21% del último mes → cobertura barata.
- Brecha MEP/oficial 2.0%.
- Riesgo país 816 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 55681 VN | $ 59.952 | $ 48 |
| dollar_linked | D12M7 | 28 VN | $ 44.800 | $ 36 |
| liquidez | CAUCION/FCI MM |  | $ 45.164 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 405.281 sobre $ 400.000 aportados (+1.32%); mismos aportes en MEP: $ 394.586.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.00% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.66% mensual vs 4.21% del último mes → cobertura barata.
- Brecha MEP/oficial 2.0%.
- Riesgo país 816 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 41760 VN | $ 44.963 | $ 36 |
| hard_dollar | AL30 | 34 VN | $ 29.832 | $ 24 |
| cedears_etf | EEM | 1 acciones | $ 20.050 | $ 16 |
| cedears_etf | SPY | 1 acciones | $ 21.260 | $ 17 |
| liquidez | CAUCION/FCI MM |  | $ 33.803 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 405.780 sobre $ 400.000 aportados (+1.44%); mismos aportes en MEP: $ 394.586.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.00% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.66% mensual vs 4.21% del último mes → cobertura barata.
- Brecha MEP/oficial 2.0%.
- Riesgo país 816 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 21.890 | $ 18 |
| cedears | AMZN | 6 acciones | $ 19.320 | $ 15 |
| cedears | EEM | 1 acciones | $ 20.050 | $ 16 |
| acciones_arg | GGAL | 3 acciones | $ 16.455 | $ 13 |
| acciones_arg | PAMP | 4 acciones | $ 19.670 | $ 16 |
| acciones_arg | BMA | 1 acciones | $ 10.520 | $ 8 |
| liquidez | CAUCION/FCI MM |  | $ 42.009 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 395.598 sobre $ 400.000 aportados (-1.10%); mismos aportes en MEP: $ 394.586.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| S&P 500 | rebote: Mercado muy castigado que podría encontrar alivio hacia fin de año; VIX en 24,5 (2026-12-16) | en la propuesta (SPY); momentum 12m +21% | sí |
| Merval USD (CCL) | alcista: Jornada muy positiva con suba de 3,6% en CCL apoyada en noticias locales y mejor clima externo (2026-12-18) | en la propuesta del perfil riesgoso (BMA, GGAL, PAMP) | sí |
| Merval pesos | rebote: Frenó en 77.027 y recuperación en curso (2026-12-14) | en la propuesta del perfil riesgoso (BMA, GGAL, PAMP) | sí |
| Nasdaq 100 | rebote: Posible alivio de fin de año tras la fuerte corrección (2026-12-16) | apto pero no propuesto; momentum 12m +24% | sí |
| Bonos soberanos | alcista: Seguidilla de buenas noticias locales; riesgo país bajó a 816 bps (2026-12-18) | en la propuesta moderada (AL30, TIR 13.55%) | sí |

## Alertas

- [ALTA] NVDA · investigación oficial: EXCLUSIVE: DOJ tried to question Commerce official on role in Nvidia chip smuggling probe - Reuters
- [ALTA] NVDA · investigación oficial: Foxconn helps probe into theft of Nvidia chips - Taipei Times
- [ALTA] WMT · investigación oficial: Santa Fe police probe pedestrian fatality in Walmart parking lot - Santa Fe New Mexican
- [ALTA] NVDA · investigación oficial: Senators promise Nvidia probe will continue after Lutnick shifts blame - The Christian Science Monitor
- [ALTA] TSLA · investigación oficial: Tesla Robotaxi School Zone Probe: 73% Concerned - shattered.io
- [ALTA] NVDA · investigación oficial: New York Attorney General Letitia James opened probe into Nvidia - CNN
- [ALTA] XOM · investigación oficial: Egypt, ExxonMobil probe accelerating plans to transport Cypriot gas - Egyptian Gazette
- [ALTA] BABA · investigación oficial: Alibaba Executive's Firm Draws Attention in Nvidia Export Probe - Mena FN
- [ALTA] NVDA · Salida o reemplazo del CEO según el 8-K: «Chief Executive Officer Compensation Jen-Hsun Huang, the Company&#8217;s President and Chief Executive Officer, resigned on November 11, 2026 due to his violati…» (8-K ítem 5.02)
- [MEDIA] AAPL · rebaja de analistas: Apple: A Safe Haven At An Unsafe Valuation (Rating Downgrade) - Seeking Alpha
- [MEDIA] MSFT · demandas: Microsoft (MSFT) Faces Lawsuit From Four States Over AI Safety - Yahoo Finance
- [MEDIA] AMZN · rebaja de analistas: Amazon: Mamdani's New York Could Set A Costly Precedent (Rating Downgrade) (NASDAQ:AMZN) - Seeking Alpha
- [MEDIA] KO · demandas: Class action lawsuit claims Coca-Cola violated TCPA by texting after opt-out requests - Top Class Actions
- [MEDIA] WMT · aranceles / sanciones: Senate Democrat Calls on Amazon, Walmart, Nike, Gap Inc. to Tariff Refunds to Consumers
- [MEDIA] AAPL · demandas: PSA: it’s your last chance to submit a claim in Apple’s $250 million iPhone AI lawsuit - TechRadar
- [MEDIA] AAPL · demandas: Apple to pay $95M to settle lawsuit accusing Siri of eavesdropping - WYFF
- [MEDIA] MSFT · demandas: InsideNoVa joins copyright lawsuit against OpenAI, Microsoft - InsideNoVa
- [MEDIA] MSFT · demandas: Microsoft data centers in New Jersey and France face lawsuits - Data Center Dynamics
- [MEDIA] GOOGL · demandas: GOOGL, GOOG, GOOGM, GOOGN Investors Have Opportunity to Lead Alphabet Inc. Securities Lawsuit - PR Newswire
- [MEDIA] AMZN · demandas: RelaxCube Steam Sauna Fire Lawsuit Alleges Defective Product Sold by Amazon Caused Extensive Property Damage - AboutLawsuits.com
- [MEDIA] AMZN · posible salida del CEO / CFO (verificar; si es oficial aparece en el 8-K): Amazon Pay's India CEO resigns - marketscreener.com
- [MEDIA] AAPL · demandas: Apple's document handling in Epic vs Apple lawsuit subject of yet another Epic complaint - AppleInsider
- [MEDIA] GOOGL · demandas: Anthropic, OpenAI, Meta, SpaceX, Alphabet sued by four states over safety concerns - CNBC
- [MEDIA] WMT · demandas: Walmart sued over tariffs: Will customers get refunds? - AL.com
- [MEDIA] WMT · demandas: Texan at center of Walmart class action after $3B payout - MySA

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

- BABA: está -30% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Alibaba Executive's Firm Draws Attention in Nvidia Export Probe - Mena FN; debajo de su media de 200 ruedas (tendencia bajista)
- BBAR: está -49% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BMA: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BYMA: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CRES: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EDN: está -42% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EWZ: está -27% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- FCX: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- GGAL: está -37% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- MELI: está -21% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- NVDA: está -38% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: EXCLUSIVE: DOJ tried to question Commerce official on role in Nvidia chip smuggling probe - Reuters; alerta alta (noticia): investigación oficial: Foxconn helps probe into theft of Nvidia chips - Taipei Times
- PBR: está -36% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -44% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TRAN: está -20% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TSLA: alerta alta (noticia): investigación oficial: Tesla Robotaxi School Zone Probe: 73% Concerned - shattered.io; está -12% debajo de su máximo de 6 meses; alerta media (noticia): demandas: Dad, 14-year-old son killed after Tesla doors wouldn’t open following fiery crash, lawsuit says - WCAX
- VALE: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- WMT: alerta alta (noticia): investigación oficial: Santa Fe police probe pedestrian fatality in Walmart parking lot - Santa Fe New Mexican; alerta media (noticia): aranceles / sanciones: Senate Democrat Calls on Amazon, Walmart, Nike, Gap Inc. to Tariff Refunds to Consumers; alerta media (noticia): demandas: Walmart sued over tariffs: Will customers get refunds? - AL.com
- XOM: alerta alta (noticia): investigación oficial: Egypt, ExxonMobil probe accelerating plans to transport Cypriot gas - Egyptian Gazette; está -16% debajo de su máximo de 6 meses; el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- YPFD: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 21.5 | – |
| BMA (Macro Bank Inc.) | 2024-12-31 20-F | – | 8% | – | último dato en la SEC: 2024-12-31 |
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 14.7 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
- AMZN: Is the stock market rally a trap for investors? Is the Nike turnaround an illusion? (Yahoo Finance, 2026-12-18)
- AMZN: Will NYC's new delivery rules drive up Amazon prices? (Yahoo Finance, 2026-12-18)
- AMZN: The Nasdaq Is in a Correction. 2 Consumer Stocks to Buy and Hold Through the Volatility (Yahoo Finance, 2026-12-18)
- BMA: IRSA, Banco Macro, Loma Negra y Transener recompran acciones con Merval 40% abajo de su pico en dólares - Bloomberg Línea (Bloomberg Línea, 2026-12-15)
- BMA: Siete empresas del Merval salieron a recomprar sus acciones - Diario Mendoza (Diario Mendoza, 2026-12-15)
- BMA: Empresas argentinas recompran acciones para frenar las caídas - Impacto Castex (Impacto Castex, 2026-12-15)
- CVX: The Unstoppable $50,000 Dividend Income Portfolio You Can Hold Forever (Yahoo Finance, 2026-12-18)
- CVX: Rising Crude Oil Prices and Geopolitical Uncertainty Fuel Rally in Chevron Corp. (CVX) (Yahoo Finance, 2026-12-18)
- CVX: Here's Why Chevron (CVX) Gained But Lagged the Market Today (Yahoo Finance, 2026-12-17)
- PAMP: La apuesta de Mindlin por Pampa Energía: más acciones y un nuevo negocio que podría representar un tercio del EBIDTA - Bloomberg Línea (Bloomberg Línea, 2026-12-18)
- PAMP: La empresa estadounidense AES reduce su presencia en Argentina y vende acciones de termoeléctricas a Pampa Energía - Perfil (Perfil, 2026-12-14)
- PAMP: Pampa Energía aumentó su participación en dos termoeléctricas que serán privatizadas a comienzos de 2027 - Infobae (Infobae, 2026-12-14)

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
- sec_y_noticias: ok (30 balances, 27 con noticias)
- alertas: ok (9 altas, 38 medias, 18 bajas)
- bcra_badlar_serie: ok
