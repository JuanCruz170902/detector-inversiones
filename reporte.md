# Detector de oportunidades — 2026-12-04

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.5
- Dólar oficial: 1645.0
- Dólar MEP: 1662.3
- Dólar CCL: 1750.6
- Riesgo país (pb): 984.0
- Inflación esperada mensual (%): 1.66
- Devaluación A3500 último mes (%): 4.53

## Curva en pesos: inflación implícita

| Tasa fija | TEA | CER | TIR real | Inflación implícita mensual |
|---|---|---|---|---|
| T15E7 | 28.19% | X29E7 | 1.64% | 1.95% |
| S29E7 | 29.2% | X29E7 | 1.64% | 2.02% |
| S16F7 | 29.64% | X29E7 | 1.64% | 2.05% |
| S26F7 | 29.99% | X29E7 | 1.64% | 2.07% |
| T30A7 | 31.85% | TZXA7 | 4.49% | 1.96% |
| T31Y7 | 32.76% | TZXY7 | 4.52% | 2.01% |
| T30J7 | 33.19% | TZX27 | 4.1% | 2.07% |
| S16L7 | 34.09% | TZX27 | 4.1% | 2.13% |
| TY30P | 32.04% | TXMJ0 | 7.57% | 1.72% |

## Soberanos en dólares

- GD30: TIR 14.77% · duration 1.66 · paridad 80.9% · precio USD 51.8
- GD38: TIR 13.95% · duration 4.1 · paridad 71.0% · precio USD 70.95
- GD35: TIR 13.91% · duration 5.04 · paridad 66.0% · precio USD 66.05
- GD41: TIR 13.43% · duration 5.27 · paridad 62.4% · precio USD 62.4
- GD46: TIR 12.62% · duration 5.56 · paridad 64.5% · precio USD 58.6

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 2.03% mensual vs esperada 1.66%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.43% mensual vs 4.53% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 984 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 60447 VN | $ 79.790 | $ 209 |
| cer | TZXA7 | 30315 VN | $ 39.895 | $ 104 |
| liquidez | CAUCION/FCI MM |  | $ 80.002 | $ 0 |

Paper trading: valor $ 400.989 sobre $ 400.000 aportados (+0.25%); mismos aportes en MEP: $ 390.777.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 2.03% mensual vs esperada 1.66%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.43% mensual vs 4.53% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 984 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 45335 VN | $ 59.842 | $ 156 |
| cer | TZXA7 | 15157 VN | $ 19.947 | $ 52 |
| liquidez | CAUCION/FCI MM |  | $ 120.003 | $ 0 |

Paper trading: valor $ 401.483 sobre $ 400.000 aportados (+0.37%); mismos aportes en MEP: $ 390.777.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 2.03% mensual vs esperada 1.66%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 1.43% mensual vs 4.53% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 984 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | AAPL | 1 acciones | $ 30.400 | $ 190 |
| tasa_fija | T31Y7 | 22667 VN | $ 29.920 | $ 78 |
| liquidez | CAUCION/FCI MM |  | $ 139.411 | $ 0 |

Paper trading: valor $ 391.093 sobre $ 400.000 aportados (-2.23%); mismos aportes en MEP: $ 390.777.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | alcista: Precios de activos argentinos rezagados frente a la macro, con oficialismo competitivo para 2027 (2026-12-04) | alertas de país: Reservas del BCRA caen -6.2% en un mes (US$ 47,434 M) | **no** |
| Merval pesos | bajista: Perforó el soporte de 82.000-80.000 puntos (retroceso del 61,8%) (2026-11-25) | alertas de país: Reservas del BCRA caen -6.2% en un mes (US$ 47,434 M) | sí |
| S&P 500 | rebote: Baja desde 7.844 hasta 6.882; desde ahí fuerte recuperación en curso (2026-11-30) | descartado (poca liquidez); momentum 12m +32% | **no** |
| Nasdaq 100 | rebote: Frenó en 24.910 (máximo 31.360) y rebota (2026-11-30) | descartado (poca liquidez); momentum 12m +33% | **no** |
| Petróleo | neutral: WTI en 82,46 (2026-11-27) | descartado (poca liquidez); momentum 12m +62% | parcial |
| Bonos soberanos | alcista: Ve divergencia entre el riesgo país y la fortaleza macro; la mejora política refuerza la tesis (2026-12-04) | sin posición | parcial |
| Dólar (tipo de cambio) | alcista: Presión sobre el tipo de cambio por el contexto internacional (2026-11-27) | cobertura barata: el detector suma dollar linked | sí |

