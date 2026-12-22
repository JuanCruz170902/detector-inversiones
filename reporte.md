# Detector de oportunidades — 2026-12-22

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 1.5
- TNA plazo fijo prom. (%): 21.02
- Dólar oficial: 1655.0
- Dólar MEP: 1672.6
- Dólar CCL: 1762.4
- Riesgo país (pb): 785.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 2.51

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

- AL30: TIR 13.99% · duration 1.62 · paridad 82.4% · precio USD 52.73
- AL29: TIR 11.64% · duration 1.21 · paridad 88.6% · precio USD 53.19
- GD30: TIR 11.29% · duration 1.65 · paridad 85.7% · precio USD 54.84
- AE38: TIR 13.81% · duration 4.06 · paridad 71.8% · precio USD 71.75
- AL35: TIR 13.13% · duration 5.03 · paridad 68.8% · precio USD 68.83
- AL41: TIR 12.56% · duration 5.32 · paridad 65.4% · precio USD 65.4
- GD35: TIR 12.04% · duration 5.08 · paridad 72.3% · precio USD 72.26
- GD38: TIR 11.82% · duration 4.22 · paridad 77.2% · precio USD 77.19
- GD41: TIR 11.73% · duration 5.43 · paridad 68.0% · precio USD 68.05
- GD46: TIR 11.03% · duration 5.83 · paridad 70.3% · precio USD 63.89
- GD29: TIR 10.0% · duration 1.22 · paridad 90.3% · precio USD 54.16

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 0.85% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.55% mensual vs 2.51% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 785 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 55536 VN | $ 59.951 | $ 48 |
| liquidez | CAUCION/FCI MM |  | $ 90.001 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 408.325 sobre $ 400.000 aportados (+2.08%); mismos aportes en MEP: $ 393.199.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 0.85% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.55% mensual vs 2.51% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 785 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 41652 VN | $ 44.963 | $ 36 |
| hard_dollar | AL30 | 34 VN | $ 29.947 | $ 24 |
| cedears_etf | SPY | 1 acciones | $ 21.380 | $ 17 |
| cedears_etf | EEM | 1 acciones | $ 19.810 | $ 16 |
| liquidez | CAUCION/FCI MM |  | $ 33.807 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 407.611 sobre $ 400.000 aportados (+1.90%); mismos aportes en MEP: $ 393.199.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 0.85% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.55% mensual vs 2.51% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 785 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | AMZN | 6 acciones | $ 19.635 | $ 16 |
| cedears | SPY | 1 acciones | $ 21.380 | $ 17 |
| cedears | WMT | 1 acciones | $ 12.060 | $ 10 |
| acciones_arg | GGAL | 3 acciones | $ 16.770 | $ 13 |
| acciones_arg | PAMP | 3 acciones | $ 15.285 | $ 12 |
| acciones_arg | VALO | 36 acciones | $ 19.512 | $ 16 |
| liquidez | CAUCION/FCI MM |  | $ 45.274 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 401.009 sobre $ 400.000 aportados (+0.25%); mismos aportes en MEP: $ 393.199.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | rebote: Recuperación en curso desde 1.347,7 hacia la zona de 1.530,7 USD (2026-12-21) | en la propuesta del perfil riesgoso (GGAL, PAMP, VALO) | sí |
| Merval pesos | rebote: Frenó en 77.027 y recuperación en curso (2026-12-21) | en la propuesta del perfil riesgoso (GGAL, PAMP, VALO) | sí |
| S&P 500 | cautela: Podría subir hasta 7.300-7.600, pero desde ahí espera que retome la baja hacia 7.000-6.880 o menos (2026-12-21) | en la propuesta (SPY); momentum 12m +24% | **no** |
| Nasdaq 100 | cautela: Fuerte avance semanal, pero enfrenta una resistencia importante en 28.000-29.000 (2026-12-21) | apto pero no propuesto; momentum 12m +26% | **no** |
| Bonos soberanos | alcista: Seguidilla de buenas noticias locales; riesgo país bajó a 816 bps (2026-12-18) | en la propuesta moderada (AL30, TIR 13.99%) | sí |

## Alertas

