# Detector de oportunidades — 2026-12-02

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.52
- Dólar oficial: 1630.0
- Dólar MEP: 1668.4
- Dólar CCL: 1752.6
- Riesgo país (pb): 985.0
- Inflación esperada mensual (%): 1.66
- Devaluación A3500 último mes (%): 5.0

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| T15E7 | 25.4% | X29E7 | -0.09% | 1.91% |
| S29E7 | 26.51% | X29E7 | -0.09% | 1.99% |
| S16F7 | 0.4% | X29E7 | -0.09% | 0.04% |
| S26F7 | 27.61% | X29E7 | -0.09% | 2.06% |
| T30A7 | 30.42% | TZXA7 | 2.71% | 2.01% |
| T31Y7 | 31.14% | TZXA7 | 2.71% | 2.06% |

## Soberanos en dólares

- GD30: TIR 16.0% · duration 1.65 · paridad 79.5% · precio USD 50.85
- GD38: TIR 14.24% · duration 4.08 · paridad 70.2% · precio USD 70.15
- GD35: TIR 14.16% · duration 5.04 · paridad 65.3% · precio USD 65.3
- GD41: TIR 13.73% · duration 5.24 · paridad 61.5% · precio USD 61.5
- GD46: TIR 12.64% · duration 5.56 · paridad 64.4% · precio USD 58.52

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.68% mensual vs esperada 1.66%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 1.19% mensual vs 5.00% del último mes → cobertura barata.
- Brecha MEP/oficial 2.4%.
- Riesgo país 985 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 65329 VN | $ 69.817 | $ 183 |
| tasa_fija | T31Y7 | 45164 VN | $ 59.842 | $ 156 |
| liquidez | CAUCION/FCI MM |  | $ 70.002 | $ 0 |

Paper trading: valor $ 401.686 sobre $ 400.000 aportados (+0.42%); mismos aportes en MEP: $ 392.211.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.68% mensual vs esperada 1.66%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 1.19% mensual vs 5.00% del último mes → cobertura barata.
- Brecha MEP/oficial 2.4%.
- Riesgo país 985 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 37331 VN | $ 39.896 | $ 104 |
| tasa_fija | T31Y7 | 30109 VN | $ 39.894 | $ 104 |
| liquidez | CAUCION/FCI MM |  | $ 120.001 | $ 0 |

Paper trading: valor $ 400.709 sobre $ 400.000 aportados (+0.18%); mismos aportes en MEP: $ 392.211.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.68% mensual vs esperada 1.66%: breakeven alineado con lo esperado → reparto neutral.
- Dollar linked: devaluación implícita 1.19% mensual vs 5.00% del último mes → cobertura barata.
- Brecha MEP/oficial 2.4%.
- Riesgo país 985 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | AMZN | 15 acciones | $ 47.138 | $ 294 |
| tasa_fija | T31Y7 | 22582 VN | $ 29.921 | $ 78 |
| liquidez | CAUCION/FCI MM |  | $ 122.569 | $ 0 |

Paper trading: valor $ 391.784 sobre $ 400.000 aportados (-2.05%); mismos aportes en MEP: $ 392.211.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | rebote: Frenó la caída en 1.232,3 USD y rebotó en la semana (2026-11-30) | no está en las propuestas | parcial |
| Merval pesos | bajista: Perforó el soporte de 82.000-80.000 puntos (retroceso del 61,8%) (2026-11-25) | no está en las propuestas | parcial |
| S&P 500 | rebote: Baja desde 7.844 hasta 6.882; desde ahí fuerte recuperación en curso (2026-11-30) | descartado (poca liquidez); momentum 12m +28% | **no** |
| Nasdaq 100 | rebote: Frenó en 24.910 (máximo 31.360) y rebota (2026-11-30) | descartado (poca liquidez); momentum 12m +29% | **no** |
| Petróleo | neutral: WTI en 82,46 (2026-11-27) | descartado (poca liquidez); momentum 12m +59% | parcial |
| Bonos soberanos | cautela: El contexto internacional golpeó a la deuda soberana (2026-11-27) | sin posición | parcial |
| Dólar (tipo de cambio) | alcista: Presión sobre el tipo de cambio por el contexto internacional (2026-11-27) | cobertura barata: el detector suma dollar linked | sí |

