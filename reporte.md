# Detector de oportunidades — 2026-12-30

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 1.5
- TNA plazo fijo prom. (%): 21.03
- Dólar oficial: 1655.0
- Dólar MEP: 1652.7
- Dólar CCL: 1741.1
- Riesgo país (pb): 803.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 1.38

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| S29E7 | 28.87% | X29E7 | 28.88% | 0.0% |
| S16F7 | 29.12% | X29E7 | 28.88% | 0.02% |
| S26F7 | 29.31% | X29E7 | 28.88% | 0.03% |

## Soberanos en dólares

- AL30: TIR 13.1% · duration 1.61 · paridad 83.7% · precio USD 53.55
- GD30: TIR 11.31% · duration 1.63 · paridad 85.9% · precio USD 54.95
- AL29: TIR 10.12% · duration 1.2 · paridad 90.3% · precio USD 54.2
- AE38: TIR 13.92% · duration 4.03 · paridad 71.7% · precio USD 71.69
- AL35: TIR 13.23% · duration 5.0 · paridad 68.7% · precio USD 68.7
- AL41: TIR 12.89% · duration 5.26 · paridad 64.6% · precio USD 64.57
- GD35: TIR 12.16% · duration 5.05 · paridad 72.0% · precio USD 72.04
- GD38: TIR 11.86% · duration 4.19 · paridad 77.3% · precio USD 77.28
- GD41: TIR 11.82% · duration 5.39 · paridad 67.9% · precio USD 67.91
- GD46: TIR 11.19% · duration 5.78 · paridad 69.9% · precio USD 63.53
- GD29: TIR 9.7% · duration 1.2 · paridad 90.8% · precio USD 54.45

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 0.02% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.96% mensual vs 1.38% del último mes → cobertura cara.
- Brecha MEP/oficial -0.1%.
- Riesgo país 803 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 55265 VN | $ 59.951 | $ 48 |
| liquidez | CAUCION/FCI MM |  | $ 90.001 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 408.721 sobre $ 400.000 aportados (+2.18%); mismos aportes en MEP: $ 388.521.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 0.02% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.96% mensual vs 1.38% del último mes → cobertura cara.
- Brecha MEP/oficial -0.1%.
- Riesgo país 803 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 41449 VN | $ 44.964 | $ 36 |
| cedears_etf | SPY | 2 acciones | $ 42.900 | $ 34 |
| hard_dollar | AL30 | 33 VN | $ 29.156 | $ 23 |
| liquidez | CAUCION/FCI MM |  | $ 32.887 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 408.924 sobre $ 400.000 aportados (+2.23%); mismos aportes en MEP: $ 388.521.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 0.02% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.96% mensual vs 1.38% del último mes → cobertura cara.
- Brecha MEP/oficial -0.1%.
- Riesgo país 803 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | AMZN | 6 acciones | $ 19.920 | $ 16 |
| cedears | SPY | 1 acciones | $ 21.450 | $ 17 |
| cedears | EEM | 1 acciones | $ 19.930 | $ 16 |
| acciones_arg | GGAL | 3 acciones | $ 16.620 | $ 13 |
| acciones_arg | PAMP | 3 acciones | $ 15.045 | $ 12 |
| acciones_arg | TXAR | 28 acciones | $ 19.572 | $ 16 |
| liquidez | CAUCION/FCI MM |  | $ 37.373 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 399.916 sobre $ 400.000 aportados (-0.02%); mismos aportes en MEP: $ 388.521.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | rebote: Recuperación desde 1.232 extendida a máximos de 1.580 USD (2026-12-28) | en la propuesta del perfil riesgoso (GGAL, PAMP, TXAR) | sí |
| Merval pesos | rebote: Se extiende la recuperación desde el mínimo de 77.027 (2026-12-28) | en la propuesta del perfil riesgoso (GGAL, PAMP, TXAR) | sí |
| S&P 500 | cautela: Fuerte suba semanal, pero queda frente a resistencia importante en 7.470-7.630 (2026-12-28) | en la propuesta (SPY); momentum 12m +22% | **no** |
| Nasdaq 100 | cautela: Fuerte avance que lo deja ante resistencia importante en 28.000-29.000 (2026-12-28) | apto pero no propuesto; momentum 12m +25% | **no** |
| Dólar (tipo de cambio) | neutral: Tipo de cambio oficial estable en torno a ARS 1.630 mientras el BCRA compra divisas (2026-12-24) | cobertura cara: el detector la reduce | parcial |
| Bonos soberanos | alcista: Compras del BCRA y reservas brutas por encima de USD 52.000 MM sostienen el momentum (2026-12-24) | en la propuesta moderada (AL30, TIR 13.1%) | sí |
| Tasa fija | alcista: Las tasas cortas se calmaron con la inyección de pesos por compras de dólares (2026-12-24) | el detector prefiere cer | **no** |

## Alertas

