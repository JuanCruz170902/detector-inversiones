# Detector de oportunidades — 2026-12-24

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 1.5
- TNA plazo fijo prom. (%): 21.04
- Dólar oficial: 1655.0
- Dólar MEP: 1663.1
- Dólar CCL: 1751.3
- Riesgo país (pb): 792.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 2.42

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| S29E7 | 27.44% | X29E7 | 28.42% | -0.06% |
| S16F7 | 28.5% | X29E7 | 28.42% | 0.01% |
| S26F7 | 28.29% | X29E7 | 28.42% | -0.01% |
| S16A7 | 29.55% | TZXM7 | 5.69% | 1.71% |
| T30A7 | 29.75% | TZXM7 | 5.69% | 1.72% |
| T31Y7 | 29.62% | TZXY7 | 5.98% | 1.69% |
| T30J7 | 30.48% | TZXY7 | 5.98% | 1.75% |
| S31G7 | 32.86% | TZXS7 | 7.49% | 1.78% |

## Soberanos en dólares

- AL30: TIR 13.44% · duration 1.62 · paridad 83.1% · precio USD 53.18
- AL29: TIR 9.96% · duration 1.22 · paridad 90.3% · precio USD 54.21
- GD30: TIR 9.93% · duration 1.66 · paridad 87.5% · precio USD 56.0
- GD29: TIR 8.89% · duration 1.22 · paridad 91.4% · precio USD 54.86
- AE38: TIR 13.89% · duration 4.05 · paridad 71.6% · precio USD 71.6
- AL35: TIR 13.07% · duration 5.03 · paridad 69.0% · precio USD 69.04
- AL41: TIR 12.58% · duration 5.32 · paridad 65.4% · precio USD 65.37
- GD35: TIR 12.02% · duration 5.07 · paridad 72.4% · precio USD 72.39
- GD38: TIR 11.73% · duration 4.22 · paridad 77.5% · precio USD 77.5
- GD41: TIR 11.63% · duration 5.43 · paridad 68.4% · precio USD 68.43
- GD46: TIR 11.09% · duration 5.82 · paridad 70.1% · precio USD 63.75

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 0.97% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.70% mensual vs 2.42% del último mes → cobertura barata.
- Brecha MEP/oficial 0.5%.
- Riesgo país 792 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 55326 VN | $ 59.951 | $ 48 |
| dollar_linked | D29E7 | 27 VN | $ 43.767 | $ 35 |
| liquidez | CAUCION/FCI MM |  | $ 46.199 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 407.310 sobre $ 400.000 aportados (+1.83%); mismos aportes en MEP: $ 390.965.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 0.97% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.70% mensual vs 2.42% del último mes → cobertura barata.
- Brecha MEP/oficial 0.5%.
- Riesgo país 792 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 41495 VN | $ 44.964 | $ 36 |
| cedears_etf | SPY | 2 acciones | $ 43.000 | $ 34 |
| hard_dollar | AL30 | 33 VN | $ 29.139 | $ 23 |
| liquidez | CAUCION/FCI MM |  | $ 32.803 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 407.910 sobre $ 400.000 aportados (+1.98%); mismos aportes en MEP: $ 390.965.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 0.97% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.70% mensual vs 2.42% del último mes → cobertura barata.
- Brecha MEP/oficial 0.5%.
- Riesgo país 792 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | AMZN | 6 acciones | $ 19.890 | $ 16 |
| cedears | WMT | 1 acciones | $ 11.960 | $ 10 |
| cedears | SPY | 1 acciones | $ 21.500 | $ 17 |
| acciones_arg | GGAL | 3 acciones | $ 16.845 | $ 13 |
| acciones_arg | PAMP | 3 acciones | $ 15.300 | $ 12 |
| acciones_arg | TRAN | 6 acciones | $ 19.830 | $ 16 |
| liquidez | CAUCION/FCI MM |  | $ 44.591 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 399.493 sobre $ 400.000 aportados (-0.13%); mismos aportes en MEP: $ 390.965.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | rebote: Recuperación en curso desde 1.347,7 hacia la zona de 1.530,7 USD (2026-12-21) | en la propuesta del perfil riesgoso (GGAL, PAMP, TRAN) | sí |
| Merval pesos | rebote: Frenó en 77.027 y recuperación en curso (2026-12-21) | en la propuesta del perfil riesgoso (GGAL, PAMP, TRAN) | sí |
| S&P 500 | cautela: Podría subir hasta 7.300-7.600, pero desde ahí espera que retome la baja hacia 7.000-6.880 o menos (2026-12-21) | en la propuesta (SPY); momentum 12m +24% | **no** |
| Nasdaq 100 | cautela: Fuerte avance semanal, pero enfrenta una resistencia importante en 28.000-29.000 (2026-12-21) | apto pero no propuesto; momentum 12m +26% | **no** |
| Bonos soberanos | alcista: Seguidilla de buenas noticias locales; riesgo país bajó a 816 bps (2026-12-18) | en la propuesta moderada (AL30, TIR 13.44%) | sí |

