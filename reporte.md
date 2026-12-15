# Detector de oportunidades — 2026-12-15

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.83
- Dólar oficial: 1655.0
- Dólar MEP: 1665.4
- Dólar CCL: 1761.2
- Riesgo país (pb): 940.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 5.52

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| T15E7 | 27.3% | X29E7 | 0.24% | 2.01% |
| S29E7 | 28.22% | X29E7 | 0.24% | 2.07% |
| S16F7 | 28.3% | X29E7 | 0.24% | 2.08% |
| S26F7 | 28.63% | X29E7 | 0.24% | 2.1% |
| T30A7 | 31.45% | TZXA7 | 2.17% | 2.12% |
| T31Y7 | 32.52% | TZXY7 | 5.33% | 1.93% |
| T30J7 | 32.9% | TZX27 | 5.11% | 1.97% |
| S16L7 | 33.74% | TZX27 | 5.11% | 2.03% |
| TY30P | 31.94% | TXMJ0 | 7.44% | 1.73% |

## Soberanos en dólares

- AL30: TIR 17.11% · duration 1.61 · paridad 78.7% · precio USD 50.34
- GD30: TIR 14.65% · duration 1.63 · paridad 81.4% · precio USD 52.1
- AL29: TIR 14.6% · duration 1.21 · paridad 85.7% · precio USD 51.41
- GD29: TIR 13.12% · duration 1.22 · paridad 87.0% · precio USD 52.23
- AE38: TIR 15.92% · duration 3.92 · paridad 66.5% · precio USD 66.52
- AL35: TIR 14.79% · duration 4.98 · paridad 63.8% · precio USD 63.83
- AL41: TIR 14.45% · duration 5.12 · paridad 59.8% · precio USD 59.79
- GD35: TIR 13.49% · duration 5.03 · paridad 67.6% · precio USD 67.56
- GD38: TIR 13.49% · duration 4.1 · paridad 72.4% · precio USD 72.42
- GD41: TIR 13.07% · duration 5.28 · paridad 63.7% · precio USD 63.71
- GD46: TIR 12.19% · duration 5.61 · paridad 66.1% · precio USD 60.09

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 2.04% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.67% mensual vs 5.52% del último mes → cobertura barata.
- Brecha MEP/oficial 0.6%.
- Riesgo país 940 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 45029 VN | $ 59.952 | $ 48 |
| dollar_linked | D15E7 | 27 VN | $ 43.659 | $ 35 |
| cer | TZXY7 | 23076 VN | $ 29.976 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 16.307 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 404.452 sobre $ 400.000 aportados (+1.11%); mismos aportes en MEP: $ 391.506.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 2.04% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.67% mensual vs 5.52% del último mes → cobertura barata.
- Brecha MEP/oficial 0.6%.
- Riesgo país 940 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 33771 VN | $ 44.963 | $ 36 |
| cedears_etf | SPY | 2 acciones | $ 41.020 | $ 33 |
| hard_dollar | AL30 | 35 VN | $ 29.330 | $ 23 |
| liquidez | CAUCION/FCI MM |  | $ 34.595 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 398.981 sobre $ 400.000 aportados (-0.25%); mismos aportes en MEP: $ 391.506.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 2.04% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.67% mensual vs 5.52% del último mes → cobertura barata.
- Brecha MEP/oficial 0.6%.
- Riesgo país 940 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 21.550 | $ 17 |
| cedears | AMZN | 7 acciones | $ 21.788 | $ 17 |
| cedears | EEM | 1 acciones | $ 19.450 | $ 16 |
| tasa_fija | T31Y7 | 16885 VN | $ 22.481 | $ 18 |
| acciones_arg | GGAL | 3 acciones | $ 15.255 | $ 12 |
| acciones_arg | PAMP | 4 acciones | $ 18.840 | $ 15 |
| liquidez | CAUCION/FCI MM |  | $ 30.541 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 387.700 sobre $ 400.000 aportados (-3.07%); mismos aportes en MEP: $ 391.506.

## Alertas