## Alertas

- [ALTA] AAPL · investigación oficial: Media Research Center renews call for FTC investigation into Apple News - Mezha.net
- [ALTA] NVDA · investigación oficial: DOJ Subpoenas Nvidia in Criminal Investigation Into Chip Smuggling to China - Law Commentary
- [ALTA] NVDA · investigación oficial: DOJ Sent Subpoenas to Nvidia for Help in Chip Smuggling Probes - Bloomberg.com
- [ALTA] NVDA · investigación oficial: Nvidia Shares Fall After Report of DOJ Subpoenas as Lawmakers Prepare Wider Chip Export Investigation - Yahoo Finance
- [ALTA] BABA · fraude / irregularidades contables: Alibaba faces a securities-fraud class action alleging it misrepresented export-control risks tied to Megaspeed. - Pluang
- [ALTA] NVDA · investigación oficial: California attorney general says he'll pursue Nvidia probe, with or without a Trump pardon for Jensen Huang - CBS News
- [ALTA] NVDA · investigación oficial: Rubio indicates ongoing probe into Nvidia chip diversion to Chinese entities - The Hill
- [ALTA] NVDA · investigación oficial: Marco Rubio Wants a Probe into Whether Nvidia Chips Got Diverted to China - Gizmodo
- [ALTA] BABA · investigación oficial: Megaspeed's $13.3-bn AI trail: China links, Alibaba deals, Nvidia chips and a widening US probe - The Times of India
- [ALTA] BABA · fraude / irregularidades contables: Securities Fraud Class Action Filed Against Alibaba Group Holding - The National Law Review
- [MEDIA] AAPL · demandas: Apple lawsuit claims OpenAI stole 481 trade secrets to power its hardware push: 'This is the tip of the iceberg' - Yahoo Finance
- [MEDIA] BRKB · demandas: California lawsuit accuses Berkshire Hathaway-owned truck stop company of gas price manipulation - KCRA
- [MEDIA] AAPL · demandas: U.S. banks lawsuit over Apple Pay fees remains class action case - AppleInsider
- [MEDIA] AAPL · demandas: Apple’s OpenAI Lawsuit Now Cites 481 Trade Secrets - shattered.io
- [MEDIA] AMZN · demandas: Perplexity fends off some claims in Amazon lawsuit over AI shopping agents - Reuters
- [MEDIA] AMZN · rebaja de analistas: Amazon's AWS Is Growing AT 39% YoY, But It Is Losing Market Share (Rating Downgrade) - Seeking Alpha
- [MEDIA] AMZN · demandas: Electric Heating Pad Lawsuit Alleges Amazon Sold Defective Product That Caused Third-Degree Burns - AboutLawsuits.com
- [MEDIA] WMT · demandas: Judge weighs arguments over lawsuit against Walmart in Crocker family abuse case - WTOC
- [MEDIA] AMZN · demandas: Amazon Toread Steam Sauna Lawsuit Alleges Defective Device Caused Severe Second-Degree Burns - AboutLawsuits.com
- [MEDIA] TSLA · demandas: Tesla, Hertz and Uber sued over US$4.2 billion EV deal - Drive Tesla Canada
- [MEDIA] CVX · rebaja de analistas: Chevron: Profit Levels Are Likely Peaking Despite Strong Production Numbers (Downgrade) - Seeking Alpha
- [MEDIA] NVDA · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- [MEDIA] KO · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- [MEDIA] V · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- [MEDIA] CVX · créditos por ventas crecen 26 pp más que las ventas

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AMZN (Amazon Com Inc) | 2026-09-30 10-Q | 16.9% | 22% | 21.3 | – |
- AMZN: Astera Labs Soars 18% in a Week. Is Amazon Selling Trainium to Outsiders Really That Good? (Yahoo Finance, 2026-12-02)
- AMZN: YieldMax® ETFs Announces Weekly Distributions for Group 2 ETFs (Yahoo Finance, 2026-12-02)
- AMZN: Prediction: This Move in 2027 Will Represent Amazon’s Next Big Thing (Yahoo Finance, 2026-12-02)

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
- calendario_balances: ok (nasdaq, 215 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 26 con noticias)
- alertas: ok (10 altas, 25 medias, 13 bajas)
- bcra_badlar_serie: ok
