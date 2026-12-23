# Detector de oportunidades — 2026-12-23

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 1.5
- TNA plazo fijo prom. (%): 21.02
- Dólar oficial: 1655.0
- Dólar MEP: 1672.6
- Dólar CCL: 1762.4
- Riesgo país (pb): 785.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 2.4

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| S29E7 | 27.97% | X29E7 | 28.03% | 0.0% |
| S16F7 | 27.68% | X29E7 | 28.03% | -0.02% |
| S26F7 | 27.84% | X29E7 | 28.03% | -0.01% |
| T30A7 | 29.34% | TZXA7 | 5.9% | 1.68% |
| T31Y7 | 29.45% | TZXY7 | 5.8% | 1.7% |
| T30J7 | 30.68% | TZXY7 | 5.8% | 1.78% |

## Soberanos en dólares

- AL30: TIR 13.52% · duration 1.62 · paridad 83.0% · precio USD 53.1
- GD30: TIR 11.34% · duration 1.65 · paridad 85.6% · precio USD 54.81
- AL29: TIR 10.32% · duration 1.22 · paridad 90.0% · precio USD 53.98
- GD29: TIR 9.46% · duration 1.22 · paridad 90.8% · precio USD 54.5
- AE38: TIR 13.83% · duration 4.05 · paridad 71.7% · precio USD 71.73
- AL35: TIR 13.08% · duration 5.03 · paridad 69.0% · precio USD 68.99
- AL41: TIR 12.69% · duration 5.3 · paridad 65.0% · precio USD 65.0
- GD35: TIR 12.1% · duration 5.07 · paridad 72.1% · precio USD 72.1
- GD38: TIR 12.05% · duration 4.19 · paridad 76.5% · precio USD 76.55
- GD41: TIR 11.73% · duration 5.42 · paridad 68.0% · precio USD 68.05
- GD46: TIR 11.09% · duration 5.82 · paridad 70.1% · precio USD 63.71

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 0.85% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.62% mensual vs 2.40% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 785 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 55536 VN | $ 59.951 | $ 48 |
| dollar_linked | D29E7 | 27 VN | $ 43.618 | $ 35 |
| liquidez | CAUCION/FCI MM |  | $ 46.348 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 405.777 sobre $ 400.000 aportados (+1.44%); mismos aportes en MEP: $ 393.199.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 0.85% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.62% mensual vs 2.40% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 785 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 41652 VN | $ 44.963 | $ 36 |
| cedears_etf | SPY | 2 acciones | $ 42.600 | $ 34 |
| hard_dollar | AL30 | 33 VN | $ 29.162 | $ 23 |
| liquidez | CAUCION/FCI MM |  | $ 33.181 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 406.736 sobre $ 400.000 aportados (+1.68%); mismos aportes en MEP: $ 393.199.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 0.85% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.62% mensual vs 2.40% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 785 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | AMZN | 6 acciones | $ 19.755 | $ 16 |
| cedears | WMT | 1 acciones | $ 11.880 | $ 10 |
| cedears | SPY | 1 acciones | $ 21.300 | $ 17 |
| acciones_arg | GGAL | 3 acciones | $ 17.055 | $ 14 |
| acciones_arg | TRAN | 6 acciones | $ 18.135 | $ 15 |
| acciones_arg | PAMP | 3 acciones | $ 15.390 | $ 12 |
| liquidez | CAUCION/FCI MM |  | $ 46.402 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 397.378 sobre $ 400.000 aportados (-0.66%); mismos aportes en MEP: $ 393.199.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | rebote: Recuperación en curso desde 1.347,7 hacia la zona de 1.530,7 USD (2026-12-21) | en la propuesta del perfil riesgoso (GGAL, PAMP, TRAN) | sí |
| Merval pesos | rebote: Frenó en 77.027 y recuperación en curso (2026-12-21) | en la propuesta del perfil riesgoso (GGAL, PAMP, TRAN) | sí |
| S&P 500 | cautela: Podría subir hasta 7.300-7.600, pero desde ahí espera que retome la baja hacia 7.000-6.880 o menos (2026-12-21) | en la propuesta (SPY); momentum 12m +23% | **no** |
| Nasdaq 100 | cautela: Fuerte avance semanal, pero enfrenta una resistencia importante en 28.000-29.000 (2026-12-21) | apto pero no propuesto; momentum 12m +25% | **no** |
| Bonos soberanos | alcista: Seguidilla de buenas noticias locales; riesgo país bajó a 816 bps (2026-12-18) | en la propuesta moderada (AL30, TIR 13.52%) | sí |

