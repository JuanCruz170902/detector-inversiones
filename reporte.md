# Detector de oportunidades — 2026-12-12

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.75
- Dólar oficial: 1655.0
- Dólar MEP: 1659.1
- Dólar CCL: 1756.3
- Riesgo país (pb): 923.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 5.25

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| T15E7 | 27.14% | X29E7 | 1.49% | 1.9% |
| S29E7 | 28.05% | X29E7 | 1.49% | 1.96% |
| S16F7 | 28.67% | X29E7 | 1.49% | 2.0% |
| S26F7 | 28.72% | X29E7 | 1.49% | 2.0% |
| T30A7 | 31.15% | TZXA7 | 4.77% | 1.89% |
| T31Y7 | 32.76% | TZXY7 | 5.34% | 1.95% |
| T30J7 | 32.93% | TZX27 | 5.07% | 1.98% |
| S16L7 | 33.88% | TZX27 | 5.07% | 2.04% |
| TY30P | 31.92% | TXMJ0 | 7.46% | 1.72% |

## Soberanos en dólares

- AL30: TIR 16.36% · duration 1.62 · paridad 79.4% · precio USD 50.8
- GD30: TIR 14.04% · duration 1.65 · paridad 82.0% · precio USD 52.5
- AL29: TIR 13.83% · duration 1.22 · paridad 86.3% · precio USD 51.78
- GD29: TIR 10.36% · duration 1.25 · paridad 89.7% · precio USD 53.8
- AE38: TIR 15.56% · duration 3.95 · paridad 67.3% · precio USD 67.26
- AL35: TIR 14.57% · duration 4.99 · paridad 64.3% · precio USD 64.35
- AL41: TIR 14.22% · duration 5.15 · paridad 60.4% · precio USD 60.36
- GD35: TIR 13.12% · duration 5.06 · paridad 68.6% · precio USD 68.6
- GD38: TIR 13.11% · duration 4.14 · paridad 73.3% · precio USD 73.34
- GD41: TIR 12.77% · duration 5.32 · paridad 64.5% · precio USD 64.52
- GD46: TIR 12.03% · duration 5.66 · paridad 66.6% · precio USD 60.52

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.96% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.80% mensual vs 5.25% del último mes → cobertura barata.
- Brecha MEP/oficial 0.2%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 45171 VN | $ 59.951 | $ 48 |
| dollar_linked | D15E7 | 27 VN | $ 43.797 | $ 35 |
| cer | TZXY7 | 23102 VN | $ 29.975 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 16.171 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 405.379 sobre $ 400.000 aportados (+1.34%); mismos aportes en MEP: $ 390.025.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.96% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.80% mensual vs 5.25% del último mes → cobertura barata.
- Brecha MEP/oficial 0.2%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 33878 VN | $ 44.963 | $ 36 |
| hard_dollar | AL30 | 35 VN | $ 29.488 | $ 24 |
| cedears_etf | EEM | 1 acciones | $ 20.210 | $ 16 |
| cedears_etf | SPY | 1 acciones | $ 20.750 | $ 17 |
| liquidez | CAUCION/FCI MM |  | $ 34.497 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 401.321 sobre $ 400.000 aportados (+0.33%); mismos aportes en MEP: $ 390.025.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.96% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.80% mensual vs 5.25% del último mes → cobertura barata.
- Brecha MEP/oficial 0.2%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 21.810 | $ 17 |
| cedears | EEM | 1 acciones | $ 20.210 | $ 16 |
| cedears | SPY | 1 acciones | $ 20.750 | $ 17 |
| tasa_fija | T31Y7 | 16939 VN | $ 22.481 | $ 18 |
| acciones_arg | GGAL | 4 acciones | $ 19.740 | $ 16 |
| acciones_arg | PAMP | 4 acciones | $ 17.820 | $ 14 |
| liquidez | CAUCION/FCI MM |  | $ 27.090 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 389.489 sobre $ 400.000 aportados (-2.63%); mismos aportes en MEP: $ 390.025.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Bonos soberanos | alcista: Ve divergencia entre el riesgo país y la fortaleza macro; la mejora política refuerza la tesis (2026-12-04) | en la propuesta moderada (AL30, TIR 16.36%) | sí |
| Merval USD (CCL) | alcista: Precios de activos argentinos rezagados frente a la macro, con oficialismo competitivo para 2027 (2026-12-04) | alertas de país: El dólar oficial subió 5.2% en el último mes | **no** |

