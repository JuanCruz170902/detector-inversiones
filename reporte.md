# Detector de oportunidades — 2026-12-11

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.75
- Dólar oficial: 1655.0
- Dólar MEP: 1659.1
- Dólar CCL: 1756.3
- Riesgo país (pb): 923.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 5.36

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

- AL30: TIR 15.86% · duration 1.63 · paridad 79.9% · precio USD 51.14
- GD30: TIR 13.56% · duration 1.66 · paridad 82.6% · precio USD 52.85
- AL29: TIR 13.19% · duration 1.23 · paridad 86.9% · precio USD 52.12
- GD29: TIR 11.53% · duration 1.24 · paridad 88.5% · precio USD 53.08
- AE38: TIR 15.58% · duration 3.95 · paridad 67.2% · precio USD 67.17
- AL35: TIR 14.67% · duration 4.99 · paridad 64.0% · precio USD 64.05
- AL41: TIR 14.24% · duration 5.15 · paridad 60.3% · precio USD 60.27
- GD35: TIR 13.19% · duration 5.06 · paridad 68.4% · precio USD 68.37
- GD38: TIR 13.04% · duration 4.15 · paridad 73.5% · precio USD 73.52
- GD41: TIR 12.71% · duration 5.34 · paridad 64.7% · precio USD 64.71
- GD46: TIR 11.88% · duration 5.69 · paridad 67.0% · precio USD 60.95

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.96% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.87% mensual vs 5.36% del último mes → cobertura barata.
- Brecha MEP/oficial 0.2%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 45171 VN | $ 59.951 | $ 48 |
| dollar_linked | D29E7 | 27 VN | $ 43.718 | $ 35 |
| cer | TZXY7 | 23102 VN | $ 29.975 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 16.249 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 404.372 sobre $ 400.000 aportados (+1.09%); mismos aportes en MEP: $ 390.025.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.96% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.87% mensual vs 5.36% del último mes → cobertura barata.
- Brecha MEP/oficial 0.2%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 33878 VN | $ 44.963 | $ 36 |
| hard_dollar | AL30 | 35 VN | $ 29.680 | $ 24 |
| cedears_etf | EEM | 1 acciones | $ 20.050 | $ 16 |
| cedears_etf | SPY | 1 acciones | $ 20.650 | $ 17 |
| liquidez | CAUCION/FCI MM |  | $ 34.565 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 401.140 sobre $ 400.000 aportados (+0.29%); mismos aportes en MEP: $ 390.025.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.96% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.87% mensual vs 5.36% del último mes → cobertura barata.
- Brecha MEP/oficial 0.2%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 22.150 | $ 18 |
| cedears | EEM | 1 acciones | $ 20.050 | $ 16 |
| cedears | SPY | 1 acciones | $ 20.650 | $ 17 |
| tasa_fija | T31Y7 | 16939 VN | $ 22.481 | $ 18 |
| acciones_arg | VALO | 38 acciones | $ 19.608 | $ 16 |
| acciones_arg | GGAL | 4 acciones | $ 19.730 | $ 16 |
| liquidez | CAUCION/FCI MM |  | $ 25.231 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 386.776 sobre $ 400.000 aportados (-3.31%); mismos aportes en MEP: $ 390.025.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Bonos soberanos | alcista: Ve divergencia entre el riesgo país y la fortaleza macro; la mejora política refuerza la tesis (2026-12-04) | en la propuesta moderada (AL30, TIR 15.86%) | sí |
| Merval USD (CCL) | alcista: Precios de activos argentinos rezagados frente a la macro, con oficialismo competitivo para 2027 (2026-12-04) | alertas de país: El dólar oficial subió 5.4% en el último mes | **no** |

## Alertas