## Alertas

- [ALTA] MSFT · investigación oficial: Key facts: Microsoft faces Italy probe; Q1 revenue up 19%; Citi cuts target to $650 - TradingView
- [ALTA] GOOGL · investigación oficial: Key facts: Google faces Italy probe; Alphabet named in AI suit; Cloud revenue up 103% - TradingView
- [ALTA] META · investigación oficial: Meta (META) Draws New India Antitrust Probe Over Rival AI Assistants - Yahoo Finance
- [ALTA] GOOGL · investigación oficial: Weekly Recap: Alphabet launched Gemini Titanium and Google's AI content use faces EU probe - TradingView
- [ALTA] NVDA · investigación oficial: Singapore launches new probe into Megaspeed, company at center of Nvidia scandal - NBC News
- [ALTA] YPFD · investigación oficial: Robo a la YPF de Tres Puentes: declararon los imputados y negaron su participación - La Unión Digital
- [ALTA] META · investigación oficial: How UK WhatsApp AI Probe Will Impact Meta (META) Investors - Simply Wall St
- [MEDIA] TSLA · demandas: Illinois doctor, 44, decapitated after his Tesla on Autopilot didn’t stop for a semi truck, family’s lawsuit alleges
- [MEDIA] AAPL · demandas: New Apple Lawsuit Combats Counterfeit Products At Home And Abroad - Legal 500
- [MEDIA] AMZN · demandas: Amazon class action lawsuit claims Apple deal inflated iPad buy box prices - Top Class Actions
- [MEDIA] NVDA · rebaja de analistas: S&P 500, Nasdaq end lower on chip-export curbs, Nvidia downgrade - Reuters
- [MEDIA] NVDA · rebaja de analistas: Nvidia’s credit downgrade tightens financing risks for neoclouds: analysis - Investing.com
- [MEDIA] META · demandas: Meta Platforms (META) Faces California Scam Ad Lawsuit That a Judge Let Proceed - Simply Wall St
- [MEDIA] TSLA · demandas: Family of Peoria doctor killed in 2025 crash adds Tesla to lawsuit - WCBU Peoria
- [MEDIA] TSLA · demandas: Tesla sued by widow of Illinois doctor decapitated in ‘Autopilot' crash - NBC 5 Chicago
- [MEDIA] TSLA · demandas: Lawsuit accuses Tesla of marketing, tech failures surrounding autopilot features in a deadly 2025 Monmouth crash - WQAD
- [MEDIA] TSLA · demandas: Doctor decapitated in Tesla crash while allegedly on autopilot, lawsuit says - Global News
- [MEDIA] TSLA · demandas: Tesla sued after Illinois doctor decapitated in ‘Autopilot’ crash - FOX 32 Chicago
- [MEDIA] JNJ · demandas: Texas Appeals Court Upholds Dismissal of Johnson & Johnson and Kenvue Inc. From Tylenol Autism Lawsuit - Law Commentary
- [MEDIA] BABA · demandas: A lawsuit alleges Alibaba understated export-co... - Pluang
- [MEDIA] AAPL · demandas: Samsung Seeks Global Agency To Boost Mobile Reputation Amid Apple Lawsuit - Provoke Media
- [MEDIA] AAPL · demandas: Apple lawsuit: How to claim part of $250m iPhone 16 settlement - The Independent
- [MEDIA] TSLA · demandas: Tesla owner was decapitated in ‘Autopilot’ crash with semitruck, widow’s lawsuit says - NBC News
- [MEDIA] WMT · demandas: Walmart Mainstays Humidifier Lawsuit Claims Defective Heating Components Caused House Fire - AboutLawsuits.com
- [MEDIA] BABA · rebaja de analistas: Alibaba's Moat Rating Downgrade Reflects Market Share Erosion - Morningstar

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +20% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: WMT, KO.
- **sector en crecimiento** · Sector tecnología: +7% en 3 meses (mediana), 6/8 papeles en tendencia alcista. Mejores: AMZN, TSLA.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+24%) frente a -7% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector bancos: acelera en el último mes (+16%) frente a -13% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector minería: acelera en el último mes (+6%) frente a -14% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector materiales: acelera en el último mes (+5%) frente a -21% en 3 meses. Puede ser el comienzo de una tendencia.
- **mercado en crecimiento** · EE.UU. (S&P 500): +5% en 3 meses y en tendencia alcista (medido en pesos, vía SPY).
- **corrección en tendencia** · KO corrige (RSI 38) pero sigue sobre su media de 200 ruedas y sube +53% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 36) pero sigue sobre su media de 200 ruedas y sube +46% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JPM corrige (RSI 34) pero sigue sobre su media de 200 ruedas y sube +18% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · WMT corrige (RSI 40) pero sigue sobre su media de 200 ruedas y sube +24% en 12 meses: posible punto de entrada.
- **nuevo en el top** · V entró hoy entre los mejores del ranking de momentum del detector.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | -2.9% | +20.2% | 2/2 | WMT, KO |
| tecnología | +2.1% | +6.6% | 6/8 | AMZN, META, TSLA |
| petróleo | +2.0% | +5.0% | 3/5 | CVX, XOM, XLE |
| energía argentina | +23.7% | -6.9% | 2/7 | TRAN, PAMP, CEPU |
| bancos | +16.3% | -12.7% | 2/7 | XLF, VALO, JPM |
| minería | +5.9% | -13.7% | 2/4 | BHP, NEM, FCX |
| materiales | +4.9% | -21.0% | 1/3 | BHP, FCX, VALE |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | +2.4% | +5.1% | +23.5% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | +4.5% | +2.7% | +25.0% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | +0.8% | +1.8% | +22.1% | alcista |
| Argentina (acciones, en pesos) (Merval*) | +19.2% | -6.9% | -17.9% | bajista |
| Emergentes (EEM) | -0.1% | -7.4% | +20.6% | bajista |
| Brasil (EWZ) | +1.9% | -13.4% | +5.8% | bajista |

