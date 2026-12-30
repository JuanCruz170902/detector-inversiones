# Detector de oportunidades — 2026-12-30

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 1.5
- TNA plazo fijo prom. (%): 21.01
- Dólar oficial: 1655.0
- Dólar MEP: 1652.0
- Dólar CCL: 1743.5
- Riesgo país (pb): 791.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 1.38

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| S16F7 | 28.87% | TZXM7 | 6.76% | 1.58% |
| S26F7 | 28.56% | TZXM7 | 6.76% | 1.56% |
| S16A7 | 29.56% | TZXA7 | 6.19% | 1.67% |
| T30A7 | 29.76% | TZXA7 | 6.19% | 1.68% |
| T31Y7 | 29.27% | TZXA7 | 6.19% | 1.65% |
| S31G7 | 32.61% | TZXS7 | 7.75% | 1.75% |

## Soberanos en dólares

- AL30: TIR 13.08% · duration 1.61 · paridad 83.7% · precio USD 53.56
- GD30: TIR 11.06% · duration 1.63 · paridad 86.2% · precio USD 55.15
- AL29: TIR 8.84% · duration 1.21 · paridad 91.6% · precio USD 54.97
- GD29: TIR 8.64% · duration 1.21 · paridad 91.8% · precio USD 55.09
- AE38: TIR 13.98% · duration 4.02 · paridad 71.5% · precio USD 71.52
- AL35: TIR 13.21% · duration 5.0 · paridad 68.8% · precio USD 68.75
- AL41: TIR 12.83% · duration 5.27 · paridad 64.8% · precio USD 64.75
- GD35: TIR 12.2% · duration 5.05 · paridad 71.9% · precio USD 71.93
- GD41: TIR 11.81% · duration 5.39 · paridad 68.0% · precio USD 67.96
- GD38: TIR 11.69% · duration 4.21 · paridad 77.8% · precio USD 77.77
- GD46: TIR 11.23% · duration 5.77 · paridad 69.7% · precio USD 63.37

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.63% mensual vs esperada 1.77%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 1.69% mensual vs 1.38% del último mes → cobertura neutral.
- Brecha MEP/oficial -0.2%.
- Riesgo país 791 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | TZXM7 | 21717 VN | $ 52.457 | $ 42 |
| dollar_linked | D12M7 | 18 VN | $ 28.998 | $ 23 |
| liquidez | CAUCION/FCI MM |  | $ 68.479 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 407.396 sobre $ 400.000 aportados (+1.85%); mismos aportes en MEP: $ 388.356.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.63% mensual vs esperada 1.77%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 1.69% mensual vs 1.38% del último mes → cobertura neutral.
- Brecha MEP/oficial -0.2%.
- Riesgo país 791 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears_etf | SPY | 2 acciones | $ 42.620 | $ 34 |
| cer | TZXM7 | 12409 VN | $ 29.974 | $ 24 |
| hard_dollar | AL30 | 34 VN | $ 29.937 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 47.387 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 407.132 sobre $ 400.000 aportados (+1.78%); mismos aportes en MEP: $ 388.356.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.63% mensual vs esperada 1.77%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 1.69% mensual vs 1.38% del último mes → cobertura neutral.
- Brecha MEP/oficial -0.2%.
- Riesgo país 791 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | AMZN | 6 acciones | $ 19.725 | $ 16 |
| cedears | SPY | 1 acciones | $ 21.310 | $ 17 |
| cedears | EEM | 1 acciones | $ 19.660 | $ 16 |
| acciones_arg | GGAL | 3 acciones | $ 16.410 | $ 13 |
| acciones_arg | PAMP | 4 acciones | $ 19.950 | $ 16 |
| acciones_arg | TGSU2 | 2 acciones | $ 16.620 | $ 13 |
| liquidez | CAUCION/FCI MM |  | $ 36.234 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 399.180 sobre $ 400.000 aportados (-0.20%); mismos aportes en MEP: $ 388.356.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | rebote: Recuperación desde 1.232 extendida a máximos de 1.580 USD (2026-12-28) | en la propuesta del perfil riesgoso (GGAL, PAMP, TGSU2) | sí |
| Merval pesos | rebote: Se extiende la recuperación desde el mínimo de 77.027 (2026-12-28) | en la propuesta del perfil riesgoso (GGAL, PAMP, TGSU2) | sí |
| S&P 500 | cautela: Fuerte suba semanal, pero queda frente a resistencia importante en 7.470-7.630 (2026-12-28) | en la propuesta (SPY); momentum 12m +22% | **no** |
| Nasdaq 100 | cautela: Fuerte avance que lo deja ante resistencia importante en 28.000-29.000 (2026-12-28) | apto pero no propuesto; momentum 12m +25% | **no** |
| Dólar (tipo de cambio) | neutral: Tipo de cambio oficial estable en torno a ARS 1.630 mientras el BCRA compra divisas (2026-12-24) | cobertura en precio neutral | parcial |
| Bonos soberanos | alcista: Compras del BCRA y reservas brutas por encima de USD 52.000 MM sostienen el momentum (2026-12-24) | en la propuesta moderada (AL30, TIR 13.08%) | sí |
| Tasa fija | alcista: Las tasas cortas se calmaron con la inyección de pesos por compras de dólares (2026-12-24) | breakeven neutral | parcial |