- [ALTA] MSFT · investigación oficial: Key facts: Microsoft faces Italy probe; Q1 revenue up 19%; Citi cuts target to $650 - TradingView
- [ALTA] GOOGL · investigación oficial: Key facts: Google faces Italy probe; Alphabet named in AI suit; Cloud revenue up 103% - TradingView
- [ALTA] GOOGL · investigación oficial: Weekly Recap: Alphabet launched Gemini Titanium and Google's AI content use faces EU probe - TradingView
- [ALTA] NVDA · investigación oficial: House passes bill to curb AI chip smuggling amid Nvidia probe - NBC News
- [ALTA] NVDA · investigación oficial: Singapore Expands Megaspeed Probe in Nvidia Chip Smuggling Case - Law Commentary
- [ALTA] NVDA · investigación oficial: Singapore launches new probe into Megaspeed, company at center of Nvidia scandal - NBC News
- [ALTA] NVDA · investigación oficial: Nvidia Sits Nearly 50% Below Peak as Huang Probe Lingers - shattered.io
- [ALTA] META · investigación oficial: How UK WhatsApp AI Probe Will Impact Meta (META) Investors - Simply Wall St
- [ALTA] META · investigación oficial: What Does Meta (META) Face From A New UK WhatsApp AI Probe? - Yahoo Finance
- [MEDIA] AAPL · demandas: Amazon class action lawsuit claims Apple deal inflated iPad buy box prices - Top Class Actions
- [MEDIA] AMZN · demandas: Amazon class action lawsuit claims Apple deal inflated iPad buy box prices - Top Class Actions
- [MEDIA] META · demandas: Meta Platforms (META) Faces California Scam Ad Lawsuit That a Judge Let Proceed - Simply Wall St
- [MEDIA] TSLA · demandas: Lawsuit accuses Tesla of marketing, tech failures surrounding autopilot features in a deadly 2025 Monmouth crash - WQAD
- [MEDIA] AAPL · demandas: Samsung Seeks Global Agency To Boost Mobile Reputation Amid Apple Lawsuit - Provoke Media
- [MEDIA] AAPL · demandas: Apple lawsuit: How to claim part of $250m iPhone 16 settlement - The Independent
- [MEDIA] NVDA · aranceles / sanciones: US Senate passes chip export controls amid Nvidia scandal - Al Jazeera
- [MEDIA] TSLA · demandas: Tesla owner was decapitated in ‘Autopilot’ crash with semitruck, widow’s lawsuit says - NBC News
- [MEDIA] TSLA · demandas: Tesla sued over doctor’s death in ‘Autopilot’ crash with crossing semi - Electrek
- [MEDIA] TSLA · demandas: Dad and 14-Year-Old Son Died in Fiery Crash After Tesla Doors Wouldn’t Open, Lawsuit Alleges - People.com
- [MEDIA] TSLA · demandas: Tesla doors trapped father, son in deadly fire, lawsuit says - AL.com
- [MEDIA] TSLA · demandas: Tesla faces wrongful death lawsuit after father and son were trapped in car fire: “Why couldn’t they get out?” - The Mary Sue
- [MEDIA] WMT · demandas: Walmart Mainstays Humidifier Lawsuit Claims Defective Heating Components Caused House Fire - AboutLawsuits.com
- [MEDIA] BABA · rebaja de analistas: Alibaba's Moat Rating Downgrade Reflects Market Share Erosion - Morningstar
- [MEDIA] MSFT · demandas: CPI | Slack Challenges Microsoft’s Defense in UK Antitrust Lawsuit - PYMNTS.com
- [MEDIA] MSFT · demandas: Sony avoided a lawsuit over tariffs in the US — Microsoft as well - WN Hub

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +20% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: WMT, KO.
- **sector en crecimiento** · Sector tecnología: +10% en 3 meses (mediana), 6/8 papeles en tendencia alcista. Mejores: TSLA, AMZN.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+20%) frente a -7% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector bancos: acelera en el último mes (+7%) frente a -11% en 3 meses. Puede ser el comienzo de una tendencia.
- **mercado en crecimiento** · EE.UU. (S&P 500): +7% en 3 meses y en tendencia alcista (medido en pesos, vía SPY).
- **mercado en crecimiento** · EE.UU. tecnología (Nasdaq 100): +6% en 3 meses y en tendencia alcista (medido en pesos, vía QQQ).
- **corrección en tendencia** · XLF corrige (RSI 39) pero sigue sobre su media de 200 ruedas y sube +19% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · KO corrige (RSI 33) pero sigue sobre su media de 200 ruedas y sube +54% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 33) pero sigue sobre su media de 200 ruedas y sube +47% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JPM corrige (RSI 34) pero sigue sobre su media de 200 ruedas y sube +13% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · WMT corrige (RSI 35) pero sigue sobre su media de 200 ruedas y sube +23% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · CVX corrige (RSI 39) pero sigue sobre su media de 200 ruedas y sube +56% en 12 meses: posible punto de entrada.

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
- GOOGL: alerta alta (noticia): investigación oficial: Key facts: Google faces Italy probe; Alphabet named in AI suit; Cloud revenue up 103% - TradingView; alerta alta (noticia): investigación oficial: Weekly Recap: Alphabet launched Gemini Titanium and Google's AI content use faces EU probe - TradingView; debajo de su media de 200 ruedas (tendencia bajista)
- META: alerta alta (noticia): investigación oficial: How UK WhatsApp AI Probe Will Impact Meta (META) Investors - Simply Wall St; alerta alta (noticia): investigación oficial: What Does Meta (META) Face From A New UK WhatsApp AI Probe? - Yahoo Finance; alerta media (noticia): demandas: Meta Platforms (META) Faces California Scam Ad Lawsuit That a Judge Let Proceed - Simply Wall St
- MSFT: alerta alta (noticia): investigación oficial: Key facts: Microsoft faces Italy probe; Q1 revenue up 19%; Citi cuts target to $650 - TradingView; está -13% debajo de su máximo de 6 meses; alerta media (noticia): demandas: CPI | Slack Challenges Microsoft’s Defense in UK Antitrust Lawsuit - PYMNTS.com
- NVDA: está -35% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: House passes bill to curb AI chip smuggling amid Nvidia probe - NBC News; alerta alta (noticia): investigación oficial: Singapore Expands Megaspeed Probe in Nvidia Chip Smuggling Case - Law Commentary
- PBR: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -41% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -27% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- VALE: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- YPFD: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 21.7 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
| VALO () | –  | – | – | – | – |
| WMT (Walmart Inc.) | 2026-10-31 10-Q | 2.8% | 21% | 47.1 | – |
- AMZN: Customer Paradigm Shares Insights on AWS' $1B AI Investment in DesignRush Feature (Yahoo Finance, 2026-12-22)
- AMZN: Nvidia, Amazon and Anthropic Are All Hiring Their Own Energy Traders Now (Yahoo Finance, 2026-12-22)
- AMZN: Amazon's and Alphabet’s Anthropic Stakes Are Up 67% Since Its IPO. Here’s What That Means for Their Stocks. (Yahoo Finance, 2026-12-22)
- PAMP: La apuesta de Mindlin por Pampa Energía: más acciones y un nuevo negocio que podría representar un tercio del EBIDTA - Bloomberg Línea (Bloomberg Línea, 2026-12-18)
- PAMP: Precio de acciones, noticias, cotización e historial de Pampa Energia SA (9PAA.DU) - Yahoo (Yahoo, 2026-12-21)
- VALO: Asesoramos a VALO en la emisión de ONs por US$29.963.651 - Bruchou & Funes de Rioja (Bruchou & Funes de Rioja, 2026-12-18)
- WMT: AXIL Brands Expands Walmart Distribution of MX LT Passive, MX LT Pro, and GS All-in-One Ear Buds to Approximately 424 Additional Stores (Yahoo Finance, 2026-12-22)
- WMT: Best Buy vs. Walmart: Which Retail Stock Has Greater Upside Potential? (Yahoo Finance, 2026-12-22)
- WMT: The Zacks Analyst Blog Highlights NVIDIA, Walmart, Merck, Precipio and SOAR AI (Yahoo Finance, 2026-12-22)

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
- alertas: ok (9 altas, 29 medias, 10 bajas)
- bcra_badlar_serie: ok