- [ALTA] NVDA · investigación oficial: Alibaba executive's firm linked to companies in Nvidia chip smuggling probe: Report - Anadolu Ajansı
- [ALTA] NVDA · investigación oficial: French competition authority says Nvidia probe making good progress - marketscreener.com
- [ALTA] WMT · investigación oficial: India court pauses probe of Walmart's Myntra after potential $535 million penalty warning - Reuters
- [ALTA] WMT · investigación oficial: Walmart-Owned Myntra Faces Potential US$535 Million Penalty Over Indian E-Commerce Probe - Global Cosmetics News
- [ALTA] BABA · investigación oficial: Alibaba executive's firm linked to companies in Nvidia chip smuggling probe: Report - Anadolu Ajansı
- [ALTA] BABA · investigación oficial: Alibaba Executive-Linked Firm Obtained Restricted Nvidia Chips, Probe Finds - BigGo Finance
- [ALTA] BABA · investigación oficial: Alibaba Faces New Scrutiny in Nvidia Chip Probe - TipRanks
- [ALTA] BABA · fraude / irregularidades contables: BABA Investors Have Opportunity to Lead Alibaba Group Holding Limited Securities Fraud Lawsuit with SBS Law - GlobeNewswire
- [ALTA] NVDA · investigación oficial: Nvidia saga continues as DOJ reportedly opens probe into Alice Huang - Mashable
- [ALTA] META · investigación oficial: Meta Platforms (META) Draws UK Antitrust Probe As Muse Rolls Across Services - Yahoo Finance
- [ALTA] META · investigación oficial: CPI | Meta Faces UK Antitrust Probe Over WhatsApp AI Restrictions - PYMNTS.com
- [ALTA] GOOGL · investigación oficial: Should Alphabet (GOOGL) Investors Worry About A Federal Probe Into School AI? - Simply Wall St
- [ALTA] NVDA · Salida o reemplazo del CEO según el 8-K: «Chief Executive Officer Compensation Jen-Hsun Huang, the Company&#8217;s President and Chief Executive Officer, resigned on November 11, 2026 due to his violati…» (8-K ítem 5.02)
- [MEDIA] AAPL · rebaja de analistas: Apple: Rented AI, Hidden Costs, And A Premium Valuation (Rating Downgrade) (NASDAQ:AAPL) - Seeking Alpha
- [MEDIA] AAPL · rebaja de analistas: Apple iPhone 20 Pro (Max): Rumor points to controversial downgrade - Notebookcheck
- [MEDIA] TSLA · demandas: Tesla Once Again Hit With Class Action Lawsuit in Canada - Le Guide de l'auto
- [MEDIA] TSLA · demandas: Tesla faces proposed Canadian class action lawsuit over Full Self-Driving hardware - Drive Tesla Canada
- [MEDIA] TSLA · demandas: Class-action lawsuit application filed in Canada against Tesla over Full Self-Driving — Electrek - UA.NEWS
- [MEDIA] CVX · aranceles / sanciones: Trump Wants to Send US Oil to China. Beijing’s 20% Crude Tariff Is the Catch for Exxon and Chevron
- [MEDIA] BABA · rebaja de analistas: Alibaba: Increasing Uncertainty, But Still A 'Buy' (Rating Downgrade) (BABA) - Seeking Alpha
- [MEDIA] MX · El peso mexicano se debilita: -0.6% en 5 ruedas, +7.1% en un mes (afecta: EWW, MELI, WMT)
- [MEDIA] AR · El dólar oficial subió 5.5% en el último mes (afecta: AE38, AL29, AL30, AL35, AL41, ALUA, BBAR, BMA, BYMA, CEPU, COME, CRES, EDN, GD30, GD46, GGAL, LOMA, MELI, MIRG, PAMP, SUPV, TGNO4, TGSU2, TRAN, TXAR, VALO, YPFD)
- [MEDIA] KO · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- [MEDIA] JNJ · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- [MEDIA] AAPL · demandas: Deadline approaching to claim money from Apple's $250 million Siri lawsuit settlement - cbs19.tv

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +23% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: KO.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+7%) frente a -17% en 3 meses. Puede ser el comienzo de una tendencia.
- **corrección en tendencia** · XLE corrige (RSI 29) pero sigue sobre su media de 200 ruedas y sube +50% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · AAPL corrige (RSI 35) pero sigue sobre su media de 200 ruedas y sube +39% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · KO corrige (RSI 27) pero sigue sobre su media de 200 ruedas y sube +48% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 38) pero sigue sobre su media de 200 ruedas y sube +45% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JPM corrige (RSI 32) pero sigue sobre su media de 200 ruedas y sube +10% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · XOM corrige (RSI 36) pero sigue sobre su media de 200 ruedas y sube +47% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · CVX corrige (RSI 18) pero sigue sobre su media de 200 ruedas y sube +52% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · BRKB corrige (RSI 36) pero sigue sobre su media de 200 ruedas y sube +27% en 12 meses: posible punto de entrada.
- **nuevo en el top** · V entró hoy entre los mejores del ranking de momentum del detector.
- **nuevo en el top** · TRAN entró hoy entre los mejores del ranking de momentum del detector.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | +2.8% | +23.0% | 2/2 | WMT, KO |
| tecnología | -2.1% | +3.1% | 6/8 | AAPL, META, AMZN |
| petróleo | -3.0% | -0.9% | 3/5 | XOM, CVX, XLE |
| energía argentina | +7.4% | -16.6% | 0/7 | TRAN, CEPU, TGNO4 |
| minería | -10.3% | -22.3% | 1/4 | NEM, BHP, FCX |
| bancos | -3.1% | -23.3% | 2/7 | XLF, VALO, JPM |
| materiales | -12.0% | -29.5% | 0/3 | BHP, FCX, VALE |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | -2.6% | +1.4% | +18.0% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | -2.1% | -0.4% | +22.3% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | -3.0% | -2.5% | +18.9% | alcista |
| Emergentes (EEM) | -3.1% | -8.9% | +19.2% | bajista |
| Brasil (EWZ) | -2.8% | -13.3% | +2.7% | bajista |
| Argentina (acciones, en pesos) (Merval*) | +3.7% | -14.2% | -20.7% | bajista |