## Alertas

- [ALTA] NVDA · investigación oficial: Ranking Member Maxine Waters Demands SEC Probe into Trump’s Role in NVIDIA CEO’s Reinstatement, Board Governance Failures, and Potential Securities Law Violations, Including Insider Trading - U.S. House Committee on Financial Services Democrats (.gov)
- [ALTA] NVDA · investigación oficial: Nvidia's Jensen Huang pay slashed to $1 amid SEC investigation - InvestmentNews
- [ALTA] NVDA · Salida o reemplazo del CEO según el 8-K: «Chief Executive Officer Compensation Jen-Hsun Huang, the Company&#8217;s President and Chief Executive Officer, resigned on November 11, 2026 due to his violati…» (8-K ítem 5.02)
- [ALTA] AMZN · fraude / irregularidades contables: Former Amazon Employee Pleads Guilty to $24M Invoice Fraud Scheme - edhat
- [ALTA] TSLA · investigación oficial: Tesla avoids recall of 2.2 million vehicles after federal acceleration probe - Austin American-Statesman
- [ALTA] AMD · fraude / irregularidades contables: AMD Investors Have Opportunity to Join Advanced Micro Devices, Inc. Fraud Investigation with SBS Law - StreetInsider
- [ALTA] WMT · fraude / irregularidades contables: Six face Florida fraud charges involving fake SNAP, EBT cards at Walmart - Florida Today
- [ALTA] WMT · investigación oficial: The Biz: Bad Bunny Leads Spotify Rankings; Goldenvoice, Coachella Sue Walmart; State AGs Probe LN Data Breach - Pollstar News
- [MEDIA] MSFT · rebaja de analistas: Microsoft Is Under Attack From Alphabet And Anthropic (Rating Downgrade) - Seeking Alpha
- [MEDIA] GOOGL · rebaja de analistas: Microsoft Is Under Attack From Alphabet And Anthropic (Rating Downgrade) - Seeking Alpha
- [MEDIA] TSLA · demandas: Dad, son killed in Tesla crash; federal lawsuit alleges defective door releases trapped them inside - WSB-TV
- [MEDIA] TSLA · demandas: Tesla Door Release Lawsuit: Model 3 Fire Kills 2 - shattered.io
- [MEDIA] TSLA · demandas: Lawsuit Filed Against Tesla in US Over Fatal Crash Allegedly Caused by Autopilot Malfunction - SBS 뉴스
- [MEDIA] TSLA · rebaja de analistas: Why is Uber stock down? A Wells Fargo downgrade over Tesla and Waymo robotaxis, and a seventh straight loss - Nacionale
- [MEDIA] MX · El peso mexicano se debilita: +0.5% en 5 ruedas, +7.1% en un mes (afecta: EWW, MELI, WMT)
- [MEDIA] AR · El dólar oficial subió 5.2% en el último mes (afecta: AE38, AL29, AL30, AL35, AL41, ALUA, BBAR, BMA, BYMA, CEPU, COME, CRES, EDN, GD30, GD46, GGAL, LOMA, MELI, MIRG, PAMP, SUPV, TGNO4, TGSU2, TRAN, TXAR, VALO, YPFD)
- [MEDIA] petroleo · El sector petróleo cae hoy -4.5% mediana (5 papeles; el peor CVX -5.3%) (afecta: CVX, PBR, XLE, XOM, YPFD)
- [MEDIA] MSFT · demandas: Microsoft, Valve win dismissal of price-fixing lawsuit - The Seattle Times
- [MEDIA] GOOGL · demandas: GOOGL, GOOG, GOOGM, GOOGN Investors Have Opportunity to Lead Alphabet Inc. Securities Lawsuit - PR Newswire
- [MEDIA] TSLA · rebaja de analistas: Uber Stock Faces Robotaxi Squeeze from Waymo and Tesla, Wells Fargo Warns in Downgrade - Yahoo Finance
- [MEDIA] KO · demandas: Federal Court Denies Dismissal Of EEOC Lawsuit Over Coca-Cola’s Female Employee Retreat - Legal 500
- [MEDIA] META · regulación / multas: Why Is Meta Platforms (META) Under UK Antitrust Scrutiny Over AI Assistants? - Simply Wall St
- [MEDIA] AMD · rebaja de analistas: Advanced Micro Devices (NASDAQ:AMD) Shares Down 6.9% on Analyst Downgrade - MarketBeat
- [MEDIA] KO · rebaja de analistas: FTSE 100 movers: Coca-Cola HBC surges; Experian hit by downgrade - London South East
- [MEDIA] AAPL · demandas: Own an iPhone? Time Is Running Out for You to Claim Up to $95 From Apple’s AI Lawsuit Settlement - money.com

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +23% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: KO.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+5%) frente a -19% en 3 meses. Puede ser el comienzo de una tendencia.
- **corrección en tendencia** · JPM corrige (RSI 36) pero sigue sobre su media de 200 ruedas y sube +15% en 12 meses: posible punto de entrada.
- **nuevo en el top** · BMA entró hoy entre los mejores del ranking de momentum del detector.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | +5.1% | +23.1% | 2/2 | WMT, KO |
| tecnología | +0.7% | +2.1% | 6/8 | META, AAPL, AMZN |
| petróleo | -1.8% | +0.4% | 3/5 | XOM, CVX, XLE |
| minería | -6.4% | -18.5% | 2/4 | NEM, BHP, FCX |
| energía argentina | +4.6% | -18.9% | 0/7 | TRAN, TGNO4, CEPU |
| bancos | -2.3% | -22.5% | 2/7 | XLF, VALO, JPM |
| materiales | -7.2% | -26.4% | 1/3 | BHP, FCX, VALE |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | +1.0% | +1.9% | +18.6% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | +3.0% | -1.1% | +19.6% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | +1.2% | -1.2% | +23.4% | alcista |
| Emergentes (EEM) | +1.9% | -7.7% | +23.1% | alcista |
| Brasil (EWZ) | -0.4% | -13.7% | +1.5% | bajista |
| Argentina (acciones, en pesos) (Merval*) | +3.1% | -16.8% | -21.1% | bajista |

