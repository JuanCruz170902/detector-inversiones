# Detector de oportunidades — 2026-12-03

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.47
- Dólar oficial: 1645.0
- Dólar MEP: 1653.5
- Dólar CCL: 1742.9
- Riesgo país (pb): 969.0
- Inflación esperada mensual (%): 1.66
- Devaluación A3500 último mes (%): 4.72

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

- AL30: TIR 16.95% · duration 1.64 · paridad 78.4% · precio USD 50.19
- AL29: TIR 14.89% · duration 1.24 · paridad 85.0% · precio USD 51.02
- GD30: TIR 14.74% · duration 1.66 · paridad 80.9% · precio USD 51.8
- GD29: TIR 13.45% · duration 1.25 · paridad 86.4% · precio USD 51.83
- AE38: TIR 16.37% · duration 3.92 · paridad 65.2% · precio USD 65.2
- AL35: TIR 15.17% · duration 4.99 · paridad 62.5% · precio USD 62.5
- AL41: TIR 14.74% · duration 5.12 · paridad 58.8% · precio USD 58.77
- GD38: TIR 13.94% · duration 4.1 · paridad 71.0% · precio USD 70.95
- GD35: TIR 13.91% · duration 5.05 · paridad 66.0% · precio USD 66.05
- GD41: TIR 13.42% · duration 5.27 · paridad 62.4% · precio USD 62.4
- GD46: TIR 12.62% · duration 5.56 · paridad 64.5% · precio USD 58.6

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.47% mensual vs esperada 1.66%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.85% mensual vs 4.72% del último mes → cobertura barata.
- Brecha MEP/oficial 0.5%.
- Riesgo país 969 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 74781 VN | $ 79.791 | $ 209 |
| dollar_linked | D15E7 | 37 VN | $ 59.330 | $ 155 |
| tasa_fija | T31Y7 | 22608 VN | $ 29.922 | $ 78 |
| liquidez | CAUCION/FCI MM |  | $ 30.515 | $ 0 |

Paper trading: valor $ 400.961 sobre $ 400.000 aportados (+0.24%); mismos aportes en MEP: $ 388.709.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.47% mensual vs esperada 1.66%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.85% mensual vs 4.72% del último mes → cobertura barata.
- Brecha MEP/oficial 0.5%.
- Riesgo país 969 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cer | X29E7 | 56085 VN | $ 59.843 | $ 156 |
| hard_dollar | AL30 | 47 VN | $ 39.090 | $ 102 |
| cedears_etf | SPY | 1 acciones | $ 21.600 | $ 135 |
| cedears_etf | EEM | 1 acciones | $ 21.200 | $ 132 |
| tasa_fija | T31Y7 | 15072 VN | $ 19.948 | $ 52 |
| liquidez | CAUCION/FCI MM |  | $ 37.741 | $ 0 |

Paper trading: valor $ 401.355 sobre $ 400.000 aportados (+0.34%); mismos aportes en MEP: $ 388.709.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.47% mensual vs esperada 1.66%: el mercado descuenta MENOS inflación de la esperada → conviene CER.
- Dollar linked: devaluación implícita 1.85% mensual vs 4.72% del último mes → cobertura barata.
- Brecha MEP/oficial 0.5%.
- Riesgo país 969 pb.

Propuesta para $ 200.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| cedears | CVX | 1 acciones | $ 23.260 | $ 145 |
| cedears | XOM | 1 acciones | $ 28.220 | $ 176 |
| cedears | PBR | 1 acciones | $ 28.880 | $ 180 |
| tasa_fija | T31Y7 | 22608 VN | $ 29.922 | $ 78 |
| acciones_arg | GGAL | 5 acciones | $ 22.988 | $ 144 |
| acciones_arg | TRAN | 9 acciones | $ 25.538 | $ 159 |
| liquidez | CAUCION/FCI MM |  | $ 40.310 | $ 0 |

Paper trading: valor $ 390.902 sobre $ 400.000 aportados (-2.27%); mismos aportes en MEP: $ 388.709.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | rebote: Frenó la caída en 1.232,3 USD y rebotó en la semana (2026-11-30) | alertas de país: Reservas del BCRA caen -6.2% en un mes (US$ 47,434 M) | **no** |
| Merval pesos | bajista: Perforó el soporte de 82.000-80.000 puntos (retroceso del 61,8%) (2026-11-25) | alertas de país: Reservas del BCRA caen -6.2% en un mes (US$ 47,434 M) | sí |
| S&P 500 | rebote: Baja desde 7.844 hasta 6.882; desde ahí fuerte recuperación en curso (2026-11-30) | en la propuesta (SPY); momentum 12m +31% | sí |
| Nasdaq 100 | rebote: Frenó en 24.910 (máximo 31.360) y rebota (2026-11-30) | apto pero no propuesto; momentum 12m +31% | sí |
| Petróleo | neutral: WTI en 82,46 (2026-11-27) | en la propuesta (XOM, CVX, PBR); momentum 12m +60% | parcial |
| Bonos soberanos | cautela: El contexto internacional golpeó a la deuda soberana (2026-11-27) | en la propuesta moderada (AL30, TIR 16.95%) | **no** |
| Dólar (tipo de cambio) | alcista: Presión sobre el tipo de cambio por el contexto internacional (2026-11-27) | cobertura barata: el detector suma dollar linked | sí |

