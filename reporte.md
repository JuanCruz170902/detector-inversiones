# Detector de oportunidades — 2027-01-02

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 1.5
- TNA plazo fijo prom. (%): 21.04
- Dólar oficial: 1655.0
- Dólar MEP: 1667.5
- Dólar CCL: 1750.6
- Riesgo país (pb): 801.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 0.74

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| S16F7 | 29.48% | TZXM7 | 5.95% | 1.69% |
| S26F7 | 32.31% | TZXM7 | 5.95% | 1.87% |
| S16A7 | 30.91% | TZXA7 | 5.99% | 1.78% |
| T30A7 | 29.59% | TZXA7 | 5.99% | 1.69% |
| T31Y7 | 28.0% | TZXY7 | 6.93% | 1.51% |
| T30J7 | 30.78% | TZXY7 | 6.93% | 1.69% |

## Soberanos en dólares

- AE38: TIR 13.44% · duration 4.06 · paridad 73.0% · precio USD 73.0
- AL35: TIR 13.03% · duration 5.0 · paridad 69.4% · precio USD 69.39
- AL30: TIR 13.02% · duration 1.6 · paridad 83.8% · precio USD 53.66
- AL41: TIR 12.81% · duration 5.26 · paridad 64.8% · precio USD 64.85
- GD35: TIR 12.2% · duration 5.04 · paridad 72.0% · precio USD 72.0
- GD38: TIR 12.19% · duration 4.16 · paridad 76.4% · precio USD 76.4
- GD41: TIR 11.83% · duration 5.38 · paridad 67.9% · precio USD 67.93
- GD30: TIR 11.43% · duration 1.62 · paridad 85.8% · precio USD 54.9
- GD46: TIR 11.18% · duration 5.77 · paridad 70.0% · precio USD 63.62
- AL29: TIR 9.02% · duration 1.2 · paridad 91.5% · precio USD 54.9
- GD29: TIR 8.85% · duration 1.2 · paridad 91.7% · precio USD 55.0

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.70% mensual vs esperada 1.77%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 1.96% mensual vs 0.74% del último mes → cobertura cara.
- Brecha MEP/oficial 0.8%.
- Riesgo país 801 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | TZXM7 | 21592 VN | $ 52.458 | $ 42 |
| liquidez | CAUCION/FCI MM |  | $ 97.500 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 558.930 sobre $ 550.000 aportados (+1.62%); mismos aportes en MEP: $ 542.000.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.70% mensual vs esperada 1.77%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 1.96% mensual vs 0.74% del último mes → cobertura cara.
- Brecha MEP/oficial 0.8%.
- Riesgo país 801 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | TZXM7 | 12338 VN | $ 29.975 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 120.001 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 559.072 sobre $ 550.000 aportados (+1.65%); mismos aportes en MEP: $ 542.000.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.70% mensual vs esperada 1.77%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 1.96% mensual vs 0.74% del último mes → cobertura cara.
- Brecha MEP/oficial 0.8%.
- Riesgo país 801 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| liquidez | CAUCION/FCI MM |  | $ 150.000 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 549.534 sobre $ 550.000 aportados (-0.08%); mismos aportes en MEP: $ 542.000.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| S&P 500 | cautela: Fuerte suba semanal, pero queda frente a resistencia importante en 7.470-7.630 (2026-12-28) | descartado (poca liquidez); momentum 12m +21% | sí |
| Nasdaq 100 | cautela: Fuerte avance que lo deja ante resistencia importante en 28.000-29.000 (2026-12-28) | descartado (poca liquidez); momentum 12m +24% | sí |
| Dólar (tipo de cambio) | neutral: Tipo de cambio oficial estable en torno a ARS 1.630 mientras el BCRA compra divisas (2026-12-24) | cobertura cara: el detector la reduce | parcial |
| Bonos soberanos | alcista: Compras del BCRA y reservas brutas por encima de USD 52.000 MM sostienen el momentum (2026-12-24) | sin posición | parcial |
| Tasa fija | alcista: Las tasas cortas se calmaron con la inyección de pesos por compras de dólares (2026-12-24) | breakeven neutral | parcial |
| Merval USD (CCL) | rebote: Recuperación desde 1.232 extendida a máximos de 1.580 USD (2026-12-28) | no está en las propuestas | parcial |
| Merval pesos | rebote: Se extiende la recuperación desde el mínimo de 77.027 (2026-12-28) | no está en las propuestas | parcial |

## Alertas