### Papeles a revisar (semáforo rojo)

- AMD: alerta alta (noticia): fraude / irregularidades contables: AMD Investors Have Opportunity to Join Advanced Micro Devices, Inc. Fraud Investigation with SBS Law - StreetInsider; está -29% debajo de su máximo de 6 meses; el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- AMZN: alerta alta (noticia): fraude / irregularidades contables: Former Amazon Employee Pleads Guilty to $24M Invoice Fraud Scheme - edhat; alerta media (contable): créditos por ventas crecen 45 pp más que las ventas
- BABA: está -26% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -16% en el último mes
- BBAR: está -52% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -11% en el último mes
- BMA: está -37% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- BYMA: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- CEPU: está -23% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- COME: está -24% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- CRES: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- EDN: está -45% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- EWZ: está -25% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- FCX: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -9% en el último mes
- GGAL: está -42% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- GOOGL: está -20% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (noticia): rebaja de analistas: Microsoft Is Under Attack From Alphabet And Anthropic (Rating Downgrade) - Seeking Alpha
- MELI: está -20% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El peso mexicano se debilita: +0.5% en 5 ruedas, +7.1% en un mes
- NVDA: está -42% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Ranking Member Maxine Waters Demands SEC Probe into Trump’s Role in NVIDIA CEO’s Reinstatement, Board Governance Failures, and Potential Securities Law Violations, Including Insider Trading - U.S. House Committee on Financial Services Democrats (.gov); alerta alta (noticia): investigación oficial: Nvidia's Jensen Huang pay slashed to $1 amid SEC investigation - InvestmentNews
- PAMP: está -21% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- PBR: está -37% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -12% en el último mes
- SUPV: está -48% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- TGNO4: está -36% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- TGSU2: está -25% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- TRAN: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.2% en el último mes
- TSLA: alerta alta (noticia): investigación oficial: Tesla avoids recall of 2.2 million vehicles after federal acceleration probe - Austin American-Statesman; está -17% debajo de su máximo de 6 meses; alerta media (noticia): demandas: Dad, son killed in Tesla crash; federal lawsuit alleges defective door releases trapped them inside - WSB-TV
- VALE: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- VALO: está -22% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- WMT: alerta alta (noticia): fraude / irregularidades contables: Six face Florida fraud charges involving fake SNAP, EBT cards at Walmart - Florida Today; alerta alta (noticia): investigación oficial: The Biz: Bad Bunny Leads Spotify Rankings; Goldenvoice, Coachella Sue Walmart; State AGs Probe LN Data Breach - Pollstar News; alerta media (pais): El peso mexicano se debilita: +0.5% en 5 ruedas, +7.1% en un mes
- YPFD: está -37% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -10% en el último mes

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 14.6 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
- CVX: “Today’s Price Has Very Little to Do With Our Capital Plans”, Says Chevron’s CEO. Oil Just Hit Its Lowest Since August (Yahoo Finance, 2026-12-12)
- CVX: Dell, Nvidia, Chevron, United, GameStop, and More Stocks That Explain Today’s Market (Yahoo Finance, 2026-12-11)
- CVX: Stock Market Today, Dec. 11: Broadcom Jumps Nearly 9% as Nasdaq Bounces, but Dow Slips (Yahoo Finance, 2026-12-11)
- GGAL: Qué proyecta el grupo financiero de Costantini para acciones de Galicia - iProfesional (iProfesional, 2026-12-10)
- GGAL: One618 proyecta el potencial de las acciones de Galicia para 2027 - Agroempresario (Agroempresario, 2026-12-11)
- GGAL: Las acciones argentinas vuelan en la Bolsa, pero el riesgo país cruza una barrera clave - Rosario3 (Rosario3, 2026-12-09)
- PAMP: Las acciones de Pampa Energia caen a mínimos de 52 semanas en 60,04 dólares - Investing.com España (Investing.com España, 2026-12-08)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +49.2% | +46.0% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +84.8% | +71.6% (SPY) | -17.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +41.7% | +83.0% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +49.2% | 22.9% | -14.5% | 2.15 | +46.0% | 1.58 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +41.0% | 21.9% | -19.6% | 1.87 | +46.0% | 1.58 |
| moderado_cedears_etf | 6m+12m / vol | +46.4% | 22.1% | -15.9% | 2.1 | +46.0% | 1.58 |
| moderado_cedears_etf | actual, top 5 | +61.5% | 20.2% | -12.3% | 3.05 | +71.6% | 2.14 |
| moderado_cedears_etf | actual, sin filtros | +46.2% | 24.4% | -14.4% | 1.89 | +46.0% | 1.58 |
| riesgoso_cedears | actual (12m) | +84.8% | 45.4% | -17.9% | 1.87 | +71.6% | 2.14 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.0% | 39.2% | -20.4% | 1.3 | +71.6% | 2.14 |
| riesgoso_cedears | 6m+12m / vol | +70.8% | 34.1% | -14.5% | 2.08 | +71.6% | 2.14 |
| riesgoso_cedears | actual, top 5 | +80.3% | 44.4% | -14.4% | 1.81 | +71.6% | 2.14 |
| riesgoso_cedears | actual, sin filtros | +85.9% | 45.7% | -16.9% | 1.88 | +71.6% | 2.14 |
| riesgoso_acciones_arg | actual (12m) | +41.7% | 63.1% | -50.7% | 0.66 | +83.0% | 1.33 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +27.7% | 51.6% | -58.2% | 0.54 | +83.0% | 1.33 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +83.0% | 1.33 |
| riesgoso_acciones_arg | actual, top 5 | +49.9% | 55.9% | -52.9% | 0.89 | +83.0% | 1.33 |
| riesgoso_acciones_arg | actual, sin filtros | +43.2% | 57.5% | -51.6% | 0.75 | +83.0% | 1.33 |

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
- calendario_balances: ok (nasdaq, 116 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: fallaron 13: XLK, XLV, XLI, XLU, XLP, XLY, XLB, GLD
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 32 con noticias)
- alertas: ok (8 altas, 33 medias, 15 bajas)
- bcra_badlar_serie: ok