## Alertas

- [ALTA] GOOGL · investigación oficial: Weekly Recap: Alphabet agrees to $1 billion FTC settlement and faces Italian AI probe - TradingView
- [ALTA] NVDA · investigación oficial: Nvidia stock closes lower after company opens probe into CEO Jensen Huang - ABC News - Breaking News, Latest News and Videos
- [ALTA] MSFT · investigación oficial: Key facts: Microsoft faces Italy probe; Q1 revenue up 19%; Citi cuts target to $650 - TradingView
- [ALTA] GOOGL · investigación oficial: Key facts: Google faces Italy probe; Alphabet named in AI suit; Cloud revenue up 103% - TradingView
- [ALTA] META · investigación oficial: Meta (META) Draws New India Antitrust Probe Over Rival AI Assistants - Yahoo Finance
- [ALTA] GOOGL · investigación oficial: Weekly Recap: Alphabet launched Gemini Titanium and Google's AI content use faces EU probe - TradingView
- [ALTA] NVDA · investigación oficial: Singapore launches new probe into Megaspeed, company at center of Nvidia scandal - NBC News
- [MEDIA] TSLA · demandas: Peoria doctor’s family adds Tesla to wrongful death lawsuit - CIProud.com
- [MEDIA] AAPL · demandas: How Apple's lawsuit quietly delayed Alabama's age assurance law - AppleInsider
- [MEDIA] AAPL · demandas: Apple insists Epic is asking for files irrelevant to the companies' lawsuit - AppleInsider
- [MEDIA] AMZN · demandas: 9th Circ. Won't Revive Amazon Shareholders' Fraud Lawsuit - Law360
- [MEDIA] AMZN · demandas: Amazon class action lawsuit claims Apple deal inflated iPad buy box prices - Top Class Actions
- [MEDIA] NVDA · rebaja de analistas: S&P Warns Nvidia Could Face Another Painful Downgrade - Yahoo Finance
- [MEDIA] NVDA · rebaja de analistas: View / Nvidia’s downgrade threatens its role as the AI industry’s backstop - Semafor
- [MEDIA] TSLA · demandas: Tesla faces lawsuit over fatal crash involving driver-assistance technology - The Hill
- [MEDIA] TSLA · demandas: Tesla sued over fatal 2025 crash tied to driver-assistance technology - Reuters
- [MEDIA] TSLA · demandas: Tesla facing wrongful death lawsuit after Illinois doctor decapitated in Autopilot crash - Fox Business
- [MEDIA] TSLA · demandas: Tesla lawsuit: Family of Dr. Syed Imam files wrongful death lawsuit over 2025 Tesla Model 3 crash on Route 67 near Monmouth, IL - ABC7 Chicago
- [MEDIA] WMT · demandas: Walmart Faces Instant Pot Pressure Cooker Lawsuit Over Second-Degree Burn Injuries - AboutLawsuits.com
- [MEDIA] BABA · demandas: A lawsuit alleges Alibaba failed to disclose ti... - Pluang
- [MEDIA] NVDA · rebaja de analistas: S&P 500, Nasdaq end lower on chip-export curbs, Nvidia downgrade - Reuters
- [MEDIA] NVDA · rebaja de analistas: Nvidia Downgrade, Chip-Trade Restrictions Weigh on Tech Stocks - WSJ
- [MEDIA] META · demandas: Meta Platforms (META) Faces California Scam Ad Lawsuit That a Judge Let Proceed - Simply Wall St
- [MEDIA] TSLA · demandas: Tesla sued after Illinois doctor decapitated in ‘Autopilot’ crash - FOX 32 Chicago
- [MEDIA] TSLA · demandas: Family of Peoria doctor killed in 2025 crash adds Tesla to lawsuit - WCBU Peoria

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +21% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: WMT, KO.
- **sector en crecimiento** · Sector tecnología: +7% en 3 meses (mediana), 6/8 papeles en tendencia alcista. Mejores: TSLA, AMZN.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+23%) frente a -7% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector minería: acelera en el último mes (+10%) frente a -13% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector bancos: acelera en el último mes (+13%) frente a -13% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector materiales: acelera en el último mes (+10%) frente a -21% en 3 meses. Puede ser el comienzo de una tendencia.
- **mercado en crecimiento** · EE.UU. (S&P 500): +6% en 3 meses y en tendencia alcista (medido en pesos, vía SPY).
- **corrección en tendencia** · XLF corrige (RSI 37) pero sigue sobre su media de 200 ruedas y sube +20% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JNJ corrige (RSI 39) pero sigue sobre su media de 200 ruedas y sube +46% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · JPM corrige (RSI 36) pero sigue sobre su media de 200 ruedas y sube +17% en 12 meses: posible punto de entrada.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | -6.2% | +21.4% | 2/2 | WMT, KO |
| tecnología | +8.5% | +7.4% | 6/8 | META, TSLA, AMZN |
| petróleo | -1.4% | +5.4% | 3/5 | CVX, XOM, XLE |
| energía argentina | +22.9% | -6.9% | 2/7 | CEPU, TRAN, PAMP |
| minería | +10.4% | -12.6% | 2/4 | BHP, NEM, FCX |
| bancos | +13.4% | -13.4% | 2/7 | XLF, VALO, JPM |
| materiales | +10.1% | -20.9% | 1/3 | BHP, FCX, VALE |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | +3.8% | +5.8% | +24.1% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | +4.0% | +3.0% | +21.9% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | +8.5% | +2.9% | +25.6% | alcista |
| Emergentes (EEM) | +2.7% | -6.9% | +20.1% | bajista |
| Argentina (acciones, en pesos) (Merval*) | +19.5% | -6.9% | -16.3% | bajista |
| Brasil (EWZ) | +3.6% | -11.5% | +7.9% | bajista |

