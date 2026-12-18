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
- Devaluación A3500 último mes (%): 4.4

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

- AL30: TIR 14.46% · duration 1.63 · paridad 81.7% · precio USD 52.3
- GD30: TIR 12.12% · duration 1.65 · paridad 84.5% · precio USD 54.1
- AL29: TIR 11.01% · duration 1.23 · paridad 89.2% · precio USD 53.5
- GD29: TIR 9.24% · duration 1.24 · paridad 91.0% · precio USD 54.57
- AE38: TIR 13.99% · duration 4.06 · paridad 71.2% · precio USD 71.2
- AL35: TIR 13.14% · duration 5.04 · paridad 68.7% · precio USD 68.69
- AL41: TIR 12.85% · duration 5.3 · paridad 64.4% · precio USD 64.41
- GD35: TIR 12.19% · duration 5.08 · paridad 71.7% · precio USD 71.7
- GD41: TIR 11.8% · duration 5.43 · paridad 67.7% · precio USD 67.72
- GD38: TIR 11.78% · duration 4.23 · paridad 77.2% · precio USD 77.2
- GD46: TIR 11.19% · duration 5.81 · paridad 69.6% · precio USD 63.28

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.00% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.79% mensual vs 4.40% del último mes → cobertura barata.
- Brecha MEP/oficial 2.0%.
- Riesgo país 816 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 55681 VN | $ 59.952 | $ 48 |
| dollar_linked | D29E7 | 27 VN | $ 43.562 | $ 35 |
| liquidez | CAUCION/FCI MM |  | $ 46.404 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 404.817 sobre $ 400.000 aportados (+1.20%); mismos aportes en MEP: $ 394.586.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.00% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.79% mensual vs 4.40% del último mes → cobertura barata.
- Brecha MEP/oficial 2.0%.
- Riesgo país 816 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 41760 VN | $ 44.963 | $ 36 |
| cedears_etf | SPY | 2 acciones | $ 42.460 | $ 34 |
| hard_dollar | AL30 | 34 VN | $ 29.570 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 32.914 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 404.392 sobre $ 400.000 aportados (+1.10%); mismos aportes en MEP: $ 394.586.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.00% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.79% mensual vs 4.40% del último mes → cobertura barata.
- Brecha MEP/oficial 2.0%.
- Riesgo país 816 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 21.880 | $ 18 |
| cedears | AMZN | 7 acciones | $ 22.418 | $ 18 |
| cedears | SPY | 1 acciones | $ 21.230 | $ 17 |
| acciones_arg | GGAL | 3 acciones | $ 16.785 | $ 13 |
| acciones_arg | PAMP | 4 acciones | $ 19.650 | $ 16 |
| acciones_arg | BMA | 1 acciones | $ 10.560 | $ 8 |
| liquidez | CAUCION/FCI MM |  | $ 37.387 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 393.734 sobre $ 400.000 aportados (-1.57%); mismos aportes en MEP: $ 394.586.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| S&P 500 | rebote: Mercado muy castigado que podría encontrar alivio hacia fin de año; VIX en 24,5 (2026-12-16) | en la propuesta (SPY); momentum 12m +23% | sí |
| Merval USD (CCL) | alcista: Jornada muy positiva con suba de 3,6% en CCL apoyada en noticias locales y mejor clima externo (2026-12-18) | en la propuesta del perfil riesgoso (BMA, GGAL, PAMP) | sí |
| Merval pesos | rebote: Frenó en 77.027 y recuperación en curso (2026-12-14) | en la propuesta del perfil riesgoso (BMA, GGAL, PAMP) | sí |
| Nasdaq 100 | rebote: Posible alivio de fin de año tras la fuerte corrección (2026-12-16) | apto pero no propuesto; momentum 12m +26% | sí |
| Bonos soberanos | alcista: Seguidilla de buenas noticias locales; riesgo país bajó a 816 bps (2026-12-18) | en la propuesta moderada (AL30, TIR 14.46%) | sí |

## Alertas

