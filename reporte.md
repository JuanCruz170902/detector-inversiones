# Detector de oportunidades — 2026-12-29

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 1.5
- TNA plazo fijo prom. (%): 21.13
- Dólar oficial: 1655.0
- Dólar MEP: 1664.79
- Dólar CCL: 1751.3
- Riesgo país (pb): 791.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 1.43

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| S29E7 | 27.52% | X29E7 | 21.61% | 0.4% |
| S16F7 | 26.67% | X29E7 | 21.61% | 0.34% |
| S26F7 | 27.84% | X29E7 | 21.61% | 0.42% |
| S16A7 | 28.87% | TZXA7 | 2.57% | 1.92% |
| T30A7 | 30.01% | TZXA7 | 2.57% | 2.0% |
| T31Y7 | 29.62% | TZXY7 | 5.31% | 1.75% |
| T30J7 | 28.89% | TZX27 | 4.19% | 1.79% |
| S16L7 | 30.49% | TZX27 | 4.19% | 1.89% |
| S31G7 | 32.79% | TZXS7 | 7.13% | 1.81% |
| TY30P | 31.45% | TXMJ0 | 6.81% | 1.74% |

## Soberanos en dólares

- AL30: TIR 13.55% · duration 1.61 · paridad 83.1% · precio USD 53.19
- GD30: TIR 11.1% · duration 1.63 · paridad 86.1% · precio USD 55.1
- AL29: TIR 10.78% · duration 1.2 · paridad 89.7% · precio USD 53.8
- GD29: TIR 9.43% · duration 1.21 · paridad 91.0% · precio USD 54.6
- AE38: TIR 13.81% · duration 4.04 · paridad 71.9% · precio USD 71.94
- AL35: TIR 13.12% · duration 5.01 · paridad 69.0% · precio USD 69.0
- AL41: TIR 12.48% · duration 5.31 · paridad 65.8% · precio USD 65.8
- GD35: TIR 11.97% · duration 5.06 · paridad 72.6% · precio USD 72.64
- GD38: TIR 11.68% · duration 4.21 · paridad 77.8% · precio USD 77.77
- GD41: TIR 11.64% · duration 5.42 · paridad 68.5% · precio USD 68.49
- GD46: TIR 11.05% · duration 5.81 · paridad 70.3% · precio USD 63.95

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.31% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.59% mensual vs 1.43% del último mes → cobertura neutral.
- Brecha MEP/oficial 0.6%.
- Riesgo país 791 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | PARP | 184 VN | $ 59.754 | $ 48 |
| dollar_linked | D29E7 | 18 VN | $ 29.160 | $ 23 |
| liquidez | CAUCION/FCI MM |  | $ 61.015 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 407.275 sobre $ 400.000 aportados (+1.82%); mismos aportes en MEP: $ 391.363.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.31% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.59% mensual vs 1.43% del último mes → cobertura neutral.
- Brecha MEP/oficial 0.6%.
- Riesgo país 791 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | PARP | 138 VN | $ 44.816 | $ 36 |
| cedears_etf | SPY | 2 acciones | $ 42.880 | $ 34 |
| hard_dollar | AL30 | 34 VN | $ 29.886 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 32.324 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 407.042 sobre $ 400.000 aportados (+1.76%); mismos aportes en MEP: $ 391.363.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.31% mensual vs esperada 1.77%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.59% mensual vs 1.43% del último mes → cobertura neutral.
- Brecha MEP/oficial 0.6%.
- Riesgo país 791 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | AMZN | 6 acciones | $ 19.650 | $ 16 |
| cedears | SPY | 1 acciones | $ 21.440 | $ 17 |
| cedears | EEM | 1 acciones | $ 19.720 | $ 16 |
| acciones_arg | GGAL | 3 acciones | $ 16.635 | $ 13 |
| acciones_arg | PAMP | 4 acciones | $ 19.720 | $ 16 |
| acciones_arg | TRAN | 6 acciones | $ 19.350 | $ 15 |
| liquidez | CAUCION/FCI MM |  | $ 33.392 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 6.050 (≈4.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 399.074 sobre $ 400.000 aportados (-0.23%); mismos aportes en MEP: $ 391.363.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | rebote: Recuperación en curso desde 1.347,7 hacia la zona de 1.530,7 USD (2026-12-21) | en la propuesta del perfil riesgoso (GGAL, PAMP, TRAN) | sí |
| Merval pesos | rebote: Frenó en 77.027 y recuperación en curso (2026-12-21) | en la propuesta del perfil riesgoso (GGAL, PAMP, TRAN) | sí |
| S&P 500 | cautela: Podría subir hasta 7.300-7.600, pero desde ahí espera que retome la baja hacia 7.000-6.880 o menos (2026-12-21) | en la propuesta (SPY); momentum 12m +24% | **no** |
| Nasdaq 100 | cautela: Fuerte avance semanal, pero enfrenta una resistencia importante en 28.000-29.000 (2026-12-21) | apto pero no propuesto; momentum 12m +27% | **no** |

## Alertas

- [ALTA] AAPL · investigación oficial: Japanese vehicle exporter Apple International orders probe into Thai sales - Tokyo Brief
- [ALTA] NVDA · investigación oficial: Nvidia stock closes lower after company opens probe into CEO Jensen Huang - ABC News - Breaking News, Latest News and Videos
- [ALTA] NVDA · investigación oficial: Watch Megaspeed Charged in Singapore Probe of Nvidia Diversion - Bloomberg.com
- [ALTA] NVDA · investigación oficial: Singapore charges Megaspeed over Nvidia chips: Why this probe 'will continue to unravel' in Congress - Yahoo Finance
- [ALTA] NVDA · investigación oficial: Megaspeed charged in Singapore: Nvidia chips, export controls and US probe - Israel Hayom
- [ALTA] WMT · investigación oficial: Police continue probe after Greensboro Walmart evacuation; threat deemed not credible - WXLV
- [ALTA] WMT · investigación oficial: Walmart (WMT) Is Under FTC Investigation Over Personalized Pricing - Simply Wall St
- [ALTA] WMT · investigación oficial: FTC Drags Walmart (NYSE: WMT), Airlines, And Gig Platforms Into Personalized Pricing Probe With Revenue Stakes As High As 5% - Foreign Policy Journal
- [MEDIA] energia_ar · El sector energía argentina cae hoy -3.3% mediana (7 papeles; el peor TRAN -4.0%) (afecta: CEPU, EDN, PAMP, TGNO4, TGSU2, TRAN, YPFD)
- [MEDIA] KO · rebaja de analistas: PepsiCo Downgraded, Coca-Cola Price Target Raised As Freedom Broker Plays Down Weight-Loss Drug Fears
- [MEDIA] BABA · demandas: Is New Class Action Altering The Investment Case For Alibaba Stock?
- [MEDIA] BABA · rebaja de analistas: Alibaba Group (NYSE:BABA) Shares Down 2.4% After Analyst Downgrade - MarketBeat
- [MEDIA] GOOGL · demandas: A lawsuit alleges Alphabet’s June 2026 offering... - Pluang
- [MEDIA] XOM · demandas: U.S. Supreme Court to Hear Landmark Climate Lawsuit Against ExxonMobil and Suncor – Billions in Potential Liability at Stake - EnergyNow.com
- [MEDIA] BABA · demandas: UC Browser promised privacy. A lawsuit says it sent Alibaba a copy - PPC Land
- [MEDIA] GOOGL · demandas: GOOGL, GOOG, GOOGM, GOOGN Investors Have Opportunity to Lead Alphabet Inc. Securities Lawsuit - PR Newswire
- [MEDIA] NVDA · Piotroski F 3/8: fundamentos en deterioro
- [MEDIA] NVDA · ganancias con poca caja (accruals 18% del activo)
- [MEDIA] NVDA · créditos por ventas crecen 49 pp más que las ventas
- [MEDIA] CVX · créditos por ventas crecen 26 pp más que las ventas
- [MEDIA] AMZN · créditos por ventas crecen 45 pp más que las ventas
- [MEDIA] META · Piotroski F 3/7: fundamentos en deterioro
- [MEDIA] TSLA · emitió acciones: +19% en circulación
- [MEDIA] JNJ · margen neto cae 11.1 pp interanual
- [MEDIA] BABA · Piotroski F 3/7: fundamentos en deterioro

## Oportunidades (sectores, mercados y papeles)

- **sector en crecimiento** · Sector consumo masivo: +19% en 3 meses (mediana), 2/2 papeles en tendencia alcista. Mejores: KO.
- **sector en crecimiento** · Sector petróleo: +10% en 3 meses (mediana), 3/5 papeles en tendencia alcista. Mejores: CVX, XOM, XLE.
- **sector que acelera** · Sector energía argentina: acelera en el último mes (+17%) frente a -7% en 3 meses. Puede ser el comienzo de una tendencia.
- **sector que acelera** · Sector bancos: acelera en el último mes (+9%) frente a -14% en 3 meses. Puede ser el comienzo de una tendencia.
- **corrección en tendencia** · JNJ corrige (RSI 37) pero sigue sobre su media de 200 ruedas y sube +41% en 12 meses: posible punto de entrada.
- **corrección en tendencia** · NEM corrige (RSI 37) pero sigue sobre su media de 200 ruedas y sube +26% en 12 meses: posible punto de entrada.
- **nuevo en el top** · CVX entró hoy entre los mejores del ranking de momentum del detector.
- **nuevo en el top** · XLE entró hoy entre los mejores del ranking de momentum del detector.
- **nuevo en el top** · PBR entró hoy entre los mejores del ranking de momentum del detector.
- **nuevo en el top** · XOM entró hoy entre los mejores del ranking de momentum del detector.
- **nuevo en el top** · GGAL entró hoy entre los mejores del ranking de momentum del detector.
- **nuevo en el top** · PAMP entró hoy entre los mejores del ranking de momentum del detector.

### Sectores (mediana, en pesos)

| Sector | 1 mes | 3 meses | En tendencia | Mejores |
|---|---|---|---|---|
| consumo masivo | -6.6% | +19.4% | 2/2 | WMT, KO |
| petróleo | -0.4% | +9.7% | 3/5 | CVX, XOM, XLE |
| tecnología | +1.6% | +4.5% | 6/8 | AMZN, TSLA, AAPL |
| energía argentina | +16.6% | -6.8% | 1/7 | CEPU, TRAN, PAMP |
| bancos | +9.2% | -14.2% | 2/7 | XLF, VALO, JPM |
| minería | +3.8% | -16.4% | 2/4 | BHP, NEM, FCX |
| materiales | +3.5% | -25.1% | 1/3 | BHP, FCX, VALE |

### Mercados (en pesos, vía CEDEAR)

| Mercado | 1 mes | 3 meses | 12 meses | Tendencia |
|---|---|---|---|---|
| EE.UU. (S&P 500) (SPY) | -0.1% | +3.8% | +23.7% | alcista |
| EE.UU. pymes (Russell 2000) (IWM) | -0.7% | +1.0% | +20.3% | alcista |
| EE.UU. tecnología (Nasdaq 100) (QQQ) | +4.5% | -1.1% | +27.0% | alcista |
| Argentina (acciones, en pesos) (Merval*) | +11.2% | -7.0% | -19.0% | bajista |
| Emergentes (EEM) | -1.3% | -11.0% | +19.5% | bajista |
| Brasil (EWZ) | -2.5% | -14.4% | +3.8% | bajista |

### Papeles a revisar (semáforo rojo)

- AAPL: alerta alta (noticia): investigación oficial: Japanese vehicle exporter Apple International orders probe into Thai sales - Tokyo Brief
- BABA: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (noticia): demandas: Is New Class Action Altering The Investment Case For Alibaba Stock?
- BBAR: está -48% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BMA: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- BYMA: está -23% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- CRES: está -29% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- EDN: está -41% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (sector): El sector energía argentina cae hoy -3.3% mediana (7 papeles; el peor TRAN -4.0%)
- EWZ: está -25% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- FCX: está -30% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- GGAL: está -34% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- NVDA: está -36% debajo de su máximo de 6 meses y perdió la tendencia; alerta alta (noticia): investigación oficial: Nvidia stock closes lower after company opens probe into CEO Jensen Huang - ABC News - Breaking News, Latest News and Videos; alerta alta (noticia): investigación oficial: Watch Megaspeed Charged in Singapore Probe of Nvidia Diversion - Bloomberg.com
- PBR: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo
- SUPV: está -41% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- TGNO4: está -31% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); alerta media (sector): El sector energía argentina cae hoy -3.3% mediana (7 papeles; el peor TRAN -4.0%)
- VALE: está -33% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista)
- WMT: alerta alta (noticia): investigación oficial: Police continue probe after Greensboro Walmart evacuation; threat deemed not credible - WXLV; alerta alta (noticia): investigación oficial: Walmart (WMT) Is Under FTC Investigation Over Personalized Pricing - Simply Wall St; alerta alta (noticia): investigación oficial: FTC Drags Walmart (NYSE: WMT), Airlines, And Gig Platforms Into Personalized Pricing Probe With Revenue Stakes As High As 5% - Foreign Policy Journal
- YPFD: está -28% debajo de su máximo de 6 meses y perdió la tendencia; debajo de su media de 200 ruedas (tendencia bajista); el momentum de 3 meses se dio vuelta (negativo) aunque el de 12 sigue positivo

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 22.2 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PAMP (Pampa Energy Inc.) | 2024-12-31 20-F | 33.0% | 19% | – | último dato en la SEC: 2024-12-31 |
| TRAN () | –  | – | – | – | – |
- AMZN: Forget GPUs for a Moment. Amazon Has Another Way to Profit From the AI Boom. (Yahoo Finance, 2026-12-29)
- AMZN: What Could Amazon.com (AMZN) Lose If AI Shopping Agents Reshape Its Marketplace? (Yahoo Finance, 2026-12-28)
- AMZN: Risky business: Amazon’s purported $80B chip loan deal with Nvidia set to open (Yahoo Finance, 2026-12-28)
- TRAN: Phan Tran Tuan Anh – rating FIDE, torneos y resultados - World Chess (World Chess, 2026-12-28)
- TRAN: El presidente de la Asamblea Nacional, Tran Thanh Man, afirma: Desarrollar una estrategia integral de IA para mejorar la calidad y la eficacia de las operaciones de la Asamblea Nacional. - Vietnam.vn (Vietnam.vn, 2026-12-28)
- TRAN: El presidente de la Asamblea Nacional, Tran Thanh Man, afirmó: La transformación digital debe estar vinculada a resultados y productos concretos. - Vietnam.vn (Vietnam.vn, 2026-12-28)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +48.7% | +47.4% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +86.4% | +73.1% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +44.6% | +85.8% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +48.7% | 23.0% | -14.5% | 2.12 | +47.4% | 1.64 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +42.1% | 21.7% | -19.6% | 1.94 | +47.4% | 1.64 |
| moderado_cedears_etf | 6m+12m / vol | +47.5% | 21.9% | -15.9% | 2.16 | +47.4% | 1.64 |
| moderado_cedears_etf | actual, top 5 | +62.1% | 20.1% | -12.3% | 3.1 | +73.1% | 2.2 |
| moderado_cedears_etf | actual, sin filtros | +45.7% | 24.6% | -14.4% | 1.86 | +47.4% | 1.64 |
| riesgoso_cedears | actual (12m) | +86.4% | 45.2% | -16.9% | 1.91 | +73.1% | 2.2 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.8% | 39.1% | -20.4% | 1.32 | +73.1% | 2.2 |
| riesgoso_cedears | 6m+12m / vol | +71.0% | 34.1% | -14.5% | 2.09 | +73.1% | 2.2 |
| riesgoso_cedears | actual, top 5 | +81.5% | 44.3% | -14.4% | 1.84 | +73.1% | 2.2 |
| riesgoso_cedears | actual, sin filtros | +88.8% | 45.5% | -16.9% | 1.95 | +73.1% | 2.2 |
| riesgoso_acciones_arg | actual (12m) | +44.6% | 63.1% | -50.7% | 0.71 | +85.8% | 1.38 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.2% | 51.6% | -58.2% | 0.51 | +85.8% | 1.38 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +85.8% | 1.38 |
| riesgoso_acciones_arg | actual, top 5 | +53.0% | 55.9% | -52.9% | 0.95 | +85.8% | 1.38 |
| riesgoso_acciones_arg | actual, sin filtros | +46.1% | 57.6% | -51.6% | 0.8 | +85.8% | 1.38 |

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
- sec_y_noticias: ok (30 balances, 25 con noticias); 4 errores
- alertas: ok (8 altas, 19 medias, 10 bajas)
- bcra_badlar_serie: ok
