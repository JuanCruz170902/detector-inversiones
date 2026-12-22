# Detector de oportunidades — 2026-12-22

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 1.5
- TNA plazo fijo prom. (%): 20.95
- Dólar oficial: 1650.0
- Dólar MEP: 1661.3
- Dólar CCL: 1748.2
- Riesgo país (pb): 805.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 2.51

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

- AL30: TIR 13.71% · duration 1.62 · paridad 82.7% · precio USD 52.94
- GD30: TIR 11.25% · duration 1.65 · paridad 85.7% · precio USD 54.87
- AL29: TIR 11.16% · duration 1.21 · paridad 89.1% · precio USD 53.47
- GD29: TIR 10.43% · duration 1.22 · paridad 89.8% · precio USD 53.9
- AE38: TIR 13.76% · duration 4.06 · paridad 71.9% · precio USD 71.9
- AL35: TIR 13.07% · duration 5.03 · paridad 69.0% · precio USD 69.0
- AL41: TIR 12.56% · duration 5.32 · paridad 65.4% · precio USD 65.4
- GD35: TIR 12.0% · duration 5.08 · paridad 72.4% · precio USD 72.4
- GD38: TIR 11.7% · duration 4.23 · paridad 77.5% · precio USD 77.55
- GD41: TIR 11.68% · duration 5.43 · paridad 68.2% · precio USD 68.2
- GD46: TIR 11.2% · duration 5.8 · paridad 69.7% · precio USD 63.33

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 0.78% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.61% mensual vs 2.51% del último mes → cobertura barata.
- Brecha MEP/oficial 0.7%.
- Riesgo país 805 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 55562 VN | $ 59.951 | $ 48 |
| dollar_linked | D29E7 | 27 VN | $ 43.610 | $ 35 |
| liquidez | CAUCION/FCI MM |  | $ 46.355 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 405.628 sobre $ 400.000 aportados (+1.41%); mismos aportes en MEP: $ 390.542.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 0.78% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.61% mensual vs 2.51% del último mes → cobertura barata.
- Brecha MEP/oficial 0.7%.
- Riesgo país 805 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 41671 VN | $ 44.963 | $ 36 |
| hard_dollar | AL30 | 33 VN | $ 29.192 | $ 23 |
| cedears_etf | SPY | 1 acciones | $ 21.480 | $ 17 |
| cedears_etf | EEM | 1 acciones | $ 20.190 | $ 16 |
| liquidez | CAUCION/FCI MM |  | $ 34.083 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 406.816 sobre $ 400.000 aportados (+1.70%); mismos aportes en MEP: $ 390.542.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 0.78% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.61% mensual vs 2.51% del último mes → cobertura barata.
- Brecha MEP/oficial 0.7%.
- Riesgo país 805 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | AMZN | 6 acciones | $ 19.725 | $ 16 |
| cedears | SPY | 1 acciones | $ 21.480 | $ 17 |
| cedears | WMT | 1 acciones | $ 11.840 | $ 9 |
| acciones_arg | GGAL | 3 acciones | $ 17.010 | $ 14 |
| acciones_arg | PAMP | 3 acciones | $ 15.300 | $ 12 |
| acciones_arg | TRAN | 5 acciones | $ 16.825 | $ 13 |
| liquidez | CAUCION/FCI MM |  | $ 47.738 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 399.285 sobre $ 400.000 aportados (-0.18%); mismos aportes en MEP: $ 390.542.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | rebote: Recuperación en curso desde 1.347,7 hacia la zona de 1.530,7 USD (2026-12-21) | en la propuesta del perfil riesgoso (GGAL, PAMP, TRAN) | sí |
| Merval pesos | rebote: Frenó en 77.027 y recuperación en curso (2026-12-21) | en la propuesta del perfil riesgoso (GGAL, PAMP, TRAN) | sí |
| S&P 500 | cautela: Podría subir hasta 7.300-7.600, pero desde ahí espera que retome la baja hacia 7.000-6.880 o menos (2026-12-21) | en la propuesta (SPY); momentum 12m +24% | **no** |
| Nasdaq 100 | cautela: Fuerte avance semanal, pero enfrenta una resistencia importante en 28.000-29.000 (2026-12-21) | apto pero no propuesto; momentum 12m +26% | **no** |
| Bonos soberanos | alcista: Seguidilla de buenas noticias locales; riesgo país bajó a 816 bps (2026-12-18) | en la propuesta moderada (AL30, TIR 13.71%) | sí |

