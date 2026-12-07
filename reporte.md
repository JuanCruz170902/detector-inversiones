# Detector de oportunidades — 2026-12-07

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.59
- Dólar oficial: 1645.0
- Dólar MEP: 1659.4
- Dólar CCL: 1749.1
- Riesgo país (pb): 923.0
- Inflación esperada mensual (%): 1.77
- Devaluación A3500 último mes (%): 6.04

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| S16F7 | 29.35% | TZXM7 | 2.54% | 1.95% |
| S26F7 | 28.46% | TZXM7 | 2.54% | 1.9% |
| T30A7 | 31.48% | TZXM7 | 2.54% | 2.09% |
| TY30P | 31.89% | TXMJ0 | 6.87% | 1.77% |

## Soberanos en dólares

- AL30: TIR 16.23% · duration 1.64 · paridad 79.4% · precio USD 50.79
- GD30: TIR 13.62% · duration 1.67 · paridad 82.4% · precio USD 52.73
- AL29: TIR 13.36% · duration 1.24 · paridad 86.6% · precio USD 51.95
- AE38: TIR 15.76% · duration 3.95 · paridad 66.7% · precio USD 66.65
- AL35: TIR 14.67% · duration 5.0 · paridad 64.0% · precio USD 63.96
- AL41: TIR 14.55% · duration 5.13 · paridad 59.4% · precio USD 59.36
- GD35: TIR 13.37% · duration 5.06 · paridad 67.7% · precio USD 67.73
- GD38: TIR 13.2% · duration 4.15 · paridad 73.0% · precio USD 72.99
- GD41: TIR 12.86% · duration 5.33 · paridad 64.2% · precio USD 64.17
- GD46: TIR 11.77% · duration 5.72 · paridad 67.3% · precio USD 61.21
- GD29: TIR 9.13% · duration 1.27 · paridad 90.8% · precio USD 54.49

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.98% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.97% mensual vs 6.04% del último mes → cobertura barata.
- Brecha MEP/oficial 0.9%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 45131 VN | $ 59.952 | $ 48 |
| cer | TZXM7 | 12490 VN | $ 29.976 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 60.000 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 404.824 sobre $ 400.000 aportados (+1.21%); mismos aportes en MEP: $ 390.096.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.98% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.97% mensual vs 6.04% del último mes → cobertura barata.
- Brecha MEP/oficial 0.9%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 33848 VN | $ 44.964 | $ 36 |
| hard_dollar | AL30 | 35 VN | $ 29.536 | $ 24 |
| cedears_etf | SPY | 1 acciones | $ 21.300 | $ 17 |
| cedears_etf | EEM | 1 acciones | $ 20.540 | $ 16 |
| liquidez | CAUCION/FCI MM |  | $ 33.567 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 404.063 sobre $ 400.000 aportados (+1.02%); mismos aportes en MEP: $ 390.096.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.98% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.97% mensual vs 6.04% del último mes → cobertura barata.
- Brecha MEP/oficial 0.9%.
- Riesgo país 923 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | AMZN | 7 acciones | $ 21.945 | $ 18 |
| cedears | SPY | 1 acciones | $ 21.300 | $ 17 |
| cedears | EEM | 1 acciones | $ 20.540 | $ 16 |
| tasa_fija | T31Y7 | 16924 VN | $ 22.482 | $ 18 |
| acciones_arg | GGAL | 4 acciones | $ 19.340 | $ 15 |
| acciones_arg | EDN | 18 acciones | $ 19.908 | $ 16 |
| liquidez | CAUCION/FCI MM |  | $ 24.385 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 395.646 sobre $ 400.000 aportados (-1.09%); mismos aportes en MEP: $ 390.096.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| S&P 500 | rebote: Baja desde 7.844 hasta 6.882; desde ahí fuerte recuperación en curso (2026-11-30) | en la propuesta (SPY); momentum 12m +31% | sí |
| Petróleo | neutral: WTI en 82,46 (2026-11-27) | apto pero no propuesto; momentum 12m +62% | parcial |
| Bonos soberanos | alcista: Ve divergencia entre el riesgo país y la fortaleza macro; la mejora política refuerza la tesis (2026-12-04) | en la propuesta moderada (AL30, TIR 16.23%) | sí |
| Dólar (tipo de cambio) | alcista: Presión sobre el tipo de cambio por el contexto internacional (2026-11-27) | cobertura barata: el detector suma dollar linked | sí |
| Merval USD (CCL) | alcista: Precios de activos argentinos rezagados frente a la macro, con oficialismo competitivo para 2027 (2026-12-04) | alertas de país: El dólar oficial subió 6.0% en el último mes | **no** |
| Nasdaq 100 | rebote: Frenó en 24.910 (máximo 31.360) y rebota (2026-11-30) | apto pero no propuesto; momentum 12m +31% | sí |

## Alertas

