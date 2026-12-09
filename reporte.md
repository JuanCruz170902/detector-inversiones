# Detector de oportunidades — 2026-12-09

> Herramienta personal de análisis. No es asesoramiento financiero.

## Contexto macro

- Inflación último mes (%): 2.2
- TNA plazo fijo prom. (%): 20.59
- Dólar oficial: 1645.0
- Dólar MEP: 1662.9
- Dólar CCL: 1749.1
- Riesgo país (pb): 898.0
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

- AL30: TIR 16.16% · duration 1.63 · paridad 79.5% · precio USD 50.88
- AE38: TIR 15.76% · duration 3.95 · paridad 66.7% · precio USD 66.72
- AL35: TIR 14.86% · duration 4.99 · paridad 63.5% · precio USD 63.49
- AL41: TIR 14.38% · duration 5.14 · paridad 59.9% · precio USD 59.85
- GD30: TIR 13.97% · duration 1.66 · paridad 82.0% · precio USD 52.5
- AL29: TIR 13.76% · duration 1.23 · paridad 86.3% · precio USD 51.76
- GD35: TIR 13.46% · duration 5.05 · paridad 67.5% · precio USD 67.52
- GD38: TIR 13.39% · duration 4.13 · paridad 72.5% · precio USD 72.52
- GD41: TIR 13.01% · duration 5.31 · paridad 63.8% · precio USD 63.76
- GD29: TIR 12.99% · duration 1.24 · paridad 87.0% · precio USD 52.2
- GD46: TIR 11.77% · duration 5.71 · paridad 67.4% · precio USD 61.25

## Perfil conservador

Preservar poder de compra en pesos con riesgo bajo. Sin acciones.

- Inflación implícita 1.98% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 2.00% mensual vs 6.04% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 898 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 45131 VN | $ 59.952 | $ 48 |
| cer | TZXM7 | 12490 VN | $ 29.976 | $ 24 |
| liquidez | CAUCION/FCI MM |  | $ 60.000 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 404.772 sobre $ 400.000 aportados (+1.19%); mismos aportes en MEP: $ 390.918.

## Perfil moderado

Mayormente renta fija, con una parte en dólares y CEDEARs de índices.

- Inflación implícita 1.98% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 2.00% mensual vs 6.04% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 898 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 33848 VN | $ 44.964 | $ 36 |
| liquidez | CAUCION/FCI MM |  | $ 105.000 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 402.818 sobre $ 400.000 aportados (+0.70%); mismos aportes en MEP: $ 390.918.

## Perfil riesgoso

Busca retorno en renta variable; acepta caídas fuertes.

- Inflación implícita 1.98% mensual vs esperada 1.77%: el mercado descuenta MÁS inflación de la esperada → conviene tasa fija.
- Dollar linked: devaluación implícita 2.00% mensual vs 6.04% del último mes → cobertura barata.
- Brecha MEP/oficial 1.1%.
- Riesgo país 898 pb.

Propuesta para $ 150.000:

| Bucket | Instrumento | Cantidad | Monto | Costo |
|---|---|---|---|---|
| tasa_fija | T31Y7 | 16924 VN | $ 22.482 | $ 18 |
| liquidez | CAUCION/FCI MM |  | $ 127.500 | $ 0 |

Abono mensual del broker (IEB+ (suscripción, sin comisión por operación)): $ 3.025 (≈2.0% del aporte), aparte de la propuesta.

Paper trading: valor $ 390.600 sobre $ 400.000 aportados (-2.35%); mismos aportes en MEP: $ 390.918.

## Especialistas de IEB vs detector

