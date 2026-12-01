# Detector de oportunidades — 2026-12-01

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.62
- Dólar oficial: 1625.0
- Dólar MEP: 1661.9
- Dólar CCL: 1751.3
- Riesgo país (pb): 960.0
- Inflación esperada mensual (%): 1.66
- Devaluación A3500 último mes (%): 4.43

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| T30A7 | 32.0% | TZXA7 | 2.58% | 2.12% |
| T31Y7 | 32.53% | TZXY7 | 3.8% | 2.06% |
| T30J7 | 33.2% | TZXY7 | 3.8% | 2.1% |

## Soberanos en dólares

- AL30: TIR 18.25% · duration 1.63 · paridad 77.0% · precio USD 49.25
- GD30: TIR 16.81% · duration 1.65 · paridad 78.5% · precio USD 50.25
- AL29: TIR 15.29% · duration 1.25 · paridad 84.6% · precio USD 50.76
- GD29: TIR 11.07% · duration 1.27 · paridad 88.7% · precio USD 53.2
- AE38: TIR 15.8% · duration 3.97 · paridad 66.4% · precio USD 66.4
- AL35: TIR 14.97% · duration 5.01 · paridad 63.0% · precio USD 63.0
- AL41: TIR 14.4% · duration 5.16 · paridad 59.6% · precio USD 59.64
- GD35: TIR 13.58% · duration 5.07 · paridad 67.0% · precio USD 66.98
- GD38: TIR 13.49% · duration 4.14 · paridad 72.1% · precio USD 72.06
- GD41: TIR 13.27% · duration 5.3 · paridad 62.8% · precio USD 62.81
- GD46: TIR 12.21% · duration 5.65 · paridad 65.7% · precio USD 59.75

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 2.09% mensual vs esperada 1.66%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.85% mensual vs 4.43% del último mes → cobertura barata.
- Brecha MEP/oficial 2.3%.
- Riesgo país 960 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T30A7 | 56884 VN | $ 79.791 | $ 209 |
| dollar_linked | D15E7 | 37 VN | $ 59.182 | $ 155 |
| cer | TZXA7 | 30223 VN | $ 39.894 | $ 104 |
| liquidez | CAUCION/FCI MM |  | $ 20.665 | $ 0 |

Paper trading: valor $ 401.490 sobre $ 400.000 aportados (+0.37%); mismos aportes en MEP: $ 390.683.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 2.09% mensual vs esperada 1.66%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.85% mensual vs 4.43% del último mes → cobertura barata.
- Brecha MEP/oficial 2.3%.
- Riesgo país 960 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T30A7 | 42663 VN | $ 59.843 | $ 156 |
| hard_dollar | AL30 | 48 VN | $ 39.163 | $ 102 |
| cedears_etf | EEM | 1 acciones | $ 21.060 | $ 132 |
| cedears_etf | SPY | 1 acciones | $ 21.480 | $ 134 |
| cer | TZXA7 | 15111 VN | $ 19.947 | $ 52 |
| liquidez | CAUCION/FCI MM |  | $ 37.930 | $ 0 |

Paper trading: valor $ 401.184 sobre $ 400.000 aportados (+0.30%); mismos aportes en MEP: $ 390.683.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 2.09% mensual vs esperada 1.66%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.85% mensual vs 4.43% del último mes → cobertura barata.
- Brecha MEP/oficial 2.3%.
- Riesgo país 960 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 23.400 | $ 146 |
| cedears | XOM | 1 acciones | $ 28.300 | $ 177 |
| cedears | PBR | 1 acciones | $ 29.540 | $ 184 |
| tasa_fija | T30A7 | 21331 VN | $ 29.921 | $ 78 |
| acciones_arg | GGAL | 5 acciones | $ 25.600 | $ 160 |
| acciones_arg | TRAN | 9 acciones | $ 24.120 | $ 151 |
| liquidez | CAUCION/FCI MM |  | $ 38.223 | $ 0 |

Paper trading: valor $ 394.396 sobre $ 400.000 aportados (-1.40%); mismos aportes en MEP: $ 390.683.

## Alertas