### Papeles a revisar (semáforo rojo)

- BABA: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (noticia): demandas: A lawsuit alleges Alibaba understated export-co... - Pluang
- BBAR: está -44% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BMA: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BYMA: está -25% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CRES: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EDN: está -37% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EWZ: está -26% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- FCX: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- GGAL: está -32% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- GOOGL: alerta alta (noticia): investigación oficial: Key facts: Google faces Italy probe; Alphabet named in AI suit; Cloud revenue up 103% - TradingView; alerta alta (noticia): investigación oficial: Weekly Recap: Alphabet launched Gemini Titanium and Google's AI content use faces EU probe - TradingView; debajo de su media de 200 ruedas (tendencia bajista)
- META: alerta alta (noticia): investigación oficial: Meta (META) Draws New India Antitrust Probe Over Rival AI Assistants - Yahoo Finance; alerta alta (noticia): investigación oficial: How UK WhatsApp AI Probe Will Impact Meta (META) Investors - Simply Wall St; alerta media (noticia): demandas: Meta Platforms (META) Faces California Scam Ad Lawsuit That a Judge Let Proceed - Simply Wall St
- MSFT: alerta alta (noticia): investigación oficial: Key facts: Microsoft faces Italy probe; Q1 revenue up 19%; Citi cuts target to $650 - TradingView; está -14% debajo de su máximo de 6 meses; alerta media (noticia): demandas: CPI | Slack Challenges Microsoft’s Defense in UK Antitrust Lawsuit - PYMNTS.com
- NVDA: está -39% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Singapore launches new probe into Megaspeed, company at center of Nvidia scandal - NBC News; debajo de su media de 200 ruedas (tendencia bajista)
- PBR: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -38% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TRAN: está -22% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- VALE: está -32% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- YPFD: está -26% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Robo a la YPF de Tres Puentes: declararon los imputados y negaron su participación - La Unión Digital; debajo de su media de 200 ruedas (tendencia bajista)

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 22.0 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
| TRAN () | –  | – | – | – | – |
| WMT (Walmart Inc.) | 2026-10-31 10-Q | 2.8% | 21% | 46.9 | – |
- AMZN: X Energy (XE) Plans 960 MW Small Modular Reactor Project At Beaver Valley (Yahoo Finance, 2026-12-22)
- AMZN: AI Shopping Agents “Pose a Huge Threat” to Amazon’s Ad Windfall, per Gary Vaynerchuk. Its Instinct Deal Is the Answer (Yahoo Finance, 2026-12-22)
- AMZN: Amazon.com (AMZN), Why Is It Getting Fresh Attention Today? (Yahoo Finance, 2026-12-22)
- PAMP: Precio de acciones, noticias, cotización e historial de Pampa Energia SA (9PAA.DU) - Yahoo (Yahoo, 2026-12-21)
- TRAN: Las acciones de Tri Viet Education (CAR) se desplomaron hasta el límite mínimo durante 5 sesiones consecutivas, y los principales accionistas vendieron todas sus participaciones justo antes del fuerte descenso. - Vietnam.vn (Vietnam.vn, 2026-12-22)
- TRAN: Presidente del Parlamento insta a Lam Dong a alcanzar un crecimiento económico del 11% en 2027 - Vietnam+ (VietnamPlus) (Vietnam+ (VietnamPlus), 2026-12-20)
- TRAN: El Ministerio de Industria y Comercio anuncia los resultados de las inspecciones mineras en Dak Lak. - Vietnam.vn (Vietnam.vn, 2026-12-22)
- WMT: AMZN, COST, WMT, TGT In Focus: US Holiday Sales Clock Strongest Year Since 2022, Mastercard Data Shows (Yahoo Finance, 2026-12-22)
- WMT: Retirees Who Put $1,000 in Walmart 20 Years Ago Have Watched It Multiply. Here’s How Much (Yahoo Finance, 2026-12-22)
- WMT: Walmart makes big change to take business from Amazon (Yahoo Finance, 2026-12-22)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +48.7% | +47.1% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +85.9% | +72.8% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +45.4% | +86.9% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +48.7% | 23.0% | -14.5% | 2.12 | +47.1% | 1.63 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +41.8% | 21.8% | -19.6% | 1.92 | +47.1% | 1.63 |
| moderado_cedears_etf | 6m+12m / vol | +47.2% | 22.0% | -15.9% | 2.15 | +47.1% | 1.63 |
| moderado_cedears_etf | actual, top 5 | +62.0% | 20.1% | -12.3% | 3.09 | +72.8% | 2.19 |
| moderado_cedears_etf | actual, sin filtros | +45.8% | 24.6% | -14.4% | 1.86 | +47.1% | 1.63 |
| riesgoso_cedears | actual (12m) | +85.9% | 45.2% | -16.9% | 1.9 | +72.8% | 2.19 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.3% | 39.2% | -20.4% | 1.31 | +72.8% | 2.19 |
| riesgoso_cedears | 6m+12m / vol | +70.2% | 34.2% | -14.5% | 2.05 | +72.8% | 2.19 |
| riesgoso_cedears | actual, top 5 | +80.9% | 44.4% | -14.4% | 1.82 | +72.8% | 2.19 |
| riesgoso_cedears | actual, sin filtros | +88.2% | 45.5% | -16.9% | 1.94 | +72.8% | 2.19 |
| riesgoso_acciones_arg | actual (12m) | +45.4% | 63.2% | -50.7% | 0.72 | +86.9% | 1.4 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.5% | 51.6% | -58.2% | 0.51 | +86.9% | 1.4 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +86.9% | 1.4 |
| riesgoso_acciones_arg | actual, top 5 | +53.8% | 56.0% | -52.9% | 0.96 | +86.9% | 1.4 |
| riesgoso_acciones_arg | actual, sin filtros | +46.9% | 57.6% | -51.6% | 0.81 | +86.9% | 1.4 |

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
- sec_y_noticias: ok (30 balances, 29 con noticias)
- alertas: ok (7 altas, 33 medias, 12 bajas)
- bcra_badlar_serie: ok
