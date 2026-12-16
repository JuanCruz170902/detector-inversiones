# Detector de oportunidades — 2026-12-16

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.94
- Dólar oficial: 1655.0
- Dólar MEP: 1665.1
- Dólar CCL: 1761.8
- Riesgo país (pb): 971.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 5.23

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| T15E7 | 27.0% | X29E7 | -0.01% | 2.01% |
| S29E7 | 27.95% | X29E7 | -0.01% | 2.08% |
| S16F7 | 28.14% | X29E7 | -0.01% | 2.09% |
| S26F7 | 28.4% | X29E7 | -0.01% | 2.11% |
| T30A7 | 30.86% | TZXA7 | -0.04% | 2.27% |
| T31Y7 | 31.59% | TZXY7 | 0.04% | 2.31% |
| T30J7 | 32.08% | TZX27 | -0.04% | 2.35% |
| S16L7 | 33.13% | TZX27 | -0.04% | 2.42% |
| TY30P | 31.8% | TXMJ0 | 0.41% | 2.29% |

## Soberanos en dólares

- AL30: TIR 16.23% · duration 1.61 · paridad 79.7% · precio USD 50.98
- AL29: TIR 14.43% · duration 1.21 · paridad 85.9% · precio USD 51.52
- GD30: TIR 13.54% · duration 1.64 · paridad 82.8% · precio USD 52.96
- GD29: TIR 12.17% · duration 1.22 · paridad 88.0% · precio USD 52.79
- AE38: TIR 15.54% · duration 3.94 · paridad 67.4% · precio USD 67.4
- AL35: TIR 14.54% · duration 4.98 · paridad 64.5% · precio USD 64.55
- AL41: TIR 14.13% · duration 5.15 · paridad 60.7% · precio USD 60.69
- GD35: TIR 13.02% · duration 5.05 · paridad 69.0% · precio USD 69.0
- GD38: TIR 12.99% · duration 4.14 · paridad 73.8% · precio USD 73.77
- GD41: TIR 12.48% · duration 5.35 · paridad 65.5% · precio USD 65.5
- GD46: TIR 12.31% · duration 5.59 · paridad 65.7% · precio USD 59.74

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 2.21% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.60% mensual vs 5.23% del último mes → cobertura barata.
- Brecha MEP/oficial 0.6%.
- Riesgo país 971 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 44817 VN | $ 59.952 | $ 48 |
| dollar_linked | D15E7 | 27 VN | $ 43.646 | $ 35 |
| cer | TZXY7 | 23094 VN | $ 29.976 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 16.320 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 404.195 sobre $ 400.000 aportados (+1.05%); mismos aportes en MEP: $ 391.436.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 2.21% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.60% mensual vs 5.23% del último mes → cobertura barata.
- Brecha MEP/oficial 0.6%.
- Riesgo país 971 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 33612 VN | $ 44.963 | $ 36 |
| cedears_etf | SPY | 2 acciones | $ 40.340 | $ 32 |
| hard_dollar | AL30 | 35 VN | $ 29.670 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 34.936 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 398.016 sobre $ 400.000 aportados (-0.50%); mismos aportes en MEP: $ 391.436.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 2.21% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.60% mensual vs 5.23% del último mes → cobertura barata.
- Brecha MEP/oficial 0.6%.
- Riesgo país 971 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 20.960 | $ 17 |
| cedears | AMZN | 7 acciones | $ 21.385 | $ 17 |
| cedears | EEM | 1 acciones | $ 19.250 | $ 15 |
| tasa_fija | T31Y7 | 16806 VN | $ 22.481 | $ 18 |
| acciones_arg | GGAL | 3 acciones | $ 15.690 | $ 13 |
| acciones_arg | PAMP | 4 acciones | $ 18.730 | $ 15 |
| liquidez | CAUCION/FCI MM |  | $ 31.409 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 386.420 sobre $ 400.000 aportados (-3.40%); mismos aportes en MEP: $ 391.436.

## Alertas

