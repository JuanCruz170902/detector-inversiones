# Reglas del detector (v0.2, demo)

Todas las reglas viven en [`config/perfiles.yaml`](config/perfiles.yaml). Este documento explica qué hace cada una y por qué.

> Herramienta personal de análisis. No es asesoramiento financiero: la decisión y la ejecución de cada orden son del usuario.

## 1. Universo

| Bucket | Qué es | Cómo se detecta | Cómo se elige |
|---|---|---|---|
| `cer` | Bonos y letras ajustados por inflación | ArgentinaDatos `/finanzas/bonos-cer` (TIR real) | líquido → dentro del horizonte → **más barato contra la curva** → mayor TIR real |
| `tasa_fija` | LECAP y BONCAP | ArgentinaDatos `/finanzas/letras` (TEA/TEM) | líquido → dentro del horizonte → más barato contra la curva → mayor TEA |
| `dollar_linked` | Letras atadas al A3500 (D…) | panel data912 + A3500 del BCRA | líquido → dentro del horizonte → **menor devaluación breakeven** |
| `hard_dollar` | Soberanos en USD (AL/AE/GD del canje 2020), especie en pesos | lista en `universo.yaml` | líquido → duration ≤ 3 → **mayor TIR en USD** |
| `cedears_etf` | CEDEARs de ETFs amplios | lista en `universo.yaml` | score de momentum ajustado por riesgo |
| `cedears` | CEDEARs individuales + ETFs | lista | ídem |
| `acciones_arg` | Panel líder Merval | lista | ídem |
| `liquidez` | Caución / FCI money market | — | remanente de cada reparto |

## 2. Reparto base por perfil (horizonte corto)

| Bucket | Conservador | Moderado | Riesgoso |
|---|---|---|---|
| CER | 35% | 20% | — |
| Tasa fija | 30% | 20% | 15% |
| Dollar linked | 20% | — | — |
| Hard dollar | — | 20% | — |
| CEDEARs ETF | — | 30% | — |
| CEDEARs | — | — | 45% |
| Acciones arg. | — | — | 40% |
| Liquidez | 15% | 10% | — |
| Máx. posiciones | 4 | 5 | 6 |
| Máx. por posición | 40% | 30% | 25% |

## 3. Ajustes automáticos con las curvas

Un bono solo se considera comprable si operó más de **$20 M** en el día. Con menos, el precio de pantalla no es ejecutable.

1. **Valor relativo.** Se ajusta una curva `rendimiento = a + b·ln(días)` con los papeles líquidos. El **residuo** (en puntos básicos) dice cuánto paga cada papel por encima o por debajo de sus vecinos, y se prefieren los de residuo positivo.
2. **CER vs tasa fija (breakeven de inflación).** Para cada LECAP/BONCAP se busca el CER de vencimiento más cercano:
   `inflación implícita = (1 + TEA fija) / (1 + TIR real CER) − 1`.
   El promedio en el horizonte se compara contra la **inflación esperada**: la mediana del REM del BCRA a 12 meses, mensualizada; si falta, el promedio de los últimos 3 meses.
   - Implícita > esperada + 0,15 pp → el mercado paga de más por la inflación → **tasa fija** (+10/15 pp desde CER).
   - Implícita < esperada − 0,15 pp → **CER**.
   - En el medio, neutral.
   - Si no hay curvas, se usa la regla anterior: plazo fijo mensual vs última inflación.
3. **Dollar linked (breakeven de devaluación).** Es el A3500 al vencimiento con el que el DL empata a la tasa fija del mismo plazo, en % mensual, comparado contra el ritmo del A3500 del último mes.
   - Breakeven < ritmo − 0,1 pp → cobertura **barata** (+10 pp desde liquidez).
   - Breakeven > ritmo + 0,5 pp → cobertura **cara** (−10 pp a tasa fija).
   - Brecha MEP/oficial > 15% también suma cobertura, salvo que esté cara.

## 4. Selección de renta variable

**CEDEARs (moderado y riesgoso): momentum de 12 meses.**
```
score = retorno de los últimos 12 meses
```

Filtros (descartan, no penalizan):
- **Todos:** score > 0 y volumen diario > $5 M.
- **Moderado:** además, precio arriba de la media de 200 ruedas y volatilidad < 35%.
- **Riesgoso:** además, volatilidad < 80%.

**Balances.** Ninguna acción ni CEDEAR se propone si la empresa presenta resultados en los próximos 7 días hábiles (`dias_sin_balance`). El precio puede moverse ±10% en un día y no hay forma de anticiparlo. Fuente: calendario de Nasdaq (para acciones argentinas, el ADR); si falla, Alpha Vantage, siempre que haya clave cargada como secreto. Si no hay calendario, el informe avisa que el filtro quedó inactivo.

**Calidad (balances).** Por cada empresa se leen sus balances presentados ante la SEC:
- **Empresas de EE.UU.:** formularios 10-K y 10-Q, en USD.
- **Argentinas con ADR:** formularios 20-F y 6-K, en pesos según IFRS.

