# Detector de oportunidades — 2026-12-25

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 1.5
- TNA plazo fijo prom. (%): 20.99
- Dólar oficial: 1655.0
- Dólar MEP: 1928.8
- Dólar CCL: 1751.3
- Riesgo país (pb): 791.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 2.38

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| S16F7 | 26.67% | TZXM7 | 5.52% | 1.53% |
| S26F7 | 27.84% | TZXM7 | 5.52% | 1.61% |
| S16A7 | 28.87% | TZXM7 | 5.52% | 1.68% |
| T30A7 | 30.01% | TZXM7 | 5.52% | 1.75% |
| T31Y7 | 29.62% | TZXY7 | 5.31% | 1.75% |
| T30J7 | 28.89% | TZX27 | 4.19% | 1.79% |
| S16L7 | 30.49% | TZX27 | 4.19% | 1.89% |

## Soberanos en dólares

- AL30: TIR 13.45% · duration 1.62 · paridad 83.1% · precio USD 53.19
- GD30: TIR 10.11% · duration 1.66 · paridad 87.3% · precio USD 55.86
- AL29: TIR 9.67% · duration 1.22 · paridad 90.7% · precio USD 54.4
- AE38: TIR 13.81% · duration 4.05 · paridad 71.8% · precio USD 71.83
- AL35: TIR 12.97% · duration 5.03 · paridad 69.4% · precio USD 69.38
- AL41: TIR 12.55% · duration 5.32 · paridad 65.5% · precio USD 65.49
- GD35: TIR 11.97% · duration 5.07 · paridad 72.6% · precio USD 72.56
- GD38: TIR 11.74% · duration 4.21 · paridad 77.5% · precio USD 77.5
- GD41: TIR 11.6% · duration 5.43 · paridad 68.5% · precio USD 68.55
- GD46: TIR 11.09% · duration 5.81 · paridad 70.1% · precio USD 63.76
- GD29: TIR 7.93% · duration 1.23 · paridad 92.5% · precio USD 55.47

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.71% mensual vs esperada 1.77%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 2.27% mensual vs 2.38% del último mes → cobertura barata.
- Brecha MEP/oficial 16.5% (alta: sumar cobertura).
- Riesgo país 791 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | TZXM7 | 21672 VN | $ 52.457 | $ 42 |
| dollar_linked | D29E7 | 27 VN | $ 44.928 | $ 36 |
| liquidez | CAUCION/FCI MM |  | $ 52.537 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 409.073 sobre $ 400.000 aportados (+2.27%); mismos aportes en MEP: $ 453.427.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.71% mensual vs esperada 1.77%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 2.27% mensual vs 2.38% del último mes → cobertura barata.
- Brecha MEP/oficial 16.5% (alta: sumar cobertura).
- Riesgo país 791 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | TZXM7 | 12384 VN | $ 29.975 | $ 24 |
| hard_dollar | AL30 | 33 VN | $ 29.222 | $ 23 |
| cedears_etf | SPY | 1 acciones | $ 21.680 | $ 17 |
| cedears_etf | EEM | 1 acciones | $ 20.090 | $ 16 |
| liquidez | CAUCION/FCI MM |  | $ 48.952 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 410.105 sobre $ 400.000 aportados (+2.53%); mismos aportes en MEP: $ 453.427.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.71% mensual vs esperada 1.77%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 2.27% mensual vs 2.38% del último mes → cobertura barata.
- Brecha MEP/oficial 16.5% (alta: sumar cobertura).
- Riesgo país 791 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | AMZN | 6 acciones | $ 19.995 | $ 16 |
| cedears | WMT | 1 acciones | $ 12.130 | $ 10 |
| cedears | SPY | 1 acciones | $ 21.680 | $ 17 |
| acciones_arg | GGAL | 3 acciones | $ 16.815 | $ 13 |
| acciones_arg | TRAN | 5 acciones | $ 16.800 | $ 13 |
| acciones_arg | PAMP | 3 acciones | $ 15.345 | $ 12 |
| liquidez | CAUCION/FCI MM |  | $ 47.153 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 402.566 sobre $ 400.000 aportados (+0.64%); mismos aportes en MEP: $ 453.427.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| S&P 500 | cautela: Podría subir hasta 7.300-7.600, pero desde ahí espera que retome la baja hacia 7.000-6.880 o menos (2026-12-21) | en la propuesta (SPY); momentum 12m +25% | **no** |
| Nasdaq 100 | cautela: Fuerte avance semanal, pero enfrenta una resistencia importante en 28.000-29.000 (2026-12-21) | apto pero no propuesto; momentum 12m +27% | **no** |
| Bonos soberanos | alcista: Seguidilla de buenas noticias locales; riesgo país bajó a 816 bps (2026-12-18) | en la propuesta moderada (AL30, TIR 13.45%) | sí |
| Merval USD (CCL) | rebote: Recuperación en curso desde 1.347,7 hacia la zona de 1.530,7 USD (2026-12-21) | alertas de país: Brecha cambiaria 17% | **no** |
| Merval pesos | rebote: Frenó en 77.027 y recuperación en curso (2026-12-21) | alertas de país: Brecha cambiaria 17% | **no** |