- [ALTA] NVDA · investigación oficial: Is The Megaspeed Probe Nvidia’s Biggest Risk Heading Into 2027? - Coinpedia
- [ALTA] TSLA · investigación oficial: Tesla Faces Major Door Handle Probe As NHTSA Targets Nearly Every Model - Motor1.com
- [ALTA] TSLA · investigación oficial: US regulator expands Tesla door handle probe to 3.7 million vehicles - Reuters
- [ALTA] TSLA · investigación oficial: US expands Tesla door handle probe to almost all vehicles in the country - Al Jazeera
- [ALTA] TSLA · investigación oficial: NHTSA expands probe of Tesla door handles to 3.7M vehicles - Transport Topics
- [ALTA] TSLA · investigación oficial: NHTSA Expands Tesla Door-Handle Probe - WSJ
- [ALTA] NVDA · investigación oficial: Watch Megaspeed Charged in Singapore Probe of Nvidia Diversion - Bloomberg.com
- [ALTA] NVDA · investigación oficial: Singapore charges Megaspeed in Nvidia chip smuggling probe (NVDA) - Seeking Alpha
- [ALTA] NVDA · investigación oficial: Nvidia Chip Probe Widens Over $162 Million Server Transfers - Yahoo Finance
- [ALTA] WMT · investigación oficial: Police continue probe after Greensboro Walmart evacuation; threat deemed not credible - WXLV
- [ALTA] WMT · investigación oficial: Walmart (WMT) Is Under FTC Investigation Over Personalized Pricing - Simply Wall St
- [ALTA] BABA · fraude / irregularidades contables: BABA Investors Have Opportunity to Lead Alibaba Group Holding Limited Securities Fraud Lawsuit with SBS Law - GlobeNewswire
- [MEDIA] AAPL · demandas: DB HiTek Image Sensor Patent Targets Apple in U.S. Lawsuit - Businesskorea
- [MEDIA] AAPL · demandas: Judge Orders OpenAI to Hand Over Documents in Apple Trade Secret Lawsuit - The Mac Observer
- [MEDIA] GOOGL · rebaja de analistas: Alphabet: The December Rally Does Not Fix The Per-Share Math (Downgrade To Hold) - Seeking Alpha
- [MEDIA] AMZN · demandas: Amazon iHeat Heated Insole Lawsuit Claims Battery Fire Caused Third-Degree Burns and Permanent Injuries - AboutLawsuits.com
- [MEDIA] TSLA · retiro de productos: Tesla Faces Potential Recall of 3.7 Million Vehicles
- [MEDIA] GOOGL · Incidente de ciberseguridad relevante (8-K ítem 1.05)
- [MEDIA] AMZN · demandas: Amazon Sued Over Disability Discrimination as Complaint Alleges Nationwide Workplace Violations - USA Herald
- [MEDIA] AMZN · demandas: Amazon Walking Pad Lawsuit Claims Defective Safety Features Caused Neck and Back Injuries - AboutLawsuits.com
- [MEDIA] AMD · demandas: Advanced Micro Devices (AMD) Draws Class Action Scrutiny After China Disclosure Claims - Simply Wall St
- [MEDIA] WMT · demandas: Garfield v. Wang: Delaware Court Dismisses VIZIO and Walmart Merger Lawsuit - Legal Desire
- [MEDIA] BABA · demandas: Robbins LLP Urges BABA Stockholders to Contact the Firm for Information About the Alibaba Group Holdings Class Action Lawsuit - PR Newswire
- [MEDIA] BABA · demandas: Alibaba securities lawsuit expands its class pe... - Pluang
- [MEDIA] AAPL · demandas: Amazon class action lawsuit claims Apple deal inflated iPad buy box prices - Top Class Actions

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +19% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: KO.
- **sector en crecimiento** · Sector petróleo: +9% en 3 meses (mediana), 3/5 papeles en tendencia alcista. Mejores: CVX, XLE, XOM.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+11%) frente a -6% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector bancos: acelera en el último mes (+6%) frente a -12% en 3 meses. Puede ser el comienzo de una tendencia.
- **corrección en tendencia** · KO corrige (RSI 37) pero sigue sobre su media de 200 ruedas y sube +52% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 37) pero sigue sobre su media de 200 ruedas y sube +38% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · NEM corrige (RSI 37) pero sigue sobre su media de 200 ruedas y sube +21% en 12 meses: posible punto de entrada.
- **nuevo en el top** · KO entró hoy entre los mejores del ranking de momentum del detector.
- **nuevo en el top** · TXAR entró hoy entre los mejores del ranking de momentum del detector.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | -6.0% | +18.9% | 2/2 | WMT, KO |
| petróleo | -0.5% | +9.0% | 3/5 | CVX, XLE, XOM |
| tecnología | -0.5% | +2.2% | 6/8 | AMZN, AAPL, TSLA |
| energía argentina | +10.9% | -5.9% | 0/7 | TRAN, PAMP, CEPU |
| bancos | +5.9% | -11.9% | 2/7 | XLF, JPM, VALO |
| minería | -0.8% | -15.5% | 2/4 | BHP, NEM, FCX |
| materiales | -0.3% | -24.2% | 1/3 | BHP, FCX, VALE |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | -1.3% | +3.6% | +21.9% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | -2.5% | +2.5% | +20.2% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | +2.1% | -1.7% | +24.8% | alcista |
| Argentina (acciones, en pesos) (Merval*) | +8.9% | -6.3% | -23.2% | bajista |
| Emergentes (EEM) | -3.0% | -9.7% | +18.9% | bajista |
| Brasil (EWZ) | -5.8% | -12.6% | +2.1% | bajista |

