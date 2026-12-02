# Detector de oportunidades — 2026-12-02

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.47
- Dólar oficial: 1645.0
- Dólar MEP: 1653.5
- Dólar CCL: 1742.9
- Riesgo país (pb): 969.0
- Inflación esperada mensual (%): 1.66
- Devaluación A3500 último mes (%): 5.0

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| T15E7 | 27.28% | X29E7 | 1.87% | 1.87% |
| S29E7 | 29.16% | X29E7 | 1.87% | 2.0% |
| S16F7 | 0.92% | X29E7 | 1.87% | -0.08% |
| S26F7 | 28.67% | X29E7 | 1.87% | 1.97% |
| T30A7 | 31.17% | TZXA7 | 2.35% | 2.09% |
| T31Y7 | 31.84% | TZXY7 | 4.09% | 1.99% |
| T30J7 | 32.88% | TZX27 | 3.82% | 2.08% |
| S16L7 | 1.49% | TZX27 | 3.82% | -0.19% |
| TY30P | 31.92% | TXMJ0 | 7.63% | 1.71% |

## Soberanos en dólares

- AL30: TIR 17.8% · duration 1.63 · paridad 77.5% · precio USD 49.58
- AL29: TIR 15.84% · duration 1.24 · paridad 84.1% · precio USD 50.48
- GD30: TIR 15.32% · duration 1.66 · paridad 80.2% · precio USD 51.35
- GD29: TIR 13.04% · duration 1.26 · paridad 86.8% · precio USD 52.05
- AE38: TIR 16.36% · duration 3.92 · paridad 65.2% · precio USD 65.18
- AL35: TIR 15.41% · duration 4.98 · paridad 61.8% · precio USD 61.83
- AL41: TIR 14.77% · duration 5.12 · paridad 58.7% · precio USD 58.66
- GD35: TIR 14.07% · duration 5.04 · paridad 65.5% · precio USD 65.54
- GD38: TIR 14.01% · duration 4.1 · paridad 70.7% · precio USD 70.74
- GD41: TIR 13.54% · duration 5.26 · paridad 62.0% · precio USD 62.03
- GD46: TIR 12.65% · duration 5.56 · paridad 64.3% · precio USD 58.48

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.47% mensual vs esperada 1.66%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.71% mensual vs 5.00% del último mes → cobertura barata.
- Brecha MEP/oficial 0.5%.
- Riesgo país 969 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 74781 VN | $ 79.791 | $ 209 |
| dollar_linked | D15E7 | 37 VN | $ 59.307 | $ 155 |
| tasa_fija | T31Y7 | 22608 VN | $ 29.922 | $ 78 |
| liquidez | CAUCION/FCI MM |  | $ 30.538 | $ 0 |

Paper trading: valor $ 401.583 sobre $ 400.000 aportados (+0.40%); mismos aportes en MEP: $ 388.709.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.47% mensual vs esperada 1.66%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.71% mensual vs 5.00% del último mes → cobertura barata.
- Brecha MEP/oficial 0.5%.
- Riesgo país 969 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 56085 VN | $ 59.843 | $ 156 |
| hard_dollar | AL30 | 48 VN | $ 39.336 | $ 103 |
| cedears_etf | EEM | 1 acciones | $ 20.940 | $ 131 |
| cedears_etf | SPY | 1 acciones | $ 21.540 | $ 135 |
| tasa_fija | T31Y7 | 15072 VN | $ 19.948 | $ 52 |
| liquidez | CAUCION/FCI MM |  | $ 37.817 | $ 0 |

Paper trading: valor $ 400.942 sobre $ 400.000 aportados (+0.24%); mismos aportes en MEP: $ 388.709.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.47% mensual vs esperada 1.66%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.71% mensual vs 5.00% del último mes → cobertura barata.
- Brecha MEP/oficial 0.5%.
- Riesgo país 969 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | XOM | 1 acciones | $ 28.560 | $ 178 |
| cedears | CVX | 1 acciones | $ 23.550 | $ 147 |
| cedears | PBR | 1 acciones | $ 29.480 | $ 184 |
| tasa_fija | T31Y7 | 22608 VN | $ 29.922 | $ 78 |
| acciones_arg | GGAL | 5 acciones | $ 23.112 | $ 144 |
| acciones_arg | BMA | 2 acciones | $ 17.860 | $ 112 |
| liquidez | CAUCION/FCI MM |  | $ 46.672 | $ 0 |

Paper trading: valor $ 392.439 sobre $ 400.000 aportados (-1.89%); mismos aportes en MEP: $ 388.709.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | rebote: Frenó la caída en 1.232,3 USD y rebotó en la semana (2026-11-30) | en la propuesta del perfil riesgoso (BMA, GGAL) | sí |
| Merval pesos | bajista: Perforó el soporte de 82.000-80.000 puntos (retroceso del 61,8%) (2026-11-25) | en la propuesta del perfil riesgoso (BMA, GGAL) | **no** |
| S&P 500 | rebote: Baja desde 7.844 hasta 6.882; desde ahí fuerte recuperación en curso (2026-11-30) | en la propuesta (SPY); momentum 12m +28% | sí |
| Nasdaq 100 | rebote: Frenó en 24.910 (máximo 31.360) y rebota (2026-11-30) | apto pero no propuesto; momentum 12m +29% | sí |
| Petróleo | neutral: WTI en 82,46 (2026-11-27) | en la propuesta (XOM, CVX, PBR); momentum 12m +57% | parcial |
| Bonos soberanos | cautela: El contexto internacional golpeó a la deuda soberana (2026-11-27) | en la propuesta moderada (AL30, TIR 17.8%) | **no** |
| Dólar (tipo de cambio) | alcista: Presión sobre el tipo de cambio por el contexto internacional (2026-11-27) | cobertura barata: el detector suma dollar linked | sí |

