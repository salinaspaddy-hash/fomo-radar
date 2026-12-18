# Prueba en papel del radar

Actualizado: 2026-12-18 02:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **118** · abiertas: **27**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 118 | 9.3 % | 10.2 % | +520754.27 $ | +520749.89 $ | +4413.135 $ |
| Alertas de explosión | 86 | 9.3 % | 8.1 % | +520858.94 $ | +520856.21 $ | +6056.468 $ |
| Momentum | 29 | 10.3 % | 17.2 % | -98.56 $ | -100.22 $ | -3.456 $ |
| Smart money | 3 | 0.0 % | 0.0 % | -6.10 $ | -6.10 $ | -2.034 $ |
| Filtro ENTRAR YA | 12 | 16.7 % | 16.7 % | -28.31 $ | -29.29 $ | -2.441 $ |
| Sin filtro ENTRAR YA | 106 | 8.5 % | 9.4 % | +520782.59 $ | +520779.17 $ | +4913.011 $ |
| Anti-scam (todas) | 81 | 11.1 % | 12.3 % | -248.03 $ | -252.29 $ | -3.115 $ |
| **Anti-scam desde 17/12 17:00** | 66 | 12.1 % | 13.6 % | -211.48 $ | -214.87 $ | -3.256 $ |
| Rechazadas por anti-scam | 37 | 5.4 % | 5.4 % | +521002.30 $ | +521002.17 $ | +14081.140 $ |
| **Anti-scam v2 desde 17/12 18:50** | 37 | 10.8 % | 10.8 % | -132.22 $ | -134.30 $ | -3.630 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 31 | 12.9 % | 16.1 % | +521060.62 $ | +521059.93 $ | +16808.385 $ |

Cierres: liquidez desaparecida (rug): 59, stop -30 %: 52, TP hecho; resto al stop: 4, cierre a las 24h: 3

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), Claude (+1.73 $, momentum), edge (+1.64 $, new_alerts)

**Peores:** TRUMP EPSTEIN (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), SPACEX GIFT (-5.21 $, new_alerts), SI-02 (-5.21 $, new_alerts), ANONYMOOS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 64

| Estrategia | N | Ganadoras (pes.) | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|
| Copia top semanal · plan | 0 | – | – | – | – |
| Copia top semanal · espejo | 0 | – | – | – | – |
| Copia backtest+ · plan | 0 | – | – | – | – |
| Copia backtest+ · espejo | 0 | – | – | – | – |
| Copia resto del top · espejo | 0 | – | – | – | – |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – |
| Copia anti-scam v2 · plan | 0 | – | – | – | – |
| Copia anti-scam v2 · espejo | 0 | – | – | – | – |
| Confluencia anti-scam v2 · plan | 97 | 3.1 % | -275.67 $ | -282.43 $ | -2.912 $ |
| Confluencia (3+ top) · plan | 118 | 2.5 % | -342.15 $ | -350.39 $ | -2.969 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Jeff___86 (+18 %), crypto1000x (+2 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.24 $ · 3 % · 30 | -2.92 $ · 0 % · 8 | -2.57 $ · 0 % · 5 | -5.12 $ · 0 % · 3 | – |
| todo a +20 %, stop −30 % | -1.24 $ · 63 % · 30 | -0.40 $ · 75 % · 8 | +0.11 $ · 80 % · 5 | -5.12 $ · 0 % · 3 | – |
| todo a +30 %, stop −20 % | -1.94 $ · 47 % · 30 | -1.54 $ · 50 % · 8 | -0.66 $ · 60 % · 5 | -5.12 $ · 0 % · 3 | – |
| todo a +50 %, stop −30 % | -2.01 $ · 40 % · 30 | -1.13 $ · 50 % · 8 | -0.18 $ · 60 % · 5 | -5.12 $ · 0 % · 3 | – |
| mitad a +30 %, resto a 2x o a 0 % | -1.93 $ · 33 % · 30 | -1.70 $ · 38 % · 8 | -0.74 $ · 40 % · 5 | -5.12 $ · 0 % · 3 | – |
| salir a los 30 min (stop −30 %) | -4.99 $ · 0 % · 30 | -4.70 $ · 0 % · 8 | -4.47 $ · 0 % · 5 | -5.12 $ · 0 % · 3 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | – | – | – | – | – |
| todo a +20 %, stop −30 % | – | – | – | – | – |
| todo a +30 %, stop −20 % | – | – | – | – | – |
| todo a +50 %, stop −30 % | – | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | – | – | – | – | – |
| salir a los 30 min (stop −30 %) | – | – | – | – | – |

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