- [ALTA] NVDA · investigación oficial: Thursday, December 31, 2026: Nvidia Stock Falls 27% in 2026 as Megaspeed Probe Lingers - Buttondown
- [ALTA] AAPL · investigación oficial: Apple may cover iPhone screen repairs linked to iOS 18 glitches under warranty amid CCPA probe - Storyboard18
- [ALTA] NVDA · investigación oficial: Foxconn cooperating with probe after report of Nvidia chip theft - AFP.com
- [ALTA] BABA · fraude / irregularidades contables: BABA Investors Have Opportunity to Lead Alibaba Group Holding Limited Securities Fraud Lawsuit with SBS Law - GlobeNewswire
- [ALTA] TSLA · investigación oficial: Federal regulator expands Tesla door handle probe to nearly 3.7 million vehicles - 9News
- [ALTA] TSLA · investigación oficial: Tesla Faces Major Door Handle Probe As NHTSA Targets Nearly Every Model - Motor1.com
- [ALTA] TSLA · investigación oficial: Tesla door handle probe expands to 3.7M vehicles after 15 months of review - The Rundown AI
- [ALTA] TSLA · investigación oficial: Tesla Door Probe Hits 3.7 Million EVs, 33 of 34 Complaints on Model Y - eletric-vehicles.com
- [MEDIA] AAPL · demandas: Amazon class action lawsuit claims Apple deal inflated iPad buy box prices - Top Class Actions
- [MEDIA] AMZN · demandas: Amazon class action lawsuit claims Apple deal inflated iPad buy box prices - Top Class Actions
- [MEDIA] META · demandas: What Could Meta Platforms (META) Discovery In California Scam Ad Lawsuit Reveal?
- [MEDIA] WMT · demandas: Lawsuit claim: Carthage Walmart employee ran over Webb City woman twice with motorized cart pusher - The Turner Report
- [MEDIA] NVDA · demandas: Groq seeks to dismiss employee lawsuit over $20bn Nvidia licensing deal - Financial Times
- [MEDIA] NVDA · demandas: Super Micro Lawsuit Claims an Nvidia Inspector Was Paid Off to Pass Data Centers - 24/7 Wall St.
- [MEDIA] WMT · demandas: Wife of man shot, killed outside Staunton Walmart files $30M lawsuit against city, officer - WHSV
- [MEDIA] AAPL · demandas: Judge Orders OpenAI to Hand Over Documents in Apple Trade Secret Lawsuit - The Mac Observer
- [MEDIA] GOOGL · rebaja de analistas: Alphabet: The December Rally Does Not Fix The Per-Share Math (Downgrade To Hold) - Seeking Alpha
- [MEDIA] AMZN · demandas: Amazon iHeat Heated Insole Lawsuit Claims Battery Fire Caused Third-Degree Burns and Permanent Injuries - AboutLawsuits.com
- [MEDIA] NVDA · demandas: Smugglers "paid off" Nvidia inspector in scheme to allow $2.5 billion worth of chips to reach China, lawsuit claims - CBS News
- [MEDIA] META · demandas: Facebook Owner Meta Hit With Trademark Lawsuit By MetaX - NDTV Profit
- [MEDIA] AMD · demandas: Advanced Micro Devices (AMD) Draws Class Action Scrutiny After China Disclosure Claims - Webull
- [MEDIA] JNJ · demandas: Johnson & Johnson agrees to $5.5 billion talc lawsuit settlement - cbs19.tv
- [MEDIA] GOOGL · Incidente de ciberseguridad relevante (8-K ítem 1.05)
- [MEDIA] NVDA · Piotroski F 3/8: fundamentos en deterioro
- [MEDIA] NVDA · ganancias con poca caja (accruals 18% del activo)

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +19% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: WMT, KO.
- **sector en crecimiento** · Sector petróleo: +7% en 3 meses (mediana), 3/5 papeles en tendencia alcista. Mejores: CVX, XLE, XOM.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+12%) frente a -6% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector bancos: acelera en el último mes (+7%) frente a -11% en 3 meses. Puede ser el comienzo de una tendencia.
- **corrección en tendencia** · XLF corrige (RSI 39) pero sigue sobre su media de 200 ruedas y sube +12% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · KO corrige (RSI 38) pero sigue sobre su media de 200 ruedas y sube +50% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 39) pero sigue sobre su media de 200 ruedas y sube +39% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · NEM corrige (RSI 29) pero sigue sobre su media de 200 ruedas y sube +21% en 12 meses: posible punto de entrada.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | -6.0% | +19.3% | 2/2 | WMT, KO |
| petróleo | -0.6% | +7.1% | 3/5 | CVX, XLE, XOM |
| tecnología | -1.0% | -1.3% | 6/8 | AMZN, TSLA, AAPL |
| energía argentina | +11.9% | -5.6% | 0/7 | TRAN, PAMP, CEPU |
| bancos | +7.1% | -10.9% | 2/7 | XLF, VALO, JPM |
| minería | -2.2% | -15.7% | 2/4 | BHP, NEM, VALE |
| materiales | -2.1% | -24.5% | 1/3 | BHP, VALE, FCX |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | -0.8% | +2.7% | +20.8% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | -5.0% | +0.6% | +18.8% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | +2.3% | -2.3% | +23.6% | alcista |
| Argentina (acciones, en pesos) (Merval*) | +10.3% | -5.6% | -22.8% | bajista |
| Emergentes (EEM) | -4.1% | -9.3% | +20.1% | bajista |
| Brasil (EWZ) | -10.3% | -12.4% | +6.3% | bajista |