### Papeles a revisar (semáforo rojo)

- BABA: está -28% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Alibaba executive's firm linked to companies in Nvidia chip smuggling probe: Report - Anadolu Ajansı; alerta alta (noticia): investigación oficial: Alibaba Executive-Linked Firm Obtained Restricted Nvidia Chips, Probe Finds - BigGo Finance
- BBAR: está -52% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -11% en el último mes
- BHP: está -21% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -9% en el último mes
- BMA: está -37% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.5% en el último mes
- BYMA: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.5% en el último mes
- CEPU: está -20% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.5% en el último mes
- COME: está -22% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.5% en el último mes
- CRES: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.5% en el último mes
- EDN: está -42% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.5% en el último mes
- EWZ: está -25% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- FCX: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -17% en el último mes
- GGAL: está -42% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.5% en el último mes
- GOOGL: está -21% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Should Alphabet (GOOGL) Investors Worry About A Federal Probe Into School AI? - Simply Wall St; debajo de su media de 200 ruedas (tendencia bajista)
- MELI: está -21% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El peso mexicano se debilita: -0.6% en 5 ruedas, +7.1% en un mes
- META: alerta alta (noticia): investigación oficial: Meta Platforms (META) Draws UK Antitrust Probe As Muse Rolls Across Services - Yahoo Finance; alerta alta (noticia): investigación oficial: CPI | Meta Faces UK Antitrust Probe Over WhatsApp AI Restrictions - PYMNTS.com; alerta media (evento): Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- NVDA: está -43% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Alibaba executive's firm linked to companies in Nvidia chip smuggling probe: Report - Anadolu Ajansı; alerta alta (noticia): investigación oficial: French competition authority says Nvidia probe making good progress - marketscreener.com
- PBR: está -37% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -8% en el último mes
- SUPV: está -48% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -8% en el último mes
- TGNO4: está -35% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.5% en el último mes
- TGSU2: está -24% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.5% en el último mes
- TRAN: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.5% en el último mes
- VALE: está -32% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -12% en el último mes
- VALO: está -21% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.5% en el último mes
- WMT: alerta alta (noticia): investigación oficial: India court pauses probe of Walmart's Myntra after potential $535 million penalty warning - Reuters; alerta alta (noticia): investigación oficial: Walmart-Owned Myntra Faces Potential US$535 Million Penalty Over Indian E-Commerce Probe - Global Cosmetics News; alerta media (pais): El peso mexicano se debilita: -0.6% en 5 ruedas, +7.1% en un mes
- YPFD: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 20.6 | – |
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 14.4 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
- AMZN: Buy Amazon Stock Now, Or Wait For The Cash? (Yahoo Finance, 2026-12-15)
- AMZN: $10,000 in Amazon Stock vs. $10,000 in Eli Lilly: Which Could Be Worth More by 2030? (Yahoo Finance, 2026-12-15)
- AMZN: Nvidia Gives Amazon Nearly a Year to Pay for AI Chips (Yahoo Finance, 2026-12-15)
- CVX: Where Does Chevron (CVX) Value Sit After Its 2027 Spending Shift? (Yahoo Finance, 2026-12-15)
- CVX: Trump Wants to Send US Oil to China. Beijing’s 20% Crude Tariff Is the Catch for Exxon and Chevron (Yahoo Finance, 2026-12-15)
- CVX: Chevron or Dorian LPG: I Can Only Pick One Dividend Stock for the Next 10 Years. Here’s Mine (Yahoo Finance, 2026-12-15)
- PAMP: Pampa se anticipa a las privatizaciones y acuerda comprarle a AES acciones en tres centrales eléctricas - Bloomberg Línea (Bloomberg Línea, 2026-12-15)
- PAMP: La empresa estadounidense AES reduce su presencia en Argentina y vende acciones de termoeléctricas a Pampa Energía - Perfil (Perfil, 2026-12-14)
- PAMP: Pampa Energía aumentó su participación en dos termoeléctricas que serán privatizadas a comienzos de 2027 - Infobae (Infobae, 2026-12-14)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +48.8% | +45.6% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +84.9% | +71.2% (SPY) | -17.8% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +42.6% | +83.5% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +48.8% | 23.0% | -14.5% | 2.12 | +45.6% | 1.57 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +40.7% | 22.0% | -19.6% | 1.85 | +45.6% | 1.57 |
| moderado_cedears_etf | 6m+12m / vol | +46.0% | 22.2% | -15.9% | 2.07 | +45.6% | 1.57 |
| moderado_cedears_etf | actual, top 5 | +61.1% | 20.3% | -12.3% | 3.01 | +71.2% | 2.13 |
| moderado_cedears_etf | actual, sin filtros | +45.8% | 24.5% | -14.4% | 1.87 | +45.6% | 1.57 |
| riesgoso_cedears | actual (12m) | +84.9% | 45.3% | -17.8% | 1.87 | +71.2% | 2.13 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +50.9% | 39.2% | -20.4% | 1.3 | +71.2% | 2.13 |
| riesgoso_cedears | 6m+12m / vol | +70.8% | 34.1% | -14.5% | 2.08 | +71.2% | 2.13 |
| riesgoso_cedears | actual, top 5 | +80.3% | 44.4% | -14.4% | 1.81 | +71.2% | 2.13 |
| riesgoso_cedears | actual, sin filtros | +85.5% | 45.7% | -17.2% | 1.87 | +71.2% | 2.13 |
| riesgoso_acciones_arg | actual (12m) | +42.6% | 63.1% | -50.7% | 0.68 | +83.5% | 1.34 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +27.1% | 51.6% | -58.2% | 0.53 | +83.5% | 1.34 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +83.5% | 1.34 |
| riesgoso_acciones_arg | actual, top 5 | +50.9% | 55.9% | -52.9% | 0.91 | +83.5% | 1.34 |
| riesgoso_acciones_arg | actual, sin filtros | +44.1% | 57.5% | -51.6% | 0.77 | +83.5% | 1.34 |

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
- calendario_balances: ok (nasdaq, 112 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: fallaron 13: XLK, XLV, XLI, XLU, XLP, XLY, XLB, GLD
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 29 con noticias); 2 errores
- alertas: ok (13 altas, 37 medias, 9 bajas)
- bcra_badlar_serie: ok