- [ALTA] AAPL · investigación oficial: Apple Shares Probe Support as Signals Stay Cautious - TradingPedia
- [ALTA] NVDA · investigación oficial: Nvidia Stock Faces Export Probe And AI Project Funding Risks - Yahoo Finance
- [ALTA] NVDA · investigación oficial: Lutnick And Blanche Defend Nvidia Probe Amid China Smuggling Revelations - Newsweek
- [ALTA] NVDA · investigación oficial: Nvidia's Jensen Huang pay slashed to $1 amid SEC investigation - InvestmentNews
- [ALTA] NVDA · Salida o reemplazo del CEO según el 8-K: «Chief Executive Officer Compensation Jen-Hsun Huang, the Company&#8217;s President and Chief Executive Officer, resigned on November 11, 2026 due to his violati…» (8-K ítem 5.02)
- [ALTA] AMZN · fraude / irregularidades contables: Former Amazon Employee Pleads Guilty to $24M Invoice Fraud Scheme - edhat
- [ALTA] META · investigación oficial: UK CMA launches antitrust probe into Meta blocking rival AI agents on WhatsApp - MLQ.ai
- [ALTA] TSLA · investigación oficial: Tesla avoids recall of 2.2 million vehicles after federal acceleration probe - Austin American-Statesman
- [ALTA] AMD · fraude / irregularidades contables: AMD Investors Have Opportunity to Join Advanced Micro Devices, Inc. Fraud Investigation with SBS Law - StreetInsider
- [ALTA] WMT · fraude / irregularidades contables: Six face Florida fraud charges involving fake SNAP, EBT cards at Walmart - Florida Today
- [ALTA] WMT · investigación oficial: The Biz: Bad Bunny Leads Spotify Rankings; Goldenvoice, Coachella Sue Walmart; State AGs Probe LN Data Breach - Pollstar News
- [ALTA] MSFT · investigación oficial: Dutch Organizations Petition Dutch Gov’t to Probe Microsoft’s Work with Israel - Democracy Now!
- [ALTA] WMT · fraude / irregularidades contables: Uthmeier announces charges against 6 in Walmart, Sam’s Club EBT fraud scheme - Florida’s Voice
- [ALTA] WMT · fraude / irregularidades contables: Florida AG: 6 charged in fraud scheme involving fake EBT cards at Walmart - WFLA
- [MEDIA] GLOBAL · VIX en 26.2: volatilidad alta (más de 25) (afecta: renta variable)
- [MEDIA] GLOBAL · VIX subió 42% en 5 ruedas (afecta: renta variable)
- [MEDIA] MX · El peso mexicano se debilita: +0.8% en 5 ruedas, +6.0% en un mes (afecta: EWW, MELI, WMT)
- [MEDIA] AR · El dólar oficial subió 5.4% en el último mes (afecta: AE38, AL29, AL30, AL35, AL41, ALUA, BBAR, BMA, BYMA, CEPU, COME, CRES, EDN, GD30, GD46, GGAL, LOMA, MELI, MIRG, PAMP, SUPV, TGNO4, TGSU2, TRAN, TXAR, VALO, YPFD)
- [MEDIA] petroleo · El sector petróleo cae hoy -3.1% mediana (5 papeles; el peor CVX -3.8%) (afecta: CVX, PBR, XLE, XOM, YPFD)
- [MEDIA] AAPL · demandas: Apple iPhone lawsuit claim deadline: eligibility, settlement and payouts - Beinsure
- [MEDIA] META · regulación / multas: Why Is Meta Platforms (META) Under UK Antitrust Scrutiny Over AI Assistants? - Simply Wall St
- [MEDIA] TSLA · demandas: Tesla Settles Dry-Electrode Battery Lawsuit With Matthews International - BASENOR
- [MEDIA] TSLA · demandas: Tesla Model X Sudden Acceleration Lawsuit Alleges Vehicle Defects Caused Serious Crash Injuries - AboutLawsuits.com
- [MEDIA] AMD · rebaja de analistas: Advanced Micro Devices (NASDAQ:AMD) Shares Down 6.9% on Analyst Downgrade - MarketBeat
- [MEDIA] KO · rebaja de analistas: FTSE 100 movers: Coca-Cola HBC surges; Experian hit by downgrade - London South East

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +22% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: KO.
- **corrección en tendencia** · JPM corrige (RSI 37) pero sigue sobre su media de 200 ruedas y sube +13% en 12 meses: posible punto de entrada.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | +3.3% | +22.4% | 2/2 | WMT, KO |
| petróleo | +1.2% | +3.9% | 3/5 | XOM, CVX, XLE |
| tecnología | +2.8% | +1.8% | 6/8 | AAPL, META, TSLA |
| minería | -5.8% | -16.9% | 2/4 | NEM, BHP, FCX |
| energía argentina | +3.9% | -17.6% | 0/7 | TRAN, CEPU, TGNO4 |
| materiales | -7.7% | -21.5% | 1/3 | BHP, FCX, VALE |
| bancos | -3.3% | -22.1% | 2/7 | XLF, VALO, JPM |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | +0.2% | +0.5% | +17.7% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | +1.9% | -3.7% | +17.7% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | -0.2% | -6.4% | +18.4% | alcista |
| Emergentes (EEM) | +2.6% | -9.8% | +20.0% | alcista |
| Brasil (EWZ) | -0.3% | -13.9% | +3.2% | bajista |
| Argentina (acciones, en pesos) (Merval*) | -0.8% | -16.2% | -21.3% | bajista |