Se calculan, para los últimos 12 meses:
- ventas y su crecimiento interanual (solo USD);
- resultado neto y margen neto;
- ROE;
- pasivo/patrimonio;
- flujo de caja libre;
- P/E, con el precio en USD.

- **Excluye:** empresas con **pérdidas en los últimos 12 meses** (`filtro_calidad.excluir_perdidas`).
- **Solo marca como alerta:** caída de ventas > 10%, pasivo/patrimonio > 4, patrimonio negativo y balances viejos.
- **Noticias:** los últimos titulares por empresa (Yahoo Finance para EE.UU., Google News para argentinas) se muestran en el tablero y el mail; no filtran automáticamente.
- **Fuera de cobertura:** LinkedIn no tiene una API pública de noticias y su lectura automática no está permitida, así que no se usa.

**Acciones argentinas: canasta por liquidez.** Las más operadas del panel líder con igual peso, sin intentar elegir ganadoras. Ver el porqué en §7.

> En la v0.1 la regla era `0,5·ret 3m + 0,5·ret 6m`, ajustada por volatilidad y penalizada con RSI > 75. El backtest mostró que rendía peor (§7).

## 5. Ejecución realista

- **Comisiones:** IEB+ (desde dic-2026): sin comisión por operación; se mantiene ~0,08% de derechos de mercado por prudencia hasta confirmarlo con un boleto real. El plan Investor cuesta $5.000 + IVA por mes calendario ($6.050, según el mail de IEB+ del 11/12/2026; antes figuraba $2.500 + IVA): se debita del saldo el día hábil siguiente a la primera operación del mes y no se cobra si ese mes no se opera. Se informa aparte en la propuesta (≈4% del aporte de $150.000). El plan Rookie no permite operar en el mercado local. La prueba semanal del 25/11 se hizo con las comisiones de Cocos (0,45% acciones/CEDEARs, 0,15% bonos).
- **Cantidades enteras:** bonos y letras cotizan cada 100 VN. Lo que no alcanza para una unidad queda en liquidez.
- **Tamaño de posición:** ticket mínimo de $20.000. Posiciones más chicas, o que excedan el máximo de posiciones, van a liquidez.

## 6. Paper trading (fase de pruebas)

Cada perfil "invierte" $150.000 el primer día hábil de cada mes según la propuesta del día y se valúa a diario. La liquidez rinde la tasa de plazo fijo. Se compara contra:
- **Mismos aportes en dólar MEP:** ¿le ganamos al dólar?
- **Total aportado:** ¿le ganamos a no hacer nada?

## 7. Backtest de la regla de renta variable

Cada fin de mes, con la información disponible ese día, se eligen los mejores por score que pasan los filtros del perfil. Se mantienen un mes con igual peso y se descuenta comisión de compra y venta por la rotación.
- Ventana común de hasta 4 años.
- Benchmark: SPY para CEDEARs; igual peso del universo para acciones argentinas.
- Precios en pesos: los CEDEARs incluyen la variación del CCL.

Sirve para saber si la regla agrega valor contra comprar y mantener, no para prometer rendimientos.

**Resultado (corrida del 24/11/2026, en pesos, 2023–2026).** "Anual/Vol" es el rendimiento por unidad de riesgo: más alto es mejor.

| Caso | Regla v0.1 (3m+6m) | Momentum 12m | Comprar y mantener |
|---|---|---|---|
| Moderado, ETFs | +31,5% anual · Anual/Vol 1,43 | +43,3% · **1,96** | SPY +47,3% · 1,62 |
| Riesgoso, CEDEARs | +41,1% · 1,04 | **+82,3%** · 1,81 | SPY +73,6% · 2,19 |
| Riesgoso, acciones arg. | +18,6% · 0,36 | +34,8% · 0,55 | Igual peso **+88,0%** · 1,40 |

Conclusiones:
- El momentum de 12 meses mejora claramente a la regla v0.1.
- En ETFs (moderado), el momentum de 12 meses rinde casi lo mismo que el SPY con menos riesgo.
- En acciones argentinas, elegir por momentum fue mucho peor que tener la canasta. Por eso ahora se elige por liquidez y se diversifica.
- Son 4 años de historia en un período muy particular (devaluación de 2023 y rally posterior). Tomarlo como evidencia débil, no como garantía.

## 8. Sistema de alerta temprana

Cuatro familias, cada una con nivel **alta / media / baja**.

| Familia | Qué mira | Fuente | Ejemplos de alerta alta |
|---|---|---|---|
| Eventos | Hechos relevantes obligatorios (8-K) de los últimos 10 días | SEC EDGAR | Salida del CEO/CFO confirmada en el 8-K (se cita la oración), balances anteriores no confiables (4.02), quiebra (1.03), deslistado (3.01) |
| Noticias | Titulares de 3 días que nombran a la empresa, clasificados por palabras de riesgo (inglés y español) | Google News, Yahoo Finance | Fraude o irregularidades contables, investigación oficial, quiebra/default, informe de vendedores en corto |
| Balances | Deterioro en los últimos 12 meses vs los 12 anteriores | SEC EDGAR | Altman Z'' < 1,1 (riesgo financiero), EBIT que no cubre intereses |
| Mercado y países | Termómetros de riesgo con exposición por instrumento (`config/exposicion.yaml`) | CBOE, BCE, ArgentinaDatos, BCRA | VIX > 30; devaluación > 6% en 5 ruedas (real, peso mexicano, yuan); riesgo país +20% en 5 ruedas; brecha > 25%; reservas −8% en un mes |