## Alertas

- [ALTA] NVDA · investigación oficial: Singapore firm faces charges in Nvidia chip-smuggling probe - KVOA
- [ALTA] NVDA · investigación oficial: Megaspeed, linked to Nvidia in chip smuggling probe, to face criminal charges in Singapore - CBS News
- [ALTA] CVX · investigación oficial: KMG Brings Chevron, Shell, China Oil Majors to Probe Pre-Caspian Potential - Rigzone
- [ALTA] BABA · fraude / irregularidades contables: BABA Investors Have Opportunity to Lead Alibaba Group Holding Limited Securities Fraud Lawsuit ... - www.pmg-ky3.com
- [ALTA] BABA · fraude / irregularidades contables: Alibaba faces a securities fraud class-action l... - Pluang
- [ALTA] GOOGL · investigación oficial: Weekly Recap: Alphabet agrees to $1 billion FTC settlement and faces Italian AI probe - TradingView
- [ALTA] MSFT · investigación oficial: Key facts: Microsoft faces Italy probe; Q1 revenue up 19%; Citi cuts target to $650 - TradingView
- [ALTA] GOOGL · investigación oficial: Key facts: Google faces Italy probe; Alphabet named in AI suit; Cloud revenue up 103% - TradingView
- [ALTA] META · investigación oficial: Meta (META) Draws New India Antitrust Probe Over Rival AI Assistants - Yahoo Finance
- [MEDIA] AR · Brecha cambiaria 17% (afecta: AE38, AL29, AL30, AL35, AL41, ALUA, BBAR, BMA, BYMA, CEPU, COME, CRES, EDN, GD30, GD46, GGAL, LOMA, MELI, MIRG, PAMP, SUPV, TGNO4, TGSU2, TRAN, TXAR, VALO, YPFD)
- [MEDIA] GOOGL · demandas: A lawsuit alleges Alphabet's June 2026 offering... - Pluang
- [MEDIA] AAPL · demandas: How Apple's lawsuit quietly delayed Alabama's age assurance law - AppleInsider
- [MEDIA] AAPL · demandas: Amazon class action lawsuit claims Apple deal inflated iPad buy box prices - Top Class Actions
- [MEDIA] AAPL · demandas: Apple insists Epic is asking for documents irrelevant to the companies' lawsuit - AppleInsider
- [MEDIA] AMZN · demandas: 9th Circ. Won't Revive Amazon Shareholders' Fraud Lawsuit - Law360
- [MEDIA] AMZN · demandas: Amazon class action lawsuit claims Apple deal inflated iPad buy box prices - Top Class Actions
- [MEDIA] TSLA · demandas: Tesla lawsuit: Family of Dr. Syed Imam files wrongful death lawsuit over 2025 Tesla Model 3 crash on Route 67 near Monmouth, IL - ABC7 Chicago
- [MEDIA] TSLA · demandas: Tesla sued over fatal 2025 crash tied to driver-assistance technology - Reuters
- [MEDIA] TSLA · demandas: Tesla facing wrongful death lawsuit after Illinois doctor decapitated in Autopilot crash - Fox Business
- [MEDIA] TSLA · demandas: Tesla faces lawsuit over fatal crash involving driver-assistance technology - The Hill
- [MEDIA] WMT · demandas: Walmart Faces Instant Pot Pressure Cooker Lawsuit Over Second-Degree Burn Injuries - AboutLawsuits.com
- [MEDIA] BABA · demandas: A lawsuit alleges Alibaba failed to disclose ti... - Pluang
- [MEDIA] AAPL · demandas: New Apple Lawsuit Combats Counterfeit Products At Home And Abroad - Legal 500
- [MEDIA] NVDA · rebaja de analistas: S&P 500, Nasdaq end lower on chip-export curbs, Nvidia downgrade - Reuters
- [MEDIA] NVDA · rebaja de analistas: Nvidia Downgrade, Chip-Trade Restrictions Weigh on Tech Stocks - WSJ

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +23% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: WMT, KO.
- **sector en crecimiento** · Sector petróleo: +10% en 3 meses (mediana), 3/5 papeles en tendencia alcista. Mejores: XOM, XLE.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+19%) frente a -4% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector minería: acelera en el último mes (+6%) frente a -12% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector bancos: acelera en el último mes (+8%) frente a -12% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector materiales: acelera en el último mes (+5%) frente a -22% en 3 meses. Puede ser el comienzo de una tendencia.
- **mercado en crecimiento** · EE.UU. (S&P 500): +5% en 3 meses y en tendencia alcista (medido en pesos, vía SPY).
- **corrección en tendencia** · EEM corrige (RSI 40) pero sigue sobre su media de 200 ruedas y sube +21% en 12 meses: posible punto de entrada.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | -6.6% | +22.9% | 2/2 | WMT, KO |
| petróleo | +0.4% | +9.6% | 3/5 | CVX, XOM, XLE |
| tecnología | +1.2% | +5.9% | 6/8 | AMZN, TSLA, AAPL |
| energía argentina | +19.1% | -4.2% | 2/7 | TRAN, CEPU, PAMP |
| minería | +5.7% | -12.3% | 2/4 | BHP, NEM, FCX |
| bancos | +7.6% | -12.5% | 2/7 | XLF, VALO, JPM |
| materiales | +5.5% | -21.7% | 1/3 | BHP, FCX, VALE |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | +0.6% | +5.2% | +24.6% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | -2.5% | +3.4% | +21.0% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | +4.3% | +1.0% | +27.0% | alcista |
| Argentina (acciones, en pesos) (Merval*) | +16.2% | -5.3% | -16.4% | bajista |
| Emergentes (EEM) | -1.8% | -8.5% | +21.2% | alcista |
| Brasil (EWZ) | +1.4% | -12.2% | +6.5% | bajista |