### Papeles a revisar (semáforo rojo)

- BABA: está -32% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): fraude / irregularidades contables: BABA Investors Have Opportunity to Lead Alibaba Group Holding Limited Securities Fraud Lawsuit with SBS Law - GlobeNewswire; debajo de su media de 200 ruedas (tendencia bajista)
- BBAR: está -48% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BMA: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BYMA: está -23% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CEPU: está -21% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- COME: está -22% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CRES: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EDN: está -42% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EWZ: está -25% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- FCX: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- GGAL: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- NVDA: está -37% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Is The Megaspeed Probe Nvidia’s Biggest Risk Heading Into 2027? - Coinpedia; alerta alta (noticia): investigación oficial: Watch Megaspeed Charged in Singapore Probe of Nvidia Diversion - Bloomberg.com
- PBR: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -41% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -32% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TSLA: alerta alta (noticia): investigación oficial: Tesla Faces Major Door Handle Probe As NHTSA Targets Nearly Every Model - Motor1.com; alerta alta (noticia): investigación oficial: US regulator expands Tesla door handle probe to 3.7 million vehicles - Reuters; alerta alta (noticia): investigación oficial: US expands Tesla door handle probe to almost all vehicles in the country - Al Jazeera
- VALE: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- VALO: está -21% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- WMT: alerta alta (noticia): investigación oficial: Police continue probe after Greensboro Walmart evacuation; threat deemed not credible - WXLV; alerta alta (noticia): investigación oficial: Walmart (WMT) Is Under FTC Investigation Over Personalized Pricing - Simply Wall St; alerta media (noticia): demandas: Garfield v. Wang: Delaware Court Dismisses VIZIO and Walmart Merger Lawsuit - Legal Desire
- YPFD: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 22.2 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
| TXAR () | –  | – | – | – | – |
- AMZN: Ackman’s 16-Stock Fortress vs. ARK’s SpaceX Pivot: One Portfolio Is Built to Compound, the Other to Detonate (Yahoo Finance, 2026-12-30)
- AMZN: Can AWS Growth Keep Driving Amazon Stock as AI Demand Climbs? (Yahoo Finance, 2026-12-30)
- AMZN: Think Amazon Is an AI Company? Not So Fast. (Yahoo Finance, 2026-12-30)
- PAMP: Pampa Energía cerró la compra de las acciones de AES en tres centrales termoeléctricas - eolomedia (eolomedia, 2026-12-30)
- PAMP: Pampa Energía cerró la compra a AES y se queda con el 30% de la central Guillermo Brown - Shale24 (Shale24, 2026-12-29)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +48.6% | +47.1% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +86.7% | +72.8% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +44.5% | +85.2% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +48.6% | 23.0% | -14.5% | 2.11 | +47.1% | 1.63 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +40.6% | 22.0% | -19.6% | 1.85 | +47.1% | 1.63 |
| moderado_cedears_etf | 6m+12m / vol | +46.0% | 22.2% | -15.9% | 2.07 | +47.1% | 1.63 |
| moderado_cedears_etf | actual, top 5 | +61.4% | 20.2% | -12.3% | 3.04 | +72.8% | 2.19 |
| moderado_cedears_etf | actual, sin filtros | +45.6% | 24.6% | -14.4% | 1.86 | +47.1% | 1.63 |
| riesgoso_cedears | actual (12m) | +86.7% | 45.1% | -16.9% | 1.92 | +72.8% | 2.19 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.6% | 39.2% | -20.4% | 1.32 | +72.8% | 2.19 |
| riesgoso_cedears | 6m+12m / vol | +70.8% | 34.1% | -14.5% | 2.08 | +72.8% | 2.19 |
| riesgoso_cedears | actual, top 5 | +81.8% | 44.3% | -14.4% | 1.85 | +72.8% | 2.19 |
| riesgoso_cedears | actual, sin filtros | +88.6% | 45.5% | -16.9% | 1.95 | +72.8% | 2.19 |
| riesgoso_acciones_arg | actual (12m) | +44.5% | 63.1% | -50.7% | 0.71 | +85.2% | 1.37 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.7% | 51.6% | -58.2% | 0.52 | +85.2% | 1.37 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +85.2% | 1.37 |
| riesgoso_acciones_arg | actual, top 5 | +52.9% | 55.9% | -52.9% | 0.95 | +85.2% | 1.37 |
| riesgoso_acciones_arg | actual, sin filtros | +46.0% | 57.6% | -51.6% | 0.8 | +85.2% | 1.37 |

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
- sec_y_noticias: ok (30 balances, 25 con noticias)
- alertas: ok (12 altas, 28 medias, 11 bajas)
- bcra_badlar_serie: ok