## Alertas

- [ALTA] GOOGL · investigación oficial: Weekly Recap: Alphabet launched Gemini Titanium and Google's AI content use faces EU probe - TradingView
- [ALTA] NVDA · investigación oficial: House passes bill to curb AI chip smuggling amid Nvidia probe - NBC News
- [ALTA] NVDA · investigación oficial: Singapore Expands Megaspeed Probe in Nvidia Chip Smuggling Case - Law Commentary
- [ALTA] NVDA · investigación oficial: House approves bill to crack down on chip smuggling amid Nvidia probe - CNN
- [ALTA] NVDA · investigación oficial: Singapore launches new probe into Megaspeed, company at center of Nvidia scandal - NBC News
- [ALTA] NVDA · investigación oficial: New York AG Letitia James Launches Probe into Nvidia Leadership over CEO Ties to Singapore Firm - Big 102.1
- [ALTA] YPFD · investigación oficial: Robo a la YPF de Tres Puentes: declararon los imputados y negaron su participación - La Unión Digital
- [ALTA] META · investigación oficial: How UK WhatsApp AI Probe Will Impact Meta (META) Investors - Simply Wall St
- [ALTA] META · investigación oficial: What Does Meta (META) Face From A New UK WhatsApp AI Probe? - Yahoo Finance
- [MEDIA] AAPL · demandas: Apple lawsuit: How to claim part of $250m iPhone 16 settlement - The Independent
- [MEDIA] MSFT · demandas: Sony avoided a lawsuit over tariffs in the US — Microsoft as well - Game World Observer
- [MEDIA] TSLA · demandas: Tesla owner was decapitated in ‘Autopilot’ crash with semitruck, widow’s lawsuit says - NBC News
- [MEDIA] TSLA · demandas: Tesla sued over doctor’s death in ‘Autopilot’ crash with crossing semi - Electrek
- [MEDIA] TSLA · demandas: Tesla doors trapped father, son in deadly fire, lawsuit says - AL.com
- [MEDIA] TSLA · demandas: Dad and 14-Year-Old Son Died in Fiery Crash After Tesla Doors Wouldn’t Open, Lawsuit Alleges - People.com
- [MEDIA] TSLA · demandas: Tesla faces wrongful death lawsuit after father and son were trapped in car fire: “Why couldn’t they get out?” - The Mary Sue
- [MEDIA] TSLA · demandas: Tesla Door Lawsuit: 2 Dead in Georgia Crash - shattered.io
- [MEDIA] TSLA · demandas: Tesla's 'Defective' Doors Trapped Father, 14-Year-Old Son In Burning Car, Lawsuit Claims - NDTV
- [MEDIA] WMT · demandas: Walmart Mainstays Humidifier Lawsuit Claims Defective Heating Components Caused House Fire - AboutLawsuits.com
- [MEDIA] BABA · rebaja de analistas: Alibaba's Moat Rating Downgrade Reflects Market Share Erosion - Morningstar
- [MEDIA] MSFT · demandas: CPI | Slack Challenges Microsoft’s Defense in UK Antitrust Lawsuit - PYMNTS.com
- [MEDIA] WMT · demandas: Escorted Out of Walmart Over One Missing $15 Item, She Claims Loss Prevention Got It Wrong — Could This End in a Lawsuit? - www.mcgoo.com.au
- [MEDIA] BABA · demandas: Alibaba (BABA) Faces Four State Lawsuit Over Advanced AI Models - Yahoo Finance
- [MEDIA] BABA · demandas: Alibaba Group Holding Limited Notice of January 19, 2027 Application Deadline for Class Action Lawsuit - Contact Lewis Kahn, Esq. at Kahn Swick & Foti, LLC, Before Application Deadline - PR Newswire
- [MEDIA] KO · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +20% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: WMT, KO.
- **sector en crecimiento** · Sector tecnología: +10% en 3 meses (mediana), 6/8 papeles en tendencia alcista. Mejores: TSLA, AMZN.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+20%) frente a -7% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector bancos: acelera en el último mes (+7%) frente a -11% en 3 meses. Puede ser el comienzo de una tendencia.
- **mercado en crecimiento** · EE.UU. (S&P 500): +7% en 3 meses y en tendencia alcista (medido en pesos, vía SPY).
- **mercado en crecimiento** · EE.UU. tecnología (Nasdaq 100): +6% en 3 meses y en tendencia alcista (medido en pesos, vía QQQ).
- **corrección en tendencia** · XLF corrige (RSI 39) pero sigue sobre su media de 200 ruedas y sube +19% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · MSFT corrige (RSI 40) pero sigue sobre su media de 200 ruedas y sube +11% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · KO corrige (RSI 33) pero sigue sobre su media de 200 ruedas y sube +54% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 33) pero sigue sobre su media de 200 ruedas y sube +47% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JPM corrige (RSI 34) pero sigue sobre su media de 200 ruedas y sube +13% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · WMT corrige (RSI 35) pero sigue sobre su media de 200 ruedas y sube +23% en 12 meses: posible punto de entrada.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | -2.1% | +19.9% | 2/2 | WMT, KO |
| tecnología | +1.3% | +9.9% | 6/8 | TSLA, AMZN, META |
| petróleo | +1.3% | +4.1% | 3/5 | CVX, XOM, XLE |
| energía argentina | +19.8% | -7.0% | 1/7 | TRAN, CEPU, PAMP |
| minería | +3.6% | -10.7% | 2/4 | BHP, NEM, FCX |
| bancos | +7.2% | -11.5% | 2/7 | XLF, VALO, JPM |
| materiales | +2.6% | -17.7% | 1/3 | BHP, FCX, VALE |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | +2.6% | +6.8% | +23.8% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | +5.3% | +5.9% | +26.2% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | +1.2% | +3.7% | +24.0% | alcista |
| Emergentes (EEM) | +1.4% | -4.0% | +22.0% | alcista |
| Argentina (acciones, en pesos) (Merval*) | +17.4% | -8.2% | -18.8% | bajista |
| Brasil (EWZ) | +2.9% | -11.2% | +7.1% | bajista |