## Alertas

- [ALTA] NVDA · investigación oficial: What a Threatened DOJ Probe of Jensen Huang Could Mean for Nvidia Stock - 24/7 Wall St.
- [ALTA] NVDA · investigación oficial: Where is Alice Huang amid Nvidia CEO Jensen Huang’s congressional probe? - NewsNation
- [ALTA] META · investigación oficial: EU Escalates Meta Probe Over AI Scams on Facebook, Instagram - Bloomberg.com
- [ALTA] AMD · fraude / irregularidades contables: Advanced Micro Devices, Inc. Investigation Continues: Investors May Contact Kirby McInerney LLP, a Securities Fraud Law Firm, If You Lost Money On Your AMD Investments - TMX Newsfile
- [ALTA] NVDA · investigación oficial: Nvidia subpoenaed by Justice Department in alleged AI chip smuggling probe: Sources - ABC News - Breaking News, Latest News and Videos
- [ALTA] BABA · fraude / irregularidades contables: Alibaba faces a securities-fraud class action alleging it misrepresented export-control risks tied to Megaspeed. - Pluang
- [MEDIA] KO · rebaja de analistas: Coca-Cola downgraded by Deutsche Bank with a new price target - Quantisnow
- [MEDIA] KO · rebaja de analistas: Coca-Cola European Partners downgraded by Citigroup - Quantisnow
- [MEDIA] WMT · aranceles / sanciones: Walmart cut prices, TJX funded bonuses: How 19 companies are spending their Trump tariff refunds
- [MEDIA] AR · Reservas del BCRA caen -6.2% en un mes (US$ 47,434 M) (afecta: AE38, AL29, AL30, AL35, AL41, ALUA, BBAR, BMA, BYMA, CEPU, COME, CRES, EDN, GD30, GD46, GGAL, LOMA, MELI, MIRG, PAMP, SUPV, TGNO4, TGSU2, TRAN, TXAR, VALO, YPFD)
- [MEDIA] AAPL · demandas: Apple's lawsuit against leaker Jon Prosser could extend into 2028 without trial - AppleInsider
- [MEDIA] AAPL · demandas: Quinn Emanuel secures pro hac vice admission for OpenAI counsel in Apple lawsuit - ETLegalWorld
- [MEDIA] MSFT · demandas: Microsoft faces lawsuit over noise and property impacts at New Jersey data center - Traders Union
- [MEDIA] TSLA · rebaja de analistas: Tesla: Rating Downgrade Amid SpaceX Merger Uncertainties (NASDAQ:TSLA) - Seeking Alpha
- [MEDIA] KO · demandas: The reason why Oasis were sued by Coca-Cola - Far Out Magazine
- [MEDIA] JNJ · rebaja de analistas: Johnson & Johnson: Now May Be The Time To Ring The Register On This Dividend King (Rating Downgrade) - Seeking Alpha
- [MEDIA] AAPL · demandas: Apple lawsuit claims OpenAI stole 481 trade secrets to power its hardware push: 'This is the tip of the iceberg' - Yahoo Finance
- [MEDIA] AAPL · demandas: Apple AirTag Stalking Lawyers to Seek Leadership Positions in Recently Formed MDL - AboutLawsuits.com
- [MEDIA] MSFT · demandas: Lieff Cabraser and Co-Counsel Announce Federal Class Action Lawsuit for Data Center Harms Against Microsoft, Nebius, and DataOne – Lieff Cabraser - Lieff Cabraser
- [MEDIA] AMZN · demandas: Heated Insoles Burn Lawsuit Claims Amazon Sold Defective Lithium-Ion Battery-Powered Foot Warmers - AboutLawsuits.com
- [MEDIA] AMZN · regulación / multas: Amazon E-Book Antitrust Class Certification Recommended - openclassactions.com
- [MEDIA] WMT · demandas: Coachella Valley Music Festival files lawsuit against 'serial infringer' Walmart: docs - WKRC
- [MEDIA] BRKB · demandas: California lawsuit accuses Berkshire Hathaway-owned truck stop company of gas price manipulation - KCRA
- [MEDIA] BRKB · demandas: Ticker: Google faces lawsuit over AI in schools; Little change expected at Berkshire Hathaway - Boston Herald
- [MEDIA] AMZN · demandas: Perplexity fends off some claims in Amazon lawsuit over AI shopping agents - Reuters

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| AAPL (Apple Inc.) | 2026-09-26 10-K | 27.6% | 118% | 38.8 | – |
- AAPL: Apple and Nvidia Can't Make Their Chips Without This Foundry Company. Here's Why Its Stock Could Soar. (Yahoo Finance, 2026-12-04)
- AAPL: Own Apple Stock? What Should You Be Watching Now? (Yahoo Finance, 2026-12-04)
- AAPL: Post-Quantum Calls for Immediate Deployment of Quantum-Safe Security as AI Advances Accelerate Cryptographic Threats (Yahoo Finance, 2026-12-04)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +43.5% | +47.7% (SPY) | -17.6% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +78.8% | +73.4% (SPY) | -17.6% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +32.2% | +81.4% (igual peso del universo) | -56.7% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +43.5% | 22.6% | -17.6% | 1.93 | +47.7% | 1.65 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +31.8% | 21.7% | -27.4% | 1.47 | +47.7% | 1.65 |
| moderado_cedears_etf | 6m+12m / vol | +39.8% | 21.9% | -18.9% | 1.82 | +47.7% | 1.65 |
| moderado_cedears_etf | actual, top 5 | +58.7% | 19.9% | -13.6% | 2.95 | +73.4% | 2.21 |
| moderado_cedears_etf | actual, sin filtros | +42.9% | 24.2% | -16.3% | 1.78 | +47.7% | 1.65 |
| riesgoso_cedears | actual (12m) | +78.8% | 45.1% | -17.6% | 1.75 | +73.4% | 2.21 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +38.9% | 39.2% | -25.8% | 0.99 | +73.4% | 2.21 |
| riesgoso_cedears | 6m+12m / vol | +60.3% | 34.1% | -15.8% | 1.77 | +73.4% | 2.21 |
| riesgoso_cedears | actual, top 5 | +73.6% | 44.2% | -15.4% | 1.66 | +73.4% | 2.21 |
| riesgoso_cedears | actual, sin filtros | +81.8% | 45.4% | -17.6% | 1.8 | +73.4% | 2.21 |
| riesgoso_acciones_arg | actual (12m) | +32.2% | 63.1% | -56.7% | 0.51 | +81.4% | 1.3 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +15.4% | 51.6% | -65.0% | 0.3 | +81.4% | 1.3 |
| riesgoso_acciones_arg | 6m+12m / vol | +36.8% | 53.3% | -55.6% | 0.69 | +81.4% | 1.3 |
| riesgoso_acciones_arg | actual, top 5 | +41.2% | 55.9% | -57.9% | 0.74 | +81.4% | 1.3 |
| riesgoso_acciones_arg | actual, sin filtros | +34.4% | 57.5% | -57.6% | 0.6 | +81.4% | 1.3 |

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
- calendario_balances: ok (nasdaq, 157 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 26 con noticias); 1 errores
- alertas: ok (6 altas, 31 medias, 17 bajas)
- bcra_badlar_serie: ok