## Alertas

- [ALTA] TSLA · investigación oficial: US regulator expands Tesla door handle probe to 3.7 million vehicles - Reuters
- [ALTA] TSLA · investigación oficial: US expands Tesla door handle probe to almost all vehicles in the country - Al Jazeera
- [ALTA] TSLA · investigación oficial: NHTSA Expands Tesla Door-Handle Probe - WSJ
- [ALTA] TSLA · investigación oficial: NHTSA expands probe of Tesla door handles to 3.7M vehicles - Transport Topics
- [ALTA] TSLA · investigación oficial: Tesla Stock Can Deal With the NHTSA’s Expanded Door-Handle Probe - Barron's
- [ALTA] TSLA · investigación oficial: US expands Tesla door handle safety probe to 3.7 million vehicles - Anadolu Ajansı
- [ALTA] AAPL · investigación oficial: Japanese vehicle exporter Apple International orders probe into Thai sales - Tokyo Brief
- [ALTA] NVDA · investigación oficial: Watch Megaspeed Charged in Singapore Probe of Nvidia Diversion - Bloomberg.com
- [ALTA] NVDA · investigación oficial: Megaspeed charged in Singapore: Nvidia chips, export controls and US probe - Israel Hayom
- [ALTA] WMT · investigación oficial: Police continue probe after Greensboro Walmart evacuation; threat deemed not credible - WXLV
- [ALTA] WMT · investigación oficial: Walmart (WMT) Is Under FTC Investigation Over Personalized Pricing - Simply Wall St
- [ALTA] BABA · fraude / irregularidades contables: BABA Investors Have Opportunity to Lead Alibaba Group Holding Limited Securities Fraud Lawsuit with SBS Law - GlobeNewswire
- [MEDIA] AMZN · aranceles / sanciones: Elizabeth Warren Slams Amazon, Other Retailers for Keeping Billions in Tariff Refunds: ‘Big Corporations Are Scamming You’
- [MEDIA] GOOGL · Incidente de ciberseguridad relevante (8-K ítem 1.05)
- [MEDIA] AMZN · demandas: Amazon Walking Pad Lawsuit Claims Defective Safety Features Caused Neck and Back Injuries - AboutLawsuits.com
- [MEDIA] AMZN · demandas: Amazon Sued Over Disability Discrimination as Complaint Alleges Nationwide Workplace Violations - USA Herald
- [MEDIA] AMD · demandas: Advanced Micro Devices (AMD) Draws Class Action Scrutiny After China Disclosure Claims - Simply Wall St
- [MEDIA] V · rebaja de analistas: Visa: The Upside Is Already Priced In (Rating Downgrade) (V) - Seeking Alpha
- [MEDIA] BABA · demandas: Robbins LLP Urges BABA Stockholders to Contact the Firm for Information About the Alibaba Group Holdings Class Action Lawsuit - Morningstar
- [MEDIA] BABA · demandas: Alibaba securities lawsuit expands its class pe... - Pluang
- [MEDIA] GOOGL · demandas: Alphabet (GOOGL) Draws New Class Action Over June 2026 Stock Offerings - Webull
- [MEDIA] WMT · demandas: Garfield v. Wang: Delaware Court Dismisses VIZIO and Walmart Merger Lawsuit - Legal Desire
- [MEDIA] BABA · demandas: Is New Class Action Altering The Investment Case For Alibaba Stock?
- [MEDIA] BABA · demandas: Alibaba Group Faces Securities Class Action Lawsuit Over AI Chips - Smartkarma
- [MEDIA] GOOGL · demandas: A lawsuit alleges Alphabet’s June 2026 offering... - Pluang

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +19% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: KO.
- **sector en crecimiento** · Sector petróleo: +9% en 3 meses (mediana), 3/5 papeles en tendencia alcista. Mejores: CVX, XLE, XOM.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+11%) frente a -6% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector bancos: acelera en el último mes (+6%) frente a -12% en 3 meses. Puede ser el comienzo de una tendencia.
- **corrección en tendencia** · KO corrige (RSI 37) pero sigue sobre su media de 200 ruedas y sube +52% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 37) pero sigue sobre su media de 200 ruedas y sube +38% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · NEM corrige (RSI 37) pero sigue sobre su media de 200 ruedas y sube +21% en 12 meses: posible punto de entrada.
- **nuevo en el top** · TGSU2 entró hoy entre los mejores del ranking de momentum del detector.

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