### Papeles a revisar (semáforo rojo)

- AAPL: alerta alta (noticia): investigación oficial: Apple may cover iPhone screen repairs linked to iOS 18 glitches under warranty amid CCPA probe - Storyboard18; alerta media (noticia): demandas: Amazon class action lawsuit claims Apple deal inflated iPad buy box prices - Top Class Actions; alerta media (noticia): demandas: Judge Orders OpenAI to Hand Over Documents in Apple Trade Secret Lawsuit - The Mac Observer
- BABA: está -32% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): fraude / irregularidades contables: BABA Investors Have Opportunity to Lead Alibaba Group Holding Limited Securities Fraud Lawsuit with SBS Law - GlobeNewswire; debajo de su media de 200 ruedas (tendencia bajista)
- BBAR: está -47% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BMA: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BYMA: está -22% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CEPU: está -20% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- COME: está -21% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CRES: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EDN: está -42% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EWZ: está -26% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -10% en el último mes
- FCX: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- GGAL: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- MELI: está -20% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- NVDA: está -38% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Thursday, December 31, 2026: Nvidia Stock Falls 27% in 2026 as Megaspeed Probe Lingers - Buttondown; alerta alta (noticia): investigación oficial: Foxconn cooperating with probe after report of Nvidia chip theft - AFP.com
- PBR: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -41% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TSLA: alerta alta (noticia): investigación oficial: Federal regulator expands Tesla door handle probe to nearly 3.7 million vehicles - 9News; alerta alta (noticia): investigación oficial: Tesla Faces Major Door Handle Probe As NHTSA Targets Nearly Every Model - Motor1.com; alerta alta (noticia): investigación oficial: Tesla door handle probe expands to 3.7M vehicles after 15 months of review - The Rundown AI
- VALE: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -8% en el último mes
- YPFD: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +48.3% | +47.0% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +86.6% | +72.7% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +44.7% | +85.2% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +48.3% | 23.1% | -14.5% | 2.09 | +47.0% | 1.63 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +41.4% | 21.8% | -19.6% | 1.9 | +47.0% | 1.63 |
| moderado_cedears_etf | 6m+12m / vol | +46.8% | 22.0% | -15.9% | 2.12 | +47.0% | 1.63 |
| moderado_cedears_etf | actual, top 5 | +61.6% | 20.2% | -12.3% | 3.06 | +72.7% | 2.18 |
| moderado_cedears_etf | actual, sin filtros | +45.4% | 24.6% | -14.4% | 1.84 | +47.0% | 1.63 |
| riesgoso_cedears | actual (12m) | +86.6% | 45.1% | -16.9% | 1.92 | +72.7% | 2.18 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.7% | 39.1% | -20.4% | 1.32 | +72.7% | 2.18 |
| riesgoso_cedears | 6m+12m / vol | +70.9% | 34.1% | -14.5% | 2.08 | +72.7% | 2.18 |
| riesgoso_cedears | actual, top 5 | +81.7% | 44.3% | -14.4% | 1.84 | +72.7% | 2.18 |
| riesgoso_cedears | actual, sin filtros | +88.5% | 45.5% | -16.9% | 1.95 | +72.7% | 2.18 |
| riesgoso_acciones_arg | actual (12m) | +44.7% | 63.1% | -50.7% | 0.71 | +85.2% | 1.37 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.7% | 51.6% | -58.2% | 0.52 | +85.2% | 1.37 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +85.2% | 1.37 |
| riesgoso_acciones_arg | actual, top 5 | +53.1% | 55.9% | -52.9% | 0.95 | +85.2% | 1.37 |
| riesgoso_acciones_arg | actual, sin filtros | +46.2% | 57.6% | -51.6% | 0.8 | +85.2% | 1.37 |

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
- sec_y_noticias: ok (30 balances, 28 con noticias); 1 errores
- alertas: ok (8 altas, 26 medias, 14 bajas)
- bcra_badlar_serie: ok