### Papeles a revisar (semáforo rojo)

- BABA: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (noticia): rebaja de analistas: Alibaba's Moat Rating Downgrade Reflects Market Share Erosion - Morningstar
- BBAR: está -46% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BMA: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BYMA: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CRES: está -27% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EDN: está -37% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EWZ: está -25% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- FCX: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- GGAL: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- GOOGL: alerta alta (noticia): investigación oficial: Weekly Recap: Alphabet launched Gemini Titanium and Google's AI content use faces EU probe - TradingView; debajo de su media de 200 ruedas (tendencia bajista); está -14% debajo de su máximo de 6 meses
- META: alerta alta (noticia): investigación oficial: How UK WhatsApp AI Probe Will Impact Meta (META) Investors - Simply Wall St; alerta alta (noticia): investigación oficial: What Does Meta (META) Face From A New UK WhatsApp AI Probe? - Yahoo Finance; alerta media (contable): Piotroski F 3/7: fundamentos en deterioro
- NVDA: está -35% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: House passes bill to curb AI chip smuggling amid Nvidia probe - NBC News; alerta alta (noticia): investigación oficial: Singapore Expands Megaspeed Probe in Nvidia Chip Smuggling Case - Law Commentary
- PBR: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -41% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -27% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- VALE: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- YPFD: está -28% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Robo a la YPF de Tres Puentes: declararon los imputados y negaron su participación - La Unión Digital; debajo de su media de 200 ruedas (tendencia bajista)

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 21.8 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
| TRAN () | –  | – | – | – | – |
| WMT (Walmart Inc.) | 2026-10-31 10-Q | 2.8% | 21% | 46.4 | – |
- AMZN: Amazon's nuclear deal lights up Vistra and X-Energy stocks (Yahoo Finance, 2026-12-21)
- AMZN: Could Archer Aviation Near $3 Turn $1,000 Into $100,000 by 2036? (Yahoo Finance, 2026-12-22)
- AMZN: S&P 500 Jumps For Fourth Session Amid A Resurgence In AI Rally — NVDA, ANT, DKNG, AMZN, UBER In Focus (Yahoo Finance, 2026-12-22)
- PAMP: La apuesta de Mindlin por Pampa Energía: más acciones y un nuevo negocio que podría representar un tercio del EBIDTA - Bloomberg Línea (Bloomberg Línea, 2026-12-18)
- PAMP: Pampa Energía sube un 49% tras señal de infravaloración de InvestingPro Por Investing.com - Investing.com España (Investing.com España, 2026-12-18)
- TRAN: Presidente del Parlamento insta a Lam Dong a alcanzar un crecimiento económico del 11% en 2027 - Vietnam+ (VietnamPlus) (Vietnam+ (VietnamPlus), 2026-12-20)
- TRAN: Tran Yen: Casi el 98% de las cuentas de verificación de identidad electrónica de nivel 2 han sido activadas. - Vietnam.vn (Vietnam.vn, 2026-12-19)
- TRAN: Mensaje del Presidente de la Asamblea Nacional, Tran Thanh Man: Orientando la acción decisiva para 2027. - Vietnam.vn (Vietnam.vn, 2026-12-18)
- WMT: Top Stock Reports for NVIDIA, Walmart & Merck (Yahoo Finance, 2026-12-21)
- WMT: Sam’s Club rolls out new ad options as e-commerce surges (Yahoo Finance, 2026-12-21)
- WMT: Walmart Expands 'Connect,' Adds International, Sam's Club (Yahoo Finance, 2026-12-21)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +49.5% | +47.5% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +85.5% | +73.1% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +44.8% | +86.9% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +49.5% | 22.8% | -14.5% | 2.17 | +47.5% | 1.65 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +42.0% | 21.7% | -19.6% | 1.93 | +47.5% | 1.65 |
| moderado_cedears_etf | 6m+12m / vol | +47.4% | 21.9% | -15.9% | 2.16 | +47.5% | 1.65 |
| moderado_cedears_etf | actual, top 5 | +62.5% | 20.0% | -12.3% | 3.12 | +73.1% | 2.2 |
| moderado_cedears_etf | actual, sin filtros | +46.5% | 24.4% | -14.4% | 1.91 | +47.5% | 1.65 |
| riesgoso_cedears | actual (12m) | +85.5% | 45.3% | -16.9% | 1.89 | +73.1% | 2.2 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.2% | 39.2% | -20.4% | 1.31 | +73.1% | 2.2 |
| riesgoso_cedears | 6m+12m / vol | +70.4% | 34.1% | -14.5% | 2.06 | +73.1% | 2.2 |
| riesgoso_cedears | actual, top 5 | +80.7% | 44.4% | -14.4% | 1.82 | +73.1% | 2.2 |
| riesgoso_cedears | actual, sin filtros | +88.8% | 45.5% | -16.9% | 1.95 | +73.1% | 2.2 |
| riesgoso_acciones_arg | actual (12m) | +44.8% | 63.1% | -50.7% | 0.71 | +86.9% | 1.4 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.7% | 51.6% | -58.2% | 0.52 | +86.9% | 1.4 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +86.9% | 1.4 |
| riesgoso_acciones_arg | actual, top 5 | +53.1% | 56.0% | -52.9% | 0.95 | +86.9% | 1.4 |
| riesgoso_acciones_arg | actual, sin filtros | +46.2% | 57.6% | -51.6% | 0.8 | +86.9% | 1.4 |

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
- alertas: ok (9 altas, 28 medias, 10 bajas)
- bcra_badlar_serie: ok