- [ALTA] NVDA · investigación oficial: Nvidia stock sinks on SEC filing delay, DOJ investigation, and more
- [ALTA] NVDA · investigación oficial: Nvidia Shares Fall Again In Premarket As DOJ Reportedly Opens Probe Into Alice Huang - Forbes
- [ALTA] NVDA · investigación oficial: Trump’s commerce secretary draws growing scrutiny amid Nvidia probe - The Washington Post
- [ALTA] NVDA · investigación oficial: ‘Subpoenas are going to fly’: GOP Rep. Mike Turner on Nvidia probe just getting started - MS NOW
- [ALTA] TSLA · investigación oficial: Tesla Resubmits FSD Exemption Request to South Korea's Transport Ministry Two Weeks After Rejection — But NHTSA Defect Probe Data Is Missing Again - BigGo Finance
- [ALTA] WMT · investigación oficial: Why Walmart, United And More Are Under FTC Investigation For Surveillance Pricing - Engadget
- [ALTA] MSFT · investigación oficial: Opera urges CADE to escalate Microsoft probe - Global Competition Review
- [MEDIA] NVDA · rebaja de analistas: Nvidia stock leads chip sector lower as Micron gets a downgrade - Yahoo Finance
- [MEDIA] TSLA · rebaja de analistas: Tesla (NASDAQ:TSLA) Shares Gap Down on Analyst Downgrade - MarketBeat
- [MEDIA] MX · El peso mexicano se debilita: +0.5% en 5 ruedas, +6.4% en un mes (afecta: MELI, WMT)
- [MEDIA] AR · El dólar oficial subió 6.0% en el último mes (afecta: AE38, AL29, AL30, AL35, AL41, ALUA, BBAR, BMA, BYMA, CEPU, COME, CRES, EDN, GD30, GD46, GGAL, LOMA, MELI, MIRG, PAMP, SUPV, TGNO4, TGSU2, TRAN, TXAR, VALO, YPFD)
- [MEDIA] MSFT · demandas: Federal Lawsuit Over Generators Puts Nebius Group's (NASDAQ: NBIS) $17.4 Billion Microsoft Deal At Risk - Foreign Policy Journal
- [MEDIA] AAPL · demandas: Apple Loses Appeal Bid in Multibillion-Dollar Apple Pay Fees Lawsuit - The Mac Observer
- [MEDIA] MSFT · demandas: Microsoft's AI ambitions are costing these families their sleep, lawsuit claims - Notebookcheck
- [MEDIA] TSLA · retiro de productos: US rejects petition seeking recall of 2.2 million Tesla vehicles over acceleration claims - Yahoo! Finance Canada
- [MEDIA] BABA · demandas: Alibaba Group Holding Limited Notice of January 19, 2027 Application Deadline for Class Action Lawsuit - Contact Lewis Kahn, Esq. at Kahn Swick & Foti, LLC, Before Application Deadline - PR Newswire
- [MEDIA] GOOGL · demandas: A lawsuit alleges Alphabet’s June 2026 offering documents misled investors about financial results and trends. - Pluang
- [MEDIA] TSLA · demandas: Manitoba ordered to produce record of decision in Tesla rebate lawsuit - Drive Tesla Canada
- [MEDIA] CVX · créditos por ventas crecen 26 pp más que las ventas
- [MEDIA] AMZN · créditos por ventas crecen 45 pp más que las ventas
- [MEDIA] META · Piotroski F 3/7: fundamentos en deterioro
- [MEDIA] TSLA · emitió acciones: +19% en circulación
- [MEDIA] JNJ · margen neto cae 11.1 pp interanual
- [MEDIA] NVDA · ganancias con poca caja (accruals 18% del activo)
- [MEDIA] NVDA · créditos por ventas crecen 43 pp más que las ventas

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 20.7 | – |
| EDN (Edenor) | 2024-12-31 20-F | 13.4% | 18% | – | último dato en la SEC: 2024-12-31 |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
- AMZN: Custom AI Silicon Is Moving Beyond the Clouds That Designed It (Yahoo Finance, 2026-12-07)
- AMZN: Amazon.com (AMZN) Pours $2 Billion Into 5,000 Satellite Buildout Starting 2029 (Yahoo Finance, 2026-12-07)
- AMZN: Neo Launches on AWS Marketplace, Adds Visibility Into AI Agents Built on Amazon Bedrock (Yahoo Finance, 2026-12-07)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +50.6% | +47.2% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +87.3% | +72.9% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +41.8% | +82.3% (igual peso del universo) | -50.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +50.6% | 22.6% | -14.5% | 2.24 | +47.2% | 1.63 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +42.1% | 21.7% | -19.6% | 1.94 | +47.2% | 1.63 |
| moderado_cedears_etf | 6m+12m / vol | +47.6% | 21.9% | -15.9% | 2.17 | +47.2% | 1.63 |
| moderado_cedears_etf | actual, top 5 | +62.6% | 20.0% | -12.3% | 3.14 | +72.9% | 2.19 |
| moderado_cedears_etf | actual, sin filtros | +47.6% | 24.2% | -14.4% | 1.97 | +47.2% | 1.63 |
| riesgoso_cedears | actual (12m) | +87.3% | 45.1% | -16.9% | 1.94 | +72.9% | 2.19 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.5% | 39.2% | -20.4% | 1.31 | +72.9% | 2.19 |
| riesgoso_cedears | 6m+12m / vol | +71.3% | 34.0% | -14.5% | 2.1 | +72.9% | 2.19 |
| riesgoso_cedears | actual, top 5 | +82.4% | 44.2% | -14.4% | 1.86 | +72.9% | 2.19 |
| riesgoso_cedears | actual, sin filtros | +88.4% | 45.5% | -16.9% | 1.94 | +72.9% | 2.19 |
| riesgoso_acciones_arg | actual (12m) | +41.8% | 63.1% | -50.7% | 0.66 | +82.3% | 1.32 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.6% | 51.6% | -58.2% | 0.51 | +82.3% | 1.32 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +82.3% | 1.32 |
| riesgoso_acciones_arg | actual, top 5 | +50.0% | 55.9% | -52.9% | 0.89 | +82.3% | 1.32 |
| riesgoso_acciones_arg | actual, sin filtros | +43.3% | 57.5% | -51.6% | 0.75 | +82.3% | 1.32 |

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
- calendario_balances: ok (nasdaq, 161 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 27 con noticias); 4 errores
- alertas: ok (7 altas, 22 medias, 12 bajas)
- bcra_badlar_serie: ok