## Alertas

- [ALTA] NVDA · investigación oficial: Will Democrats Broaden the Nvidia Probe? - The American Prospect
- [ALTA] NVDA · investigación oficial: Trump defends Nvidia CEO Huang, says probe must not undermine US chip dominance - Anadolu Ajansı
- [ALTA] AMD · fraude / irregularidades contables: Advanced Micro Devices, Inc. Investigation Continues: Investors May Contact Kirby McInerney LLP, a Securities Fraud Law Firm, If You Lost Money On Your AMD Investments - TMX Newsfile
- [ALTA] NVDA · investigación oficial: Nvidia subpoenaed by Justice Department in alleged AI chip smuggling probe: Sources - ABC News - Breaking News, Latest News and Videos
- [ALTA] BABA · fraude / irregularidades contables: Alibaba faces a securities-fraud class action alleging it misrepresented export-control risks tied to Megaspeed. - Pluang
- [ALTA] BABA · investigación oficial: Megaspeed's $13.3-bn AI trail: China links, Alibaba deals, Nvidia chips and a widening US probe - The Times of India
- [ALTA] BABA · fraude / irregularidades contables: BABA Shareholder Notice: Alibaba Investors that Suffered Losses are Reminded of the January 19 Deadline in the Pending Securities Fraud Class Action - PR Newswire
- [MEDIA] AAPL · demandas: Quinn Emanuel secures pro hac vice admission for OpenAI counsel in Apple lawsuit - ETLegalWorld
- [MEDIA] KO · demandas: The reason why Oasis were sued by Coca-Cola - Far Out Magazine
- [MEDIA] JNJ · rebaja de analistas: Johnson & Johnson: Now May Be The Time To Ring The Register On This Dividend King (Rating Downgrade) - Seeking Alpha
- [MEDIA] AR · Reservas del BCRA caen -6.2% en un mes (US$ 47,434 M) (afecta: AE38, AL29, AL30, AL35, AL41, ALUA, BBAR, BMA, BYMA, CEPU, COME, CRES, EDN, GD30, GD46, GGAL, LOMA, MELI, MIRG, PAMP, SUPV, TGNO4, TGSU2, TRAN, TXAR, VALO, YPFD)
- [MEDIA] AAPL · demandas: Apple lawsuit claims OpenAI stole 481 trade secrets to power its hardware push: 'This is the tip of the iceberg' - Yahoo Finance
- [MEDIA] MSFT · demandas: Lieff Cabraser and Co-Counsel Announce Federal Class Action Lawsuit for Data Center Harms Against Microsoft, Nebius, and DataOne – Lieff Cabraser - Lieff Cabraser
- [MEDIA] AMZN · demandas: Heated Insoles Burn Lawsuit Claims Amazon Sold Defective Lithium-Ion Battery-Powered Foot Warmers - AboutLawsuits.com
- [MEDIA] AMD · demandas: ROSEN, NATIONALLY REGARDED INVESTOR COUNSEL, Encourages Advanced Micro Devices, Inc. Investors to Inquire About Securities Class Action Investigation - AMD - TMX Newsfile
- [MEDIA] WMT · demandas: Coachella Valley Music Festival files lawsuit against 'serial infringer' Walmart: docs - WKRC
- [MEDIA] BRKB · demandas: California lawsuit accuses Berkshire Hathaway-owned truck stop company of gas price manipulation - KCRA
- [MEDIA] BRKB · demandas: Ticker: Google faces lawsuit over AI in schools; Little change expected at Berkshire Hathaway - Boston Herald
- [MEDIA] AAPL · demandas: Apple’s OpenAI Lawsuit Now Cites 481 Trade Secrets - shattered.io
- [MEDIA] AAPL · demandas: Apple Seeks to Amend OpenAI Lawsuit with 481 Asserted Trade Secrets - Unite.AI
- [MEDIA] AAPL · demandas: Apple Seeks to Expand Its OpenAI Trade Secrets Lawsuit - The Defiant
- [MEDIA] AMZN · demandas: Perplexity fends off some claims in Amazon lawsuit over AI shopping agents - Reuters
- [MEDIA] WMT · demandas: Judge weighs arguments over lawsuit against Walmart in Crocker family abuse case - WTOC
- [MEDIA] NVDA · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- [MEDIA] KO · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)

## Empresas en las propuestas