### Papeles a revisar (semáforo rojo)

- AAPL: alerta alta (noticia): investigación oficial: Apple Shares Probe Support as Signals Stay Cautious - TradingPedia; alerta media (noticia): demandas: Apple iPhone lawsuit claim deadline: eligibility, settlement and payouts - Beinsure
- AMD: alerta alta (noticia): fraude / irregularidades contables: AMD Investors Have Opportunity to Join Advanced Micro Devices, Inc. Fraud Investigation with SBS Law - StreetInsider; está -32% debajo de su máximo de 6 meses; el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- AMZN: alerta alta (noticia): fraude / irregularidades contables: Former Amazon Employee Pleads Guilty to $24M Invoice Fraud Scheme - edhat; alerta media (noticia): demandas: Amazon return policy settlement claims still accepted as parties seek deadline extension - Top Class Actions; alerta media (contable): créditos por ventas crecen 45 pp más que las ventas
- BABA: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -17% en el último mes
- BBAR: está -53% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -13% en el último mes
- BMA: está -38% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.4% en el último mes
- BYMA: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.4% en el último mes
- CEPU: está -23% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.4% en el último mes
- COME: está -24% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.4% en el último mes
- CRES: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.4% en el último mes
- EDN: está -47% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.4% en el último mes
- EWZ: está -25% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- FCX: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- GGAL: está -43% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.4% en el último mes
- MELI: está -22% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El peso mexicano se debilita: +0.8% en 5 ruedas, +6.0% en un mes
- META: alerta alta (noticia): investigación oficial: UK CMA launches antitrust probe into Meta blocking rival AI agents on WhatsApp - MLQ.ai; alerta media (noticia): regulación / multas: Why Is Meta Platforms (META) Under UK Antitrust Scrutiny Over AI Assistants? - Simply Wall St; alerta media (evento): Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- MSFT: alerta alta (noticia): investigación oficial: Dutch Organizations Petition Dutch Gov’t to Probe Microsoft’s Work with Israel - Democracy Now!; está -17% debajo de su máximo de 6 meses; bajó -13% en el último mes
- NVDA: está -43% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Nvidia Stock Faces Export Probe And AI Project Funding Risks - Yahoo Finance; alerta alta (noticia): investigación oficial: Lutnick And Blanche Defend Nvidia Probe Amid China Smuggling Revelations - Newsweek
- PAMP: está -21% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.4% en el último mes
- PBR: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -10% en el último mes
- SUPV: está -49% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.4% en el último mes
- TGNO4: está -37% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.4% en el último mes
- TGSU2: está -26% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.4% en el último mes
- TRAN: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): El dólar oficial subió 5.4% en el último mes
- TSLA: alerta alta (noticia): investigación oficial: Tesla avoids recall of 2.2 million vehicles after federal acceleration probe - Austin American-Statesman; está -18% debajo de su máximo de 6 meses; alerta media (noticia): demandas: Tesla Settles Dry-Electrode Battery Lawsuit With Matthews International - BASENOR
- VALE: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -10% en el último mes
- VALO: está -23% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- WMT: alerta alta (noticia): fraude / irregularidades contables: Six face Florida fraud charges involving fake SNAP, EBT cards at Walmart - Florida Today; alerta alta (noticia): investigación oficial: The Biz: Bad Bunny Leads Spotify Rankings; Goldenvoice, Coachella Sue Walmart; State AGs Probe LN Data Breach - Pollstar News; alerta alta (noticia): fraude / irregularidades contables: Uthmeier announces charges against 6 in Walmart, Sam’s Club EBT fraud scheme - Florida’s Voice
- YPFD: está -36% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); bajó -10% en el último mes

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 14.8 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| VALO () | –  | – | – | – | – |
- CVX: Oil and gas industry reaps $1 trillion windfall from Iran war, Wood Mackenzie says (Yahoo Finance, 2026-12-10)
- CVX: Update: Market Chatter: Chevron Buys Lukoil's Stake in Iraq's West Qurna 2 Oilfield (Yahoo Finance, 2026-12-11)
- CVX: Chevron and Exxon Stocks Fall as Oil Prices Sink. 2 Reasons Why. (Yahoo Finance, 2026-12-11)
- GGAL: Qué proyecta el grupo financiero de Costantini para acciones de Galicia - iProfesional (iProfesional, 2026-12-10)
- GGAL: Las acciones argentinas vuelan en la Bolsa, pero el riesgo país cruza una barrera clave - Rosario3 (Rosario3, 2026-12-09)
- VALO: Suben las acciones locales y el riesgo país gira hacia la baja mientras el mercado espera a la Fed - Diario Neuquino (Diario Neuquino, 2026-12-09)
- VALO: Stabaek U19 vs HJK Helsinki U19 (2-3): Triunfo de HJK Helsinki U19 - 懂球帝 (懂球帝, 2026-12-09)
- VALO: Las acciones de Cigna (CI) podrían estar por debajo de su valor razonable debido al escrutinio sobre los precios de las PBM - Simply Wall St (Simply Wall St, 2026-12-11)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +48.3% | +45.6% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +86.3% | +71.3% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +41.7% | +82.3% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +48.3% | 23.1% | -14.5% | 2.09 | +45.6% | 1.57 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +40.8% | 21.9% | -19.6% | 1.86 | +45.6% | 1.57 |
| moderado_cedears_etf | 6m+12m / vol | +46.1% | 22.2% | -15.9% | 2.08 | +45.6% | 1.57 |
| moderado_cedears_etf | actual, top 5 | +60.9% | 20.3% | -12.3% | 3.0 | +71.3% | 2.13 |
| moderado_cedears_etf | actual, sin filtros | +45.4% | 24.6% | -14.4% | 1.84 | +45.6% | 1.57 |
| riesgoso_cedears | actual (12m) | +86.3% | 45.2% | -16.9% | 1.91 | +71.3% | 2.13 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.0% | 39.2% | -20.4% | 1.3 | +71.3% | 2.13 |
| riesgoso_cedears | 6m+12m / vol | +70.7% | 34.1% | -14.5% | 2.07 | +71.3% | 2.13 |
| riesgoso_cedears | actual, top 5 | +81.7% | 44.3% | -14.4% | 1.84 | +71.3% | 2.13 |
| riesgoso_cedears | actual, sin filtros | +85.9% | 45.7% | -16.9% | 1.88 | +71.3% | 2.13 |
| riesgoso_acciones_arg | actual (12m) | +41.7% | 63.1% | -50.7% | 0.66 | +82.3% | 1.32 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.3% | 51.6% | -58.2% | 0.51 | +82.3% | 1.32 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +82.3% | 1.32 |
| riesgoso_acciones_arg | actual, top 5 | +49.9% | 55.9% | -52.9% | 0.89 | +82.3% | 1.32 |
| riesgoso_acciones_arg | actual, sin filtros | +43.2% | 57.5% | -51.6% | 0.75 | +82.3% | 1.32 |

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
- calendario_balances: ok (nasdaq, 120 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: fallaron 13: XLK, XLV, XLI, XLU, XLP, XLY, XLB, GLD
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 31 con noticias)
- alertas: ok (14 altas, 33 medias, 14 bajas)
- bcra_badlar_serie: ok