- [ALTA] BABA · investigación oficial: Alibaba Executive's Firm Draws Attention in Nvidia Export Probe - Mena FN
- [ALTA] NVDA · investigación oficial: Nvidia subpoenaed by Justice Department in alleged AI chip smuggling probe: Sources - ABC News - Breaking News, Latest News and Videos
- [ALTA] NVDA · investigación oficial: Senators Press Commerce to Probe Nvidia’s China Chip Dealings - MeriTalk
- [ALTA] WMT · investigación oficial: India court pauses probe of Walmart's Myntra after potential $535 million penalty warning - Reuters
- [ALTA] BABA · investigación oficial: Alibaba executive's firm linked to companies in Nvidia chip smuggling probe: Report - Anadolu Ajansı
- [ALTA] BABA · investigación oficial: Alibaba Executive-Linked Firm Obtained Restricted Nvidia Chips, Probe Finds - BigGo Finance
- [ALTA] BABA · investigación oficial: Alibaba Faces New Scrutiny in Nvidia Chip Probe - TipRanks
- [ALTA] BABA · fraude / irregularidades contables: BABA Investors Have Opportunity to Lead Alibaba Group Holding Limited Securities Fraud Lawsuit with SBS Law - GlobeNewswire
- [ALTA] WMT · investigación oficial: EXCLUSIVE: India warns Walmart unit Myntra, Tiger Global of penalties in e-commerce probe - Reuters
- [ALTA] META · investigación oficial: Meta Platforms (META) Draws UK Antitrust Probe As Muse Rolls Across Services - Yahoo Finance
- [ALTA] NVDA · Salida o reemplazo del CEO según el 8-K: «Chief Executive Officer Compensation Jen-Hsun Huang, the Company&#8217;s President and Chief Executive Officer, resigned on November 11, 2026 due to his violati…» (8-K ítem 5.02)
- [MEDIA] GLOBAL · VIX en 25.4: volatilidad alta (más de 25) (afecta: renta variable)
- [MEDIA] MX · El peso mexicano se debilita: -0.6% en 5 ruedas, +7.1% en un mes (afecta: EWW, MELI, WMT)
- [MEDIA] AR · El dólar oficial subió 5.2% en el último mes (afecta: AE38, AL29, AL30, AL35, AL41, ALUA, BBAR, BMA, BYMA, CEPU, COME, CRES, EDN, GD30, GD46, GGAL, LOMA, MELI, MIRG, PAMP, SUPV, TGNO4, TGSU2, TRAN, TXAR, VALO, YPFD)
- [MEDIA] petroleo · El sector petróleo cae hoy -3.0% mediana (5 papeles; el peor XOM -3.7%) (afecta: CVX, PBR, XLE, XOM, YPFD)
- [MEDIA] AAPL · demandas: Apple Iphone Lawsuit Claim Deadline: $250 million settlement, Dec. 21 claim cutoff - شبكة تواصل الإخبارية
- [MEDIA] AMZN · demandas: Amazon owes weight-loss brand $27.8 million in trademark lawsuit, US jury says - Reuters
- [MEDIA] AMZN · demandas: Amazon hit with class action lawsuit over alleged unpaid wages in Colorado - Top Class Actions
- [MEDIA] AMZN · demandas: Amazon AI e-bike lawsuit challenges shopping answers - NeoTeo
- [MEDIA] TSLA · demandas: Dad, 14-year-old son killed after Tesla doors wouldn’t open following fiery crash, lawsuit says - WCAX
- [MEDIA] TSLA · demandas: Tesla Once Again Hit With Class Action Lawsuit in Canada - Le Guide de l'auto
- [MEDIA] TSLA · demandas: Tesla faces proposed Canadian class action lawsuit over Full Self-Driving hardware - Drive Tesla Canada
- [MEDIA] AMD · rebaja de analistas: AMD Stock: Why You Should Consider Put Options (Rating Downgrade) (NASDAQ:AMD) - Seeking Alpha
- [MEDIA] WMT · demandas: Walmart’s $2.9 billion tariff refund subject of customer lawsuit - The Arkansas Democrat-Gazette
- [MEDIA] XOM · rebaja de analistas: ExxonMobil (NYSE:XOM) Stock Falls 3.1% After Analyst Downgrade - MarketBeat

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +20% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: KO.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+11%) frente a -17% en 3 meses. Puede ser el comienzo de una tendencia.
- **corrección en tendencia** · SPY corrige (RSI 25) pero sigue sobre su media de 200 ruedas y sube +16% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · IWM corrige (RSI 39) pero sigue sobre su media de 200 ruedas y sube +20% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · XLE corrige (RSI 22) pero sigue sobre su media de 200 ruedas y sube +44% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · XLF corrige (RSI 23) pero sigue sobre su media de 200 ruedas y sube +15% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · AAPL corrige (RSI 15) pero sigue sobre su media de 200 ruedas y sube +35% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · KO corrige (RSI 19) pero sigue sobre su media de 200 ruedas y sube +48% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 26) pero sigue sobre su media de 200 ruedas y sube +44% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · XOM corrige (RSI 32) pero sigue sobre su media de 200 ruedas y sube +45% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · CVX corrige (RSI 10) pero sigue sobre su media de 200 ruedas y sube +44% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · BRKB corrige (RSI 16) pero sigue sobre su media de 200 ruedas y sube +21% en 12 meses: posible punto de entrada.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | +1.1% | +20.3% | 2/2 | WMT, KO |
| tecnología | -5.2% | +1.4% | 6/8 | META, TSLA, AAPL |
| petróleo | -6.4% | -3.6% | 3/5 | CVX, XOM, XLE |
| energía argentina | +11.5% | -16.9% | 0/7 | TRAN, TGNO4, CEPU |
| minería | -9.2% | -18.2% | 1/4 | NEM, BHP, FCX |
| bancos | -1.1% | -21.4% | 1/7 | XLF, VALO, JPM |
| materiales | -11.2% | -25.8% | 0/3 | BHP, FCX, VALE |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | -4.6% | -0.2% | +16.4% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | -3.3% | -2.5% | +20.0% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | -4.5% | -2.9% | +17.4% | alcista |
| Emergentes (EEM) | -5.5% | -10.1% | +16.7% | bajista |
| Argentina (acciones, en pesos) (Merval*) | +9.6% | -13.0% | -20.3% | bajista |
| Brasil (EWZ) | -5.1% | -18.4% | -0.8% | bajista |