### Papeles a revisar (semáforo rojo)

- BABA: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (noticia): demandas: A lawsuit alleges Alibaba failed to disclose ti... - Pluang
- BBAR: está -46% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BMA: está -32% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BYMA: está -25% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CRES: está -25% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EDN: está -38% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EWZ: está -25% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- FCX: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- GGAL: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- GOOGL: alerta alta (noticia): investigación oficial: Weekly Recap: Alphabet agrees to $1 billion FTC settlement and faces Italian AI probe - TradingView; alerta alta (noticia): investigación oficial: Key facts: Google faces Italy probe; Alphabet named in AI suit; Cloud revenue up 103% - TradingView; alerta alta (noticia): investigación oficial: Weekly Recap: Alphabet launched Gemini Titanium and Google's AI content use faces EU probe - TradingView
- META: alerta alta (noticia): investigación oficial: Meta (META) Draws New India Antitrust Probe Over Rival AI Assistants - Yahoo Finance; alerta media (noticia): demandas: Meta Platforms (META) Faces California Scam Ad Lawsuit That a Judge Let Proceed - Simply Wall St; alerta media (noticia): demandas: Meta Platforms Sued After Muse AI Agent Accessed Signal App (1) - Bloomberg Law News
- MSFT: alerta alta (noticia): investigación oficial: Key facts: Microsoft faces Italy probe; Q1 revenue up 19%; Citi cuts target to $650 - TradingView; está -13% debajo de su máximo de 6 meses
- NVDA: está -36% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Nvidia stock closes lower after company opens probe into CEO Jensen Huang - ABC News - Breaking News, Latest News and Videos; alerta alta (noticia): investigación oficial: Singapore launches new probe into Megaspeed, company at center of Nvidia scandal - NBC News
- PBR: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -38% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- VALE: está -32% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- YPFD: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 22.1 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
| TRAN () | –  | – | – | – | – |
| WMT (Walmart Inc.) | 2026-10-31 10-Q | 2.8% | 21% | 47.0 | – |
- AMZN: Mamdani's win over Amazon could spark a broader Big Tech battle, Uber veteran says (Yahoo Finance, 2026-12-23)
- AMZN: Mark Cuban Compared a Stock With No Dividend to a Baseball Card, Then Called Amazon His Biggest Holding. A 66-Year-Old Living on $1 Million of It Has Sold Shares Every Quarter Since 2022 to Get Paid (Yahoo Finance, 2026-12-24)
- AMZN: Prediction: These Will Be Amazon's and Alphabet's Stock Prices by Year-End 2027 (Hint: Only 1 Is a Buy) (Yahoo Finance, 2026-12-24)
- PAMP: Precio de acciones, noticias, cotización e historial de Pampa Energia SA (9PAA.DU) - Yahoo (Yahoo, 2026-12-21)
- TRAN: Sobre el tablero · Tran Quy Ngoc – rating FIDE, torneos y resultados - World Chess (World Chess, 2026-12-23)
- TRAN: Sobre el tablero · Nguyen Tran Hoang Long – rating FIDE, torneos y resultados - World Chess (World Chess, 2026-12-23)
- TRAN: Presidente del Parlamento insta a Lam Dong a alcanzar un crecimiento económico del 11% en 2027 - Vietnam+ (VietnamPlus) (Vietnam+ (VietnamPlus), 2026-12-20)
- WMT: She’ll Sell Half Her $120,000 of Walmart Stock on December 31 and the Other Half on January 4. Those Few Days Will Cut a 71-Year-Old’s Federal Tax by About $5,600 (Yahoo Finance, 2026-12-23)
- WMT: Is Walmart (WMT) Stock a Buy Before 2027? (Yahoo Finance, 2026-12-23)
- WMT: Should One Number Scare You About Walmart Stock? (Yahoo Finance, 2026-12-23)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +49.1% | +47.5% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +86.1% | +73.2% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +44.8% | +86.7% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +49.1% | 22.9% | -14.5% | 2.14 | +47.5% | 1.65 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +42.1% | 21.7% | -19.6% | 1.94 | +47.5% | 1.65 |
| moderado_cedears_etf | 6m+12m / vol | +47.5% | 21.9% | -15.9% | 2.16 | +47.5% | 1.65 |
| moderado_cedears_etf | actual, top 5 | +62.3% | 20.0% | -12.3% | 3.11 | +73.2% | 2.2 |
| moderado_cedears_etf | actual, sin filtros | +46.1% | 24.5% | -14.4% | 1.89 | +47.5% | 1.65 |
| riesgoso_cedears | actual (12m) | +86.1% | 45.2% | -16.9% | 1.91 | +73.2% | 2.2 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.6% | 39.2% | -20.4% | 1.32 | +73.2% | 2.2 |
| riesgoso_cedears | 6m+12m / vol | +70.8% | 34.1% | -14.5% | 2.08 | +73.2% | 2.2 |
| riesgoso_cedears | actual, top 5 | +81.3% | 44.3% | -14.4% | 1.83 | +73.2% | 2.2 |
| riesgoso_cedears | actual, sin filtros | +88.9% | 45.4% | -16.9% | 1.96 | +73.2% | 2.2 |
| riesgoso_acciones_arg | actual (12m) | +44.8% | 63.1% | -50.7% | 0.71 | +86.7% | 1.39 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.6% | 51.6% | -58.2% | 0.51 | +86.7% | 1.39 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +86.7% | 1.39 |
| riesgoso_acciones_arg | actual, top 5 | +53.2% | 56.0% | -52.9% | 0.95 | +86.7% | 1.39 |
| riesgoso_acciones_arg | actual, sin filtros | +46.3% | 57.6% | -51.6% | 0.8 | +86.7% | 1.39 |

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
- sec_y_noticias: ok (30 balances, 31 con noticias)
- alertas: ok (7 altas, 40 medias, 12 bajas)
- bcra_badlar_serie: ok