- [ALTA] NVDA · investigación oficial: Nvidia Probe Tangled in Conflicts as Lawmakers and Trump Hold Shares - La Voce di New York
- [ALTA] NVDA · investigación oficial: DOJ tried to question Commerce official on role in Nvidia chip smuggling probe - Virginia Business
- [ALTA] WMT · investigación oficial: Santa Fe police probe pedestrian fatality in Walmart parking lot - Santa Fe New Mexican
- [ALTA] YPFD · investigación oficial: Preocupación por el ataque contra YPF: qué se sabe de la investigación judicial - Contexto Tucumán
- [ALTA] NVDA · investigación oficial: Senators promise Nvidia probe will continue after Lutnick shifts blame - The Christian Science Monitor
- [ALTA] TSLA · investigación oficial: Tesla Robotaxi School Zone Probe: 73% Concerned - shattered.io
- [ALTA] NVDA · investigación oficial: New York Attorney General Letitia James opened probe into Nvidia - CNN
- [ALTA] XOM · investigación oficial: Egypt, ExxonMobil probe accelerating plans to transport Cypriot gas - Egyptian Gazette
- [ALTA] BABA · investigación oficial: Alibaba Executive's Firm Draws Attention in Nvidia Export Probe - Mena FN
- [ALTA] NVDA · Salida o reemplazo del CEO según el 8-K: «Chief Executive Officer Compensation Jen-Hsun Huang, the Company&#8217;s President and Chief Executive Officer, resigned on November 11, 2026 due to his violati…» (8-K ítem 5.02)
- [MEDIA] AAPL · rebaja de analistas: Apple: A Safe Haven At An Unsafe Valuation (Rating Downgrade) - Seeking Alpha
- [MEDIA] MSFT · demandas: Microsoft (MSFT) Faces Lawsuit From Four States Over AI Safety - Yahoo Finance
- [MEDIA] AMZN · rebaja de analistas: Amazon: Mamdani's New York Could Set A Costly Precedent (Rating Downgrade) (NASDAQ:AMZN) - Seeking Alpha
- [MEDIA] TSLA · demandas: Tesla Model 3 Doors Trapped Father and Son in Fire, Lawsuit Claims - Autoblog
- [MEDIA] KO · demandas: Class action lawsuit claims Coca-Cola violated TCPA by texting after opt-out requests - Top Class Actions
- [MEDIA] AAPL · demandas: PSA: it’s your last chance to submit a claim in Apple’s $250 million iPhone AI lawsuit - TechRadar
- [MEDIA] MSFT · demandas: InsideNoVa joins copyright lawsuit against OpenAI, Microsoft - InsideNoVa
- [MEDIA] GOOGL · demandas: GOOGL, GOOG, GOOGM, GOOGN Investors Have Opportunity to Lead Alphabet Inc. Securities Lawsuit - PR Newswire
- [MEDIA] AMZN · demandas: RelaxCube Steam Sauna Fire Lawsuit Alleges Defective Product Sold by Amazon Caused Extensive Property Damage - AboutLawsuits.com
- [MEDIA] AAPL · demandas: Apple's document handling in Epic vs Apple lawsuit subject of yet another Epic complaint - AppleInsider
- [MEDIA] GOOGL · demandas: Anthropic, OpenAI, Meta, SpaceX, Alphabet sued by four states over safety concerns - CNBC
- [MEDIA] WMT · demandas: Walmart sued over tariffs: Will customers get refunds? - Lehighvalleylive.com
- [MEDIA] WMT · demandas: Texan at center of Walmart class action after $3B payout - MySA
- [MEDIA] BRKB · rebaja de analistas: Berkshire Hathaway At $500 Would Be A Christmas Gift (Rating Downgrade) (NYSE:BRK.A) - Seeking Alpha
- [MEDIA] KO · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +19% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: KO.
- **sector en crecimiento** · Sector tecnología: +12% en 3 meses (mediana), 6/8 papeles en tendencia alcista. Mejores: META, AMZN.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+17%) frente a -11% en 3 meses. Puede ser el comienzo de una tendencia.
- **mercado en crecimiento** · EE.UU. (S&P 500): +6% en 3 meses y en tendencia alcista (medido en pesos, vía SPY).
- **mercado en crecimiento** · EE.UU. tecnología (Nasdaq 100): +5% en 3 meses y en tendencia alcista (medido en pesos, vía QQQ).
- **corrección en tendencia** · XLF corrige (RSI 35) pero sigue sobre su media de 200 ruedas y sube +19% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · AAPL corrige (RSI 32) pero sigue sobre su media de 200 ruedas y sube +40% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · KO corrige (RSI 28) pero sigue sobre su media de 200 ruedas y sube +53% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 27) pero sigue sobre su media de 200 ruedas y sube +45% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JPM corrige (RSI 29) pero sigue sobre su media de 200 ruedas y sube +11% en 12 meses: posible punto de entrada.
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