## Alertas

- [ALTA] NVDA · investigación oficial: Nvidia subpoenaed by DOJ in chip investigation
- [MEDIA] WMT · aranceles / sanciones: Trump Says “Don’t Let the Dummies Fool You” on Tariffs. Walmart Gets Until February
- [MEDIA] NVDA · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- [MEDIA] KO · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- [MEDIA] V · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- [MEDIA] CVX · créditos por ventas crecen 26 pp más que las ventas
- [MEDIA] AMZN · créditos por ventas crecen 45 pp más que las ventas
- [MEDIA] META · Piotroski F 3/7: fundamentos en deterioro
- [MEDIA] TSLA · emitió acciones: +19% en circulación
- [MEDIA] JNJ · margen neto cae 11.1 pp interanual
- [MEDIA] NVDA · ganancias con poca caja (accruals 18% del activo)
- [MEDIA] NVDA · créditos por ventas crecen 43 pp más que las ventas
- [MEDIA] NVDA · inventarios crecen 28 pp más que las ventas
- [MEDIA] BABA · Piotroski F 3/7: fundamentos en deterioro
- [MEDIA] YPFD · cobertura de intereses baja (1.6x)
- [MEDIA] YPFD · margen neto cae 16.6 pp interanual

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| BMA (Macro Bank Inc.) | 2024-12-31 20-F | – | 8% | – | último dato en la SEC: 2024-12-31 |
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 15.9 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PBR (Petrobras - Petroleo Brasileiro Sa) | 2025-06-30 20-F | 16.0% | 19% | – | ventas -14% interanual; último dato en la SEC: 2025-06-30 |
| XOM (Exxonmobil Holdings Corp) | 2026-09-30 10-Q | 10.2% | 15% | 16.9 | – |
- CVX: $1 Million in These 4 Berkshire Dividend Stocks Could Pay $20,650 a Year Tax-Free in a Roth IRA (Yahoo Finance, 2026-12-02)
- CVX: 3 Berkshire Stocks That Carry Buffett's Legacy Forward (Yahoo Finance, 2026-12-02)
- CVX: The Zacks Analyst Blog Highlights Chevron, Lam Research, BlackRock and Utah Medical (Yahoo Finance, 2026-12-02)
- PBR: NYSE Remembers Investing Icon Warren Buffett: NYSE Content Update (Yahoo Finance, 2026-12-02)
- PBR: Petrobras Eyes Logistics Expansion to Tap Brazil's Fuel Demand (Yahoo Finance, 2026-12-01)
- PBR: Brazil ties Venezuela's $1bn debt to energy deals as Petrobras eyes return (Yahoo Finance, 2026-12-02)
- XOM: Will ExxonMobil's Growth Strategy Boost Cash Flows Through 2030? (Yahoo Finance, 2026-12-02)
- XOM: Exxon's Windfall Oil Profits Reward Its CEO's Contrarian Bets (Yahoo Finance, 2026-12-01)
- XOM: Did Dividend Hike Just Shift ExxonMobil's (XOM) Investment Narrative? (Yahoo Finance, 2026-12-01)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +43.4% | +47.8% (SPY) | -17.6% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +79.2% | +73.4% (SPY) | -17.6% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +33.3% | +82.0% (igual peso del universo) | -56.3% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +43.4% | 22.6% | -17.6% | 1.92 | +47.8% | 1.66 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +31.8% | 21.7% | -27.4% | 1.47 | +47.8% | 1.66 |
| moderado_cedears_etf | 6m+12m / vol | +39.8% | 21.9% | -18.9% | 1.82 | +47.8% | 1.66 |
| moderado_cedears_etf | actual, top 5 | +58.7% | 19.9% | -13.6% | 2.95 | +73.4% | 2.21 |
| moderado_cedears_etf | actual, sin filtros | +42.9% | 24.2% | -16.3% | 1.77 | +47.8% | 1.66 |
| riesgoso_cedears | actual (12m) | +79.2% | 45.1% | -17.6% | 1.76 | +73.4% | 2.21 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +38.7% | 39.2% | -25.8% | 0.99 | +73.4% | 2.21 |
| riesgoso_cedears | 6m+12m / vol | +60.2% | 34.1% | -15.8% | 1.76 | +73.4% | 2.21 |
| riesgoso_cedears | actual, top 5 | +73.9% | 44.2% | -15.4% | 1.67 | +73.4% | 2.21 |
| riesgoso_cedears | actual, sin filtros | +81.2% | 45.5% | -17.6% | 1.79 | +73.4% | 2.21 |
| riesgoso_acciones_arg | actual (12m) | +33.3% | 63.1% | -56.3% | 0.53 | +82.0% | 1.32 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +15.4% | 51.6% | -65.0% | 0.3 | +82.0% | 1.32 |
| riesgoso_acciones_arg | 6m+12m / vol | +36.8% | 53.3% | -55.6% | 0.69 | +82.0% | 1.32 |
| riesgoso_acciones_arg | actual, top 5 | +42.3% | 55.9% | -57.5% | 0.76 | +82.0% | 1.32 |
| riesgoso_acciones_arg | actual, sin filtros | +35.5% | 57.5% | -57.3% | 0.62 | +82.0% | 1.32 |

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
- calendario_balances: ok (nasdaq, 212 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 20 con noticias); 19 errores
- alertas: ok (1 altas, 15 medias, 10 bajas)
- bcra_badlar_serie: ok