### Papeles a revisar (semáforo rojo)

- BABA: está -28% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): fraude / irregularidades contables: BABA Investors Have Opportunity to Lead Alibaba Group Holding Limited Securities Fraud Lawsuit ... - www.pmg-ky3.com; alerta alta (noticia): fraude / irregularidades contables: Alibaba faces a securities fraud class-action l... - Pluang
- BBAR: está -46% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): Brecha cambiaria 17%
- BMA: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): Brecha cambiaria 17%
- BYMA: está -23% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): Brecha cambiaria 17%
- CRES: está -26% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): Brecha cambiaria 17%
- CVX: alerta alta (noticia): investigación oficial: KMG Brings Chevron, Shell, China Oil Majors to Probe Pre-Caspian Potential - Rigzone; alerta media (contable): créditos por ventas crecen 26 pp más que las ventas
- EDN: está -38% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): Brecha cambiaria 17%
- EWZ: está -24% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- FCX: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- GGAL: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): Brecha cambiaria 17%
- GOOGL: alerta alta (noticia): investigación oficial: Weekly Recap: Alphabet agrees to $1 billion FTC settlement and faces Italian AI probe - TradingView; alerta alta (noticia): investigación oficial: Key facts: Google faces Italy probe; Alphabet named in AI suit; Cloud revenue up 103% - TradingView; debajo de su media de 200 ruedas (tendencia bajista)
- META: alerta alta (noticia): investigación oficial: Meta (META) Draws New India Antitrust Probe Over Rival AI Assistants - Yahoo Finance; alerta media (noticia): demandas: Meta Platforms (META) Faces California Scam Ad Lawsuit That a Judge Let Proceed - Simply Wall St; alerta media (contable): Piotroski F 3/7: fundamentos en deterioro
- MSFT: alerta alta (noticia): investigación oficial: Key facts: Microsoft faces Italy probe; Q1 revenue up 19%; Citi cuts target to $650 - TradingView; está -12% debajo de su máximo de 6 meses; bajó -8% en el último mes
- NVDA: está -36% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Singapore firm faces charges in Nvidia chip-smuggling probe - KVOA; alerta alta (noticia): investigación oficial: Megaspeed, linked to Nvidia in chip smuggling probe, to face criminal charges in Singapore - CBS News
- PBR: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -39% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): Brecha cambiaria 17%
- TGNO4: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (pais): Brecha cambiaria 17%
- VALE: está -32% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- YPFD: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 22.1 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
| TRAN () | –  | – | – | – | – |
| WMT (Walmart Inc.) | 2026-10-31 10-Q | 2.8% | 21% | 47.5 | – |
- AMZN: Why Amazon ultimately had to drop 'Artificial,' the Sam Altman biopic (Yahoo Finance, 2026-12-24)
- AMZN: Amazon, Walmart, Netflix forced to drop endless AI customer calls (Yahoo Finance, 2026-12-25)
- AMZN: If You Invest $1,000 in Amazon Stock Right Now, Here's What It Could Be Worth in 2036. (Yahoo Finance, 2026-12-24)
- PAMP: Precio de acciones, noticias, cotización e historial de Pampa Energia SA (9PAA.DU) - Yahoo (Yahoo, 2026-12-21)
- TRAN: Sobre el tablero · Tran Quy Ngoc – rating FIDE, torneos y resultados - World Chess (World Chess, 2026-12-23)
- TRAN: Sobre el tablero · Nguyen Tran Hoang Long – rating FIDE, torneos y resultados - World Chess (World Chess, 2026-12-23)
- TRAN: El presidente de la Asamblea Nacional, Tran Thanh Man, declaró: "Nadie debe quedarse atrás en la era digital". - Vietnam.vn (Vietnam.vn, 2026-12-23)
- WMT: Amazon, Walmart, Netflix forced to drop endless AI customer calls (Yahoo Finance, 2026-12-25)
- WMT: Amazon vs. Walmart: The Holiday Shopping Boom Is Heating Up. Which Stock Wins in 2027? (Yahoo Finance, 2026-12-24)
- WMT: She’ll Sell Half Her $120,000 of Walmart Stock on December 31 and the Other Half on January 4. Those Few Days Will Cut a 71-Year-Old’s Federal Tax by About $5,600 (Yahoo Finance, 2026-12-23)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +49.4% | +47.9% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +86.5% | +73.6% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +45.0% | +86.9% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +49.4% | 22.8% | -14.5% | 2.16 | +47.9% | 1.66 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +42.5% | 21.7% | -19.6% | 1.96 | +47.9% | 1.66 |
| moderado_cedears_etf | 6m+12m / vol | +47.9% | 21.9% | -15.9% | 2.19 | +47.9% | 1.66 |
| moderado_cedears_etf | actual, top 5 | +62.6% | 20.0% | -12.3% | 3.14 | +73.6% | 2.21 |
| moderado_cedears_etf | actual, sin filtros | +46.4% | 24.4% | -14.4% | 1.9 | +47.9% | 1.66 |
| riesgoso_cedears | actual (12m) | +86.5% | 45.1% | -16.9% | 1.92 | +73.6% | 2.21 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +52.0% | 39.1% | -20.4% | 1.33 | +73.6% | 2.21 |
| riesgoso_cedears | 6m+12m / vol | +71.2% | 34.0% | -14.5% | 2.09 | +73.6% | 2.21 |
| riesgoso_cedears | actual, top 5 | +81.7% | 44.3% | -14.4% | 1.85 | +73.6% | 2.21 |
| riesgoso_cedears | actual, sin filtros | +88.9% | 45.5% | -16.9% | 1.96 | +73.6% | 2.21 |
| riesgoso_acciones_arg | actual (12m) | +45.0% | 63.1% | -50.7% | 0.71 | +86.9% | 1.4 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.9% | 51.6% | -58.2% | 0.52 | +86.9% | 1.4 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +86.9% | 1.4 |
| riesgoso_acciones_arg | actual, top 5 | +53.4% | 56.0% | -52.9% | 0.95 | +86.9% | 1.4 |
| riesgoso_acciones_arg | actual, sin filtros | +46.5% | 57.6% | -51.6% | 0.81 | +86.9% | 1.4 |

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
- sec_y_noticias: ok (30 balances, 34 con noticias)
- alertas: ok (9 altas, 34 medias, 11 bajas)
- bcra_badlar_serie: ok