### Papeles a revisar (semáforo rojo)

- BABA: está -31% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Alibaba Executive's Firm Draws Attention in Nvidia Export Probe - Mena FN; alerta alta (noticia): investigación oficial: Alibaba executive's firm linked to companies in Nvidia chip smuggling probe: Report - Anadolu Ajansı
- BBAR: está -50% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- BHP: está -21% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- BMA: está -35% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- BYMA: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- CRES: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- EDN: está -40% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- EWZ: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- FCX: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -17% en el último mes
- GGAL: está -39% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- GOOGL: está -23% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (noticia): demandas: A lawsuit alleges Alphabet’s June 2026 offering documents misled investors; a securities class action has been filed. - Pluang
- MELI: está -23% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El peso mexicano se debilita: -0.6% en 5 ruedas, +7.1% en un mes
- META: alerta alta (noticia): investigación oficial: Meta Platforms (META) Draws UK Antitrust Probe As Muse Rolls Across Services - Yahoo Finance; alerta media (evento): Renuncia o salida de un director o ejecutivo (8-K ítem 5.02); alerta media (contable): Piotroski F 3/7: fundamentos en deterioro
- NVDA: está -46% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Nvidia subpoenaed by Justice Department in alleged AI chip smuggling probe: Sources - ABC News - Breaking News, Latest News and Videos; alerta alta (noticia): investigación oficial: Senators Press Commerce to Probe Nvidia’s China Chip Dealings - MeriTalk
- PBR: está -39% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -12% en el último mes
- SUPV: está -45% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- TGNO4: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- TGSU2: está -23% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- TRAN: está -26% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- VALE: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -11% en el último mes
- VALO: está -22% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- WMT: alerta alta (noticia): investigación oficial: India court pauses probe of Walmart's Myntra after potential $535 million penalty warning - Reuters; alerta alta (noticia): investigación oficial: EXCLUSIVE: India warns Walmart unit Myntra, Tiger Global of penalties in e-commerce probe - Reuters; alerta media (pais): El peso mexicano se debilita: -0.6% en 5 ruedas, +7.1% en un mes
- YPFD: está -35% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 20.3 | – |
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 14.1 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
- AMZN: Amazon doubles down on threat to move delivery operations out of NYC if Mamdani-backed bill passes (Yahoo Finance, 2026-12-15)
- AMZN: AMZN, GOOGL, ORCL, Other Cloud Stocks In Focus As Pentagon Reportedly Seeks $50B Infusion To Expand Compute Capacity (Yahoo Finance, 2026-12-16)
- AMZN: The Zacks Analyst Blog Highlights Amazon, Morgan Stanley, Applied Materials and Alpha Pro Tech (Yahoo Finance, 2026-12-16)
- CVX: Why AI Data Centers Are Building Their Own Power Plants Next to the Gas Wells (Yahoo Finance, 2026-12-15)
- CVX: Chevron Advances Iraq Oilfield Talks: What's Next for the Stock? (Yahoo Finance, 2026-12-15)
- CVX: Where Does Chevron (CVX) Value Sit After Its 2027 Spending Shift? (Yahoo Finance, 2026-12-15)
- PAMP: Pampa se anticipa a las privatizaciones y acuerda comprarle a AES acciones en tres centrales eléctricas - Bloomberg Línea (Bloomberg Línea, 2026-12-15)
- PAMP: La empresa estadounidense AES reduce su presencia en Argentina y vende acciones de termoeléctricas a Pampa Energía - Perfil (Perfil, 2026-12-14)
- PAMP: Pampa Energía aumentó su participación en dos termoeléctricas que serán privatizadas a comienzos de 2027 - Infobae (Infobae, 2026-12-14)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +47.4% | +44.7% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +83.5% | +70.4% (SPY) | -20.1% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +42.5% | +84.7% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +47.4% | 23.4% | -14.5% | 2.03 | +44.7% | 1.53 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +38.6% | 22.6% | -19.6% | 1.71 | +44.7% | 1.53 |
| moderado_cedears_etf | 6m+12m / vol | +43.9% | 22.8% | -15.9% | 1.92 | +44.7% | 1.53 |
| moderado_cedears_etf | actual, top 5 | +59.7% | 20.7% | -12.3% | 2.88 | +70.4% | 2.09 |
| moderado_cedears_etf | actual, sin filtros | +44.5% | 24.9% | -14.4% | 1.79 | +44.7% | 1.53 |
| riesgoso_cedears | actual (12m) | +83.5% | 45.5% | -20.1% | 1.83 | +70.4% | 2.09 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +49.7% | 39.4% | -20.4% | 1.26 | +70.4% | 2.09 |
| riesgoso_cedears | 6m+12m / vol | +69.8% | 34.2% | -14.5% | 2.04 | +70.4% | 2.09 |
| riesgoso_cedears | actual, top 5 | +79.0% | 44.6% | -14.4% | 1.77 | +70.4% | 2.09 |
| riesgoso_cedears | actual, sin filtros | +84.8% | 45.8% | -18.4% | 1.85 | +70.4% | 2.09 |
| riesgoso_acciones_arg | actual (12m) | +42.5% | 63.1% | -50.7% | 0.67 | +84.7% | 1.36 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +27.7% | 51.6% | -58.2% | 0.54 | +84.7% | 1.36 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +84.7% | 1.36 |
| riesgoso_acciones_arg | actual, top 5 | +50.7% | 55.9% | -52.9% | 0.91 | +84.7% | 1.36 |
| riesgoso_acciones_arg | actual, sin filtros | +44.0% | 57.5% | -51.6% | 0.76 | +84.7% | 1.36 |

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
- calendario_balances: ok (nasdaq, 93 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: fallaron 13: XLK, XLV, XLI, XLU, XLP, XLY, XLB, GLD
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 26 con noticias)
- alertas: ok (11 altas, 43 medias, 11 bajas)
- bcra_badlar_serie: ok