- [ALTA] NVDA · investigación oficial: California AG suggests he’ll call Jensen Huang to testify in Nvidia probe - CNN
- [ALTA] NVDA · investigación oficial: Nvidia CEO Jensen Huang’s Probe Takes Political Turn as House Intelligence Panel Gets Shut Out — Democrat - Benzinga
- [ALTA] NVDA · investigación oficial: Sen. Chuck Schumer demands answers on Nvidia-Trump ties and chip probe ahead of Huang’s congressional testimony - ANI News
- [ALTA] NVDA · investigación oficial: Rep. Jim Himes wants Nvidia probe to focus on Alice Huang - Quartz
- [MEDIA] AAPL · demandas: Apple Seeks to Expand Its OpenAI Trade Secrets Lawsuit - The Defiant
- [MEDIA] AAPL · demandas: Apple Seeks to Amend OpenAI Lawsuit with 481 Asserted Trade Secrets - Unite.AI
- [MEDIA] AAPL · demandas: Apple escalates OpenAI lawsuit, alleges ex-hardware VP cloned his work Mac before leaving - 9to5Mac
- [MEDIA] AAPL · demandas: OpenAI Files California Lawsuit Against Apple Over Trade Secret Theft And Supplier Blocking: 9 outlets compared - NewsCord
- [MEDIA] AMZN · demandas: Amazon Toread Steam Sauna Lawsuit Alleges Defective Device Caused Severe Second-Degree Burns - AboutLawsuits.com
- [MEDIA] TSLA · demandas: Tesla, Hertz and Uber sued over US$4.2 billion EV deal - Drive Tesla Canada
- [MEDIA] WMT · demandas: Judge weighs arguments over lawsuit against Walmart in Crocker family abuse case - WTOC
- [MEDIA] MSFT · rebaja de analistas: AMD's Dual Narrative: A 3.8% Rebound, a Downgrade, and Microsoft's Helios Endorsement - ad-hoc-news.de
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

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 15.6 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PBR (Petrobras - Petroleo Brasileiro Sa) | 2025-06-30 20-F | 16.0% | 19% | – | ventas -14% interanual; último dato en la SEC: 2025-06-30 |
| TRAN () | –  | – | – | – | – |
| XOM (Exxonmobil Holdings Corp) | 2026-09-30 10-Q | 10.2% | 15% | 16.6 | – |
- CVX: Sintana Energy confirms Chevron has begun drilling Nabba-1X well offshore Namibia (Yahoo Finance, 2026-12-01)
- CVX: Commencement of Drilling Operations on PEL 90 (Yahoo Finance, 2026-12-01)
- CVX: 4 Rock-Solid Energy Dividend Stocks Built to Fund Your Retirement (Yahoo Finance, 2026-11-30)
- GGAL: Galicia revela cuánto podría bajar la mora en 2027: el repunte que ve en préstamos - Bloomberg Línea (Bloomberg Línea, 2026-11-27)
- PBR: The 3 Highest-Yielding Dividend Stocks in Bridgewater’s Top Holdings (Yahoo Finance, 2026-11-30)
- PBR: Petrobras Stock And Oil Supply Signals That Could Shift Integrated Energy Shares (Yahoo Finance, 2026-11-30)
- TRAN: De un plan a 100 años a un crecimiento de dos dígitos: la fuerza impulsora detrás del gran avance de Ciudad Ho Chi Minh. - Vietnam.vn (Vietnam.vn, 2026-11-29)
- TRAN: Tran Cam Tu, miembro permanente del Comité Central del Partido, se reunió con el primer ministro laosiano Saleumxay Kommasith. - Vietnam.vn (Vietnam.vn, 2026-11-28)
- TRAN: Vietnam lidera la inversión extranjera en Laos, siendo el segundo mayor inversor en el país. - Vietnam.vn (Vietnam.vn, 2026-11-28)
- XOM: How Is ExxonMobil’s Stock Performance Compared to Other Oil & Gas Stocks (Yahoo Finance, 2026-11-27)
- XOM: XOM Boosts Angola Prospects With Kizomba Redevelopment & New Discovery (Yahoo Finance, 2026-11-27)
- XOM: Seven OPEC+ Producers End Meeting Without Disclosing 2027 Targets (Yahoo Finance, 2026-11-30)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-11-30 | +44.9% | +49.0% (SPY) | -17.6% |
| riesgoso_cedears | 2023-02-28 a 2026-11-30 | +82.3% | +75.2% (SPY) | -17.6% |
| riesgoso_acciones_arg | 2022-12-31 a 2026-11-30 | +36.2% | +92.2% (igual peso del universo) | -56.3% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +44.9% | 22.8% | -17.6% | 1.97 | +49.0% | 1.68 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +32.4% | 21.9% | -27.4% | 1.48 | +49.0% | 1.68 |
| moderado_cedears_etf | 6m+12m / vol | +40.6% | 22.1% | -18.9% | 1.84 | +49.0% | 1.68 |
| moderado_cedears_etf | actual, top 5 | +60.0% | 20.0% | -13.6% | 3.0 | +75.2% | 2.24 |
| moderado_cedears_etf | actual, sin filtros | +44.4% | 24.4% | -16.3% | 1.82 | +49.0% | 1.68 |
| riesgoso_cedears | actual (12m) | +82.3% | 45.5% | -17.6% | 1.81 | +75.2% | 2.24 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +40.6% | 39.5% | -25.8% | 1.03 | +75.2% | 2.24 |
| riesgoso_cedears | 6m+12m / vol | +63.2% | 34.3% | -15.8% | 1.84 | +75.2% | 2.24 |
| riesgoso_cedears | actual, top 5 | +76.6% | 44.6% | -15.4% | 1.72 | +75.2% | 2.24 |
| riesgoso_cedears | actual, sin filtros | +83.0% | 45.9% | -17.6% | 1.81 | +75.2% | 2.24 |
| riesgoso_acciones_arg | actual (12m) | +36.2% | 63.2% | -56.3% | 0.57 | +92.2% | 1.47 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +18.2% | 51.8% | -65.0% | 0.35 | +92.2% | 1.47 |
| riesgoso_acciones_arg | 6m+12m / vol | +40.3% | 53.4% | -55.6% | 0.76 | +92.2% | 1.47 |
| riesgoso_acciones_arg | actual, top 5 | +48.7% | 56.6% | -57.5% | 0.86 | +92.2% | 1.47 |
| riesgoso_acciones_arg | actual, sin filtros | +38.5% | 57.6% | -57.3% | 0.67 | +92.2% | 1.47 |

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
- calendario_balances: ok (nasdaq, 208 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 26 con noticias)
- alertas: ok (4 altas, 22 medias, 16 bajas)
- bcra_badlar_serie: ok