- BABA: está -30% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Alibaba Executive's Firm Draws Attention in Nvidia Export Probe - Mena FN; debajo de su media de 200 ruedas (tendencia bajista)
- BBAR: está -48% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BMA: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BYMA: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CRES: está -27% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EDN: está -37% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EWZ: está -26% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- FCX: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- GGAL: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- MELI: está -20% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- NVDA: está -36% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Nvidia Probe Tangled in Conflicts as Lawmakers and Trump Hold Shares - La Voce di New York; alerta alta (noticia): investigación oficial: DOJ tried to question Commerce official on role in Nvidia chip smuggling probe - Virginia Business
- PBR: está -35% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -43% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TSLA: alerta alta (noticia): investigación oficial: Tesla Robotaxi School Zone Probe: 73% Concerned - shattered.io; alerta media (noticia): demandas: Tesla Model 3 Doors Trapped Father and Son in Fire, Lawsuit Claims - Autoblog; alerta media (contable): emitió acciones: +19% en circulación
- VALE: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- WMT: alerta alta (noticia): investigación oficial: Santa Fe police probe pedestrian fatality in Walmart parking lot - Santa Fe New Mexican; alerta media (noticia): demandas: Walmart sued over tariffs: Will customers get refunds? - Lehighvalleylive.com; alerta media (noticia): demandas: Texan at center of Walmart class action after $3B payout - MySA
- XOM: alerta alta (noticia): investigación oficial: Egypt, ExxonMobil probe accelerating plans to transport Cypriot gas - Egyptian Gazette; está -13% debajo de su máximo de 6 meses; el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- YPFD: está -31% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Preocupación por el ataque contra YPF: qué se sabe de la investigación judicial - Contexto Tucumán; debajo de su media de 200 ruedas (tendencia bajista)

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 21.4 | – |
| BMA (Macro Bank Inc.) | 2024-12-31 20-F | – | 8% | – | último dato en la SEC: 2024-12-31 |
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 14.7 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
- AMZN: Own Amazon? Its Anthropic Profit Isn't Cash (Yahoo Finance, 2026-12-18)
- AMZN: AI Shopping Agents Will Hand the Power Back to Bargain Hunters in 2027 (Yahoo Finance, 2026-12-18)
- AMZN: Amazon Taps Rival Zipline for Drone Deliveries Starting in 2027 (Yahoo Finance, 2026-12-18)
- BMA: IRSA, Banco Macro, Loma Negra y Transener recompran acciones con Merval 40% abajo de su pico en dólares - Bloomberg Línea (Bloomberg Línea, 2026-12-15)
- BMA: Siete empresas del Merval salieron a recomprar sus acciones - Diario Mendoza (Diario Mendoza, 2026-12-15)
- CVX: Middle East and Africa Robotics Lubricants Market Forecast to Grow from $368.0 Million (2024) to $673.6 Million by 2031, Profiling TotalEnergies, Shell, Chevron & 9 Other Key Players (Yahoo Finance, 2026-12-18)
- CVX: The Unstoppable $50,000 Dividend Income Portfolio You Can Hold Forever (Yahoo Finance, 2026-12-18)
- CVX: Rising Crude Oil Prices and Geopolitical Uncertainty Fuel Rally in Chevron Corp. (CVX) (Yahoo Finance, 2026-12-18)
- PAMP: La apuesta de Mindlin por Pampa Energía: más acciones y un nuevo negocio que podría representar un tercio del EBIDTA - Bloomberg Línea (Bloomberg Línea, 2026-12-18)
- PAMP: Pampa Energía sube un 49% tras señal de infravaloración de InvestingPro Por Investing.com - Investing.com España (Investing.com España, 2026-12-18)
- PAMP: Cómo invertir en Vaca Muerta en 2027 con acciones de YPF, Vista y Pampa Energía - Vaca Muerta News (Vaca Muerta News, 2026-12-16)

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
- sec_y_noticias: ok (30 balances, 27 con noticias)
- alertas: ok (10 altas, 29 medias, 18 bajas)
- bcra_badlar_serie: ok