**Balances, en detalle:**
- **Altman Z''** (no aplica a bancos): `6,56·capital de trabajo/activo + 3,26·resultados acumulados/activo + 6,72·EBIT/activo + 1,05·PN/pasivo`. Debajo de 1,1 es zona de riesgo; entre 1,1 y 2,6, zona gris.
- **Piotroski F** (0–9): rentabilidad, caja, endeudamiento, liquidez, dilución, margen bruto y rotación. 3 o menos es alerta media.
- **Calidad de ganancias:** (resultado − flujo operativo)/activo > 10%.
- **Créditos o inventarios** que crecen más de 20 pp por encima de las ventas.
- **Cobertura de intereses** < 2x.
- **Emisión de acciones** > 5% interanual.
- **Caída del margen neto** > 5 pp.
- Con datos de la SEC de más de 15 meses, las alertas de balance pasan a nivel bajo.

**Qué hace el sistema con las alertas:**
- **Altas propias de una empresa** (evento, noticia o balance): esa empresa no se propone (`alertas.excluir_niveles`).
- **De país o mercado:** no excluyen solas; se muestran sobre cada instrumento expuesto.
- **Aviso inmediato:** cada hora entre las 10 y las 18, lunes a viernes, se revisan eventos, noticias y mercado. Si hay alertas **nuevas** de nivel medio o alto, se abre un *issue* en el repo con mención al dueño, y GitHub lo manda por mail.
- **Visualización:** el tablero las muestra arriba de todo y el mail de la mañana las comenta.

**Criterios para no gritar "lobo":**
- Una salida de CEO que solo aparece en noticias es media ("verificar"); es alta solo si la confirma el 8-K.
- Los avisos de estudios jurídicos que buscan demandantes son de nivel bajo.
- La noticia tiene que nombrar a la empresa, respetando mayúsculas ("Visa" no es "visa").

**Límites:** ninguna regla anticipa lo imprevisible. Las alertas sirven para enterarse rápido y para no comprar justo lo que se está complicando, no para predecir caídas. Los eventos esperables (elecciones, datos de inflación, reuniones de la Fed, licitaciones) los cubre el mail de la mañana con búsqueda web.

### Especialistas de IEB como segunda opinión

Una tarea programada en la computadora del usuario lee con el navegador de Claude los resúmenes de la sección Research de IEB+. Es solo lectura: nunca opera ni toca la cuenta. Los informes semanales son Análisis Técnico, Estrategia Internacional y Argentina Weekly.

De cada informe se registra la visión por activo (alcista, rebote, bajista, neutral o cautela) en `docs/data/ieb_research.json`. El detector la cruza con su propia postura:
- **Favorable:** el activo está en la propuesta.
- **Neutral:** está apto pero no se propone.
- **Desfavorable:** está descartado.

El resultado, coinciden / no / parcial, aparece en el tablero y en el mail. **No cambia la propuesta**: es contexto para decidir. Los PDF completos no se leen porque bajarlos requiere un permiso de descarga aparte.

## 9. Limitaciones conocidas

- **Flujos de los hard dollar:** cargados según las condiciones del canje 2020 para los seis bonos (29, 30, 35, 38, 41, 46). Se verificaron así:
  - **Pago del 9-ene-2026:** coinciden los seis (AL29 0,40% + 10 de amortización; AL30 0,30% + 8; AL35 2,06%; AE38 2,50%; AL41 1,75%; GD46 1,97% + 2,27).
  - **TIRs de PPI al 08/09/2025:** diferencia menor a 0,3 pp.
  - Quedan como test automático. Supuesto: el precio de pantalla es sucio (incluye cupón corrido).
- **TIR real de los CER:** cerca del vencimiento distorsiona por el rezago del CER, por eso se descartan los que vencen en menos de 30 días.
- **BYMA:** no responde desde los servidores de GitHub (fuera de Argentina), así que no se usa.
- **Fuentes gratuitas:** pueden tener demoras o caídas, y el informe muestra el estado de cada una.

## 10. Próximas mejoras propuestas

1. **Noticias con sentimiento** como filtro: hoy solo se muestran y se comentan en el mail.
1. **Balances de empresas argentinas sin ADR** (TXAR, ALUA, COME…) desde la CNV.
2. **Rebalanceo y stop de pérdidas** en la cartera simulada, no solo aportes.
3. **Duales y TAMAR** como bucket propio para el perfil conservador.
4. ~~Comisiones de IEB~~ hecho (06/12/2026).
5. **Métricas de riesgo de la cartera propuesta:** duration promedio, exposición a dólar y a inflación.