- AAPL: alerta alta (noticia): investigación oficial: Japanese vehicle exporter Apple International orders probe into Thai sales - Tokyo Brief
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
- NVDA: está -37% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Watch Megaspeed Charged in Singapore Probe of Nvidia Diversion - Bloomberg.com; alerta alta (noticia): investigación oficial: Megaspeed charged in Singapore: Nvidia chips, export controls and US probe - Israel Hayom
- PBR: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -41% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -32% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TSLA: alerta alta (noticia): investigación oficial: US regulator expands Tesla door handle probe to 3.7 million vehicles - Reuters; alerta alta (noticia): investigación oficial: US expands Tesla door handle probe to almost all vehicles in the country - Al Jazeera; alerta alta (noticia): investigación oficial: NHTSA Expands Tesla Door-Handle Probe - WSJ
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
| TGSU2 (Gas Transporter Of The South Inc) | 2024-12-31 20-F | 30.3% | 17% | – | último dato en la SEC: 2024-12-31 |
- AMZN: The AI trade has swallowed the stock market. Investors are barely noticing — yet. (Yahoo Finance, 2026-12-29)
- AMZN: Elizabeth Warren Slams Amazon, Other Retailers for Keeping Billions in Tariff Refunds: ‘Big Corporations Are Scamming You’ (Yahoo Finance, 2026-12-30)
- AMZN: One AI Stock to Buy in 2027 and Hold for Five Years (Yahoo Finance, 2026-12-30)
- PAMP: Pampa Energía cerró la compra de las acciones de AES en tres centrales termoeléctricas - eolomedia (eolomedia, 2026-12-30)
- PAMP: Pampa Energía cerró la compra a AES y se queda con el 30% de la central Guillermo Brown - Shale24 (Shale24, 2026-12-29)
- PAMP: Pampa Energía cerró a la baja y terminó sus operaciones en 4932.50 pesos - 재경일보 (재경일보, 2026-12-29)
- TGSU2: Las acciones argentinas encaminan diciembre en terreno positivo, pero siguen en rojo en el año - Tendencia de Noticias (Tendencia de Noticias, 2026-12-26)
- TGSU2: Semana financiera: los activos argentinos consolidaron una recuperación de fin de año - Diario Neuquino (Diario Neuquino, 2026-12-26)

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
- sec_y_noticias: ok (30 balances, 27 con noticias); 1 errores
- alertas: ok (12 altas, 26 medias, 10 bajas)
- bcra_badlar_serie: ok