| Activo | IEB | Detector | ¿Coinciden? |
|---|---|---|---|
| Merval USD (CCL) | alcista: Precios de activos argentinos rezagados frente a la macro, con oficialismo competitivo para 2027 (2026-12-04) | alertas de país: El dólar oficial subió 6.0% en el último mes | **no** |
| S&P 500 | rebote: Baja desde 7.844 hasta 6.882; desde ahí fuerte recuperación en curso (2026-11-30) | descartado (poca liquidez); momentum 12m +26% | **no** |
| Nasdaq 100 | rebote: Frenó en 24.910 (máximo 31.360) y rebota (2026-11-30) | descartado (poca liquidez); momentum 12m +24% | **no** |
| Bonos soberanos | alcista: Ve divergencia entre el riesgo país y la fortaleza macro; la mejora política refuerza la tesis (2026-12-04) | sin posición | parcial |

## Alertas

- [ALTA] NVDA · investigación oficial: Rounds zeroes in on Commerce Department in Nvidia probe - Semafor
- [ALTA] NVDA · investigación oficial: Watch Toomey Says Nvidia Probe Has ‘A Long Way to Go’ - Bloomberg
- [ALTA] AAPL · investigación oficial: Regulators Probe Privacy Implications of Apple Watch's Siri AI Recaps - PCMag UK
- [ALTA] MSFT · investigación oficial: Dutch Organizations Petition Dutch Gov’t to Probe Microsoft’s Work with Israel - Democracy Now!
- [ALTA] NVDA · investigación oficial: Nvidia stock closes lower after company opens probe into CEO Jensen Huang - ABC News - Breaking News, Latest News and Videos
- [ALTA] WMT · fraude / irregularidades contables: Six face Florida fraud charges involving fake SNAP, EBT cards at Walmart - Florida Today
- [ALTA] WMT · fraude / irregularidades contables: Uthmeier announces charges against 6 in Walmart, Sam’s Club EBT fraud scheme - Florida’s Voice
- [ALTA] WMT · fraude / irregularidades contables: Florida AG: 6 charged in fraud scheme involving fake EBT cards at Walmart - WFLA
- [ALTA] WMT · fraude / irregularidades contables: Florida AG: 6 arrested in EBT fraud scheme using counterfeit cards at Walmart, Sam’s Club - News4JAX
- [ALTA] AAPL · investigación oficial: State Attorneys General Launch Probe Into Apple Watch’s Always-Listening AI Features - Gadget Review
- [MEDIA] NVDA · demandas: Nvidia faces shareholder class-action lawsuit over CEO rehiring and alleged concealed affairs - KTVU
- [MEDIA] NVDA · posible salida del CEO / CFO (verificar; si es oficial aparece en el 8-K): NVIDIA CEO resigns after affair - Hope College
- [MEDIA] BABA · demandas: A securities lawsuit alleges Alibaba misled inv... - Pluang
- [MEDIA] BR · El real brasileño se debilita: +3.7% en 5 ruedas, +3.8% en un mes (afecta: EEM, EWZ, MELI, PBR)
- [MEDIA] MX · El peso mexicano se debilita: +1.6% en 5 ruedas, +7.2% en un mes (afecta: MELI, WMT)
- [MEDIA] AR · El dólar oficial subió 6.0% en el último mes (afecta: AE38, AL29, AL30, AL35, AL41, ALUA, BBAR, BMA, BYMA, CEPU, COME, CRES, EDN, GD30, GD46, GGAL, LOMA, MELI, MIRG, PAMP, SUPV, TGNO4, TGSU2, TRAN, TXAR, VALO, YPFD)
- [MEDIA] META · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- [MEDIA] AMD · Renuncia o salida de un director o ejecutivo (8-K ítem 5.02)
- [MEDIA] AAPL · demandas: Apple accused of scanning physical books for AI training in US copyright lawsuit - The Bookseller
- [MEDIA] AAPL · demandas: Federal Appeals Court Rejects Apple's Challenge to Class Certification of Antitrust Lawsuit Brought by 3 CUs - Credit Union Daily
- [MEDIA] MSFT · regulación / multas: EU antitrust investigation concludes Microsoft and Amazon are "gatekeepers" - Data Center Dynamics
- [MEDIA] GOOGL · rebaja de analistas: Alphabet: The House Doesn't Always Win (Rating Downgrade) (NASDAQ:GOOG) - Seeking Alpha
- [MEDIA] GOOGL · demandas: A lawsuit alleges Alphabet’s June 2026 offering... - Pluang
- [MEDIA] TSLA · rebaja de analistas: Tesla Loses $152 a Share of SpaceX Premium in BNP Paribas Downgrade - Electric Vehicles
- [MEDIA] TSLA · rebaja de analistas: Tesla stock falls after SpaceX merger cancellation triggers downgrade - Investing.com