| Empresa | Datos hasta | Margen neto | ROE | P/E | Alertas |
|---|---|---|---|---|---|
| CVX (Chevron Corp) | 2026-09-30 10-Q | 11.6% | 14% | 15.6 | – |
| GGAL (Grupo Financiero Galicia Sa) | 2025-03-31 6-K | – | 23% | – | último dato en la SEC: 2025-03-31 |
| PBR (Petrobras - Petroleo Brasileiro Sa) | 2025-06-30 20-F | 16.0% | 19% | – | ventas -14% interanual; último dato en la SEC: 2025-06-30 |
| TRAN () | –  | – | – | – | – |
| XOM (Exxonmobil Holdings Corp) | 2026-09-30 10-Q | 10.2% | 15% | 16.6 | – |
- CVX: Sintana Energy eyes 2027 exploration catalysts across Namibia, Uruguay and Angola (Yahoo Finance, 2026-12-03)
- CVX: Chevron Cuts U.S. Shale Spending as Overseas Oil Investment Surges (Yahoo Finance, 2026-12-03)
- CVX: Air Products and Chemicals or Chevron: The One Dividend Stock I’d Hold for the Next 20 Years (Yahoo Finance, 2026-12-03)
- PBR: NYSE Remembers Investing Icon Warren Buffett: NYSE Content Update (Yahoo Finance, 2026-12-02)
- PBR: Petrobras Eyes Logistics Expansion to Tap Brazil's Fuel Demand (Yahoo Finance, 2026-12-01)
- PBR: Weatherford Expands Subsea Intervention Contract with Petrobras (Yahoo Finance, 2026-12-03)
- TRAN: Gráfico de acciones interactivo de Nasdaq US Benchmark Marine Tran(^NQUSB50206030) - Yahoo (Yahoo, 2026-12-01)
- TRAN: Deportes del Ejército: El éxito gracias a una preparación minuciosa. - Vietnam.vn (Vietnam.vn, 2026-12-02)
- TRAN: Mensaje del Presidente de la Asamblea Nacional, Tran Thanh Man: Pasemos inmediatamente de la revisión a la solución de los obstáculos legales. - Vietnam.vn (Vietnam.vn, 2026-12-03)
- XOM: Which Funds With Oil And Gas Exposure Fit The Iran Oil Risk? (Yahoo Finance, 2026-12-02)
- XOM: Will ExxonMobil's Growth Strategy Boost Cash Flows Through 2030? (Yahoo Finance, 2026-12-02)
- XOM: Oil Prices Stay Elevated: Will ExxonMobil's Upstream Benefit? (Yahoo Finance, 2026-12-03)

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +43.4% | +47.8% (SPY) | -17.6% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +79.5% | +73.5% (SPY) | -17.6% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +33.3% | +82.2% (igual peso del universo) | -56.3% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +43.4% | 22.6% | -17.6% | 1.92 | +47.8% | 1.66 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +31.9% | 21.6% | -27.4% | 1.47 | +47.8% | 1.66 |
| moderado_cedears_etf | 6m+12m / vol | +39.9% | 21.9% | -18.9% | 1.82 | +47.8% | 1.66 |
| moderado_cedears_etf | actual, top 5 | +58.7% | 19.9% | -13.6% | 2.95 | +73.5% | 2.21 |
| moderado_cedears_etf | actual, sin filtros | +42.9% | 24.2% | -16.3% | 1.78 | +47.8% | 1.66 |
| riesgoso_cedears | actual (12m) | +79.5% | 45.1% | -17.6% | 1.76 | +73.5% | 2.21 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +39.1% | 39.2% | -25.8% | 1.0 | +73.5% | 2.21 |
| riesgoso_cedears | 6m+12m / vol | +60.6% | 34.0% | -15.8% | 1.78 | +73.5% | 2.21 |
| riesgoso_cedears | actual, top 5 | +73.9% | 44.2% | -15.4% | 1.67 | +73.5% | 2.21 |
| riesgoso_cedears | actual, sin filtros | +81.0% | 45.5% | -17.6% | 1.78 | +73.5% | 2.21 |
| riesgoso_acciones_arg | actual (12m) | +33.3% | 63.1% | -56.3% | 0.53 | +82.2% | 1.32 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +15.7% | 51.6% | -65.0% | 0.3 | +82.2% | 1.32 |
| riesgoso_acciones_arg | 6m+12m / vol | +36.8% | 53.3% | -55.6% | 0.69 | +82.2% | 1.32 |
| riesgoso_acciones_arg | actual, top 5 | +42.4% | 55.9% | -57.5% | 0.76 | +82.2% | 1.32 |
| riesgoso_acciones_arg | actual, sin filtros | +35.6% | 57.5% | -57.3% | 0.62 | +82.2% | 1.32 |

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
- calendario_balances: ok (nasdaq, 190 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 29 con noticias)
- alertas: ok (7 altas, 30 medias, 12 bajas)
- bcra_badlar_serie: ok