## Backtest de la regla de renta variable

| Caso | Período | Estrategia (anual) | Benchmark (anual) | Máx. caída estrategia |
|---|---|---|---|---|
| moderado_cedears_etf | 2023-09-30 a 2026-12-31 | +48.6% | +46.4% (SPY) | -14.5% |
| riesgoso_cedears | 2023-02-28 a 2026-12-31 | +87.1% | +72.1% (SPY) | -16.9% |
| riesgoso_acciones_arg | 2023-01-31 a 2026-12-31 | +41.2% | +81.6% (igual peso del universo) | -50.8% |

### Variantes de la regla

| Caso | Variante | Anual | Vol | Máx. caída | Anual/Vol | Benchmark anual | Bench Anual/Vol |
|---|---|---|---|---|---|---|---|
| moderado_cedears_etf | actual (12m) | +48.6% | 23.0% | -14.5% | 2.11 | +46.4% | 1.6 |
| moderado_cedears_etf | v0.1 (3m+6m / vol, RSI) | +41.3% | 21.8% | -19.6% | 1.89 | +46.4% | 1.6 |
| moderado_cedears_etf | 6m+12m / vol | +46.7% | 22.1% | -15.9% | 2.12 | +46.4% | 1.6 |
| moderado_cedears_etf | actual, top 5 | +61.2% | 20.2% | -12.3% | 3.03 | +72.1% | 2.16 |
| moderado_cedears_etf | actual, sin filtros | +45.6% | 24.6% | -14.4% | 1.86 | +46.4% | 1.6 |
| riesgoso_cedears | actual (12m) | +87.1% | 45.1% | -16.9% | 1.93 | +72.1% | 2.16 |
| riesgoso_cedears | v0.1 (3m+6m / vol, RSI) | +51.4% | 39.2% | -20.4% | 1.31 | +72.1% | 2.16 |
| riesgoso_cedears | 6m+12m / vol | +71.4% | 34.0% | -14.5% | 2.1 | +72.1% | 2.16 |
| riesgoso_cedears | actual, top 5 | +82.1% | 44.2% | -14.4% | 1.86 | +72.1% | 2.16 |
| riesgoso_cedears | actual, sin filtros | +87.5% | 45.5% | -16.9% | 1.92 | +72.1% | 2.16 |
| riesgoso_acciones_arg | actual (12m) | +41.2% | 63.1% | -50.8% | 0.65 | +81.6% | 1.31 |
| riesgoso_acciones_arg | v0.1 (3m+6m / vol, RSI) | +26.5% | 51.6% | -58.2% | 0.51 | +81.6% | 1.31 |
| riesgoso_acciones_arg | 6m+12m / vol | +47.4% | 53.3% | -49.5% | 0.89 | +81.6% | 1.31 |
| riesgoso_acciones_arg | actual, top 5 | +49.4% | 55.9% | -53.0% | 0.88 | +81.6% | 1.31 |
| riesgoso_acciones_arg | actual, sin filtros | +42.7% | 57.5% | -51.7% | 0.74 | +81.6% | 1.31 |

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
- calendario_balances: ok (nasdaq, 148 empresas)
- data912_bonos: ok
- data912_letras: ok
- data912_ons: ok
- data912_acciones: ok
- data912_cedears: ok
- data912_historia: ok
- data912_usa: ok
- sec_y_noticias: ok (30 balances, 27 con noticias)
- alertas: ok (10 altas, 37 medias, 11 bajas)
- bcra_badlar_serie: ok
