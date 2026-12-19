# Prueba en papel del radar

Actualizado: 2026-12-19 05:07 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **377** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 377 | 7.4 % | 71 % | 8.0 % | -1408.46 $ | -1420.82 $ | -3.769 $ | -33.4 |
| Alertas de explosión | 259 | 6.9 % | 77 % | 8.5 % | -1025.07 $ | -1032.10 $ | -3.985 $ | -32.1 |
| Momentum | 109 | 7.3 % | 57 % | 7.3 % | -371.43 $ | -376.56 $ | -3.455 $ | -14.3 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 31 | 9.7 % | 73 % | 9.7 % | -92.46 $ | -94.76 $ | -3.057 $ | -8.4 |
| Sin filtro ENTRAR YA | 346 | 7.2 % | 71 % | 7.8 % | -1316.00 $ | -1326.07 $ | -3.833 $ | -32.5 |
| Anti-scam (todas) | 201 | 11.4 % | 66 % | 10.4 % | -610.33 $ | -621.18 $ | -3.090 $ | -17.7 |
| **Anti-scam desde 17/12 17:00** | 182 | 9.9 % | 69 % | 9.9 % | -588.14 $ | -598.12 $ | -3.286 $ | -19.5 |
| Rechazadas por anti-scam | 176 | 2.8 % | 89 % | 5.1 % | -798.13 $ | -799.64 $ | -4.543 $ | -40.6 |
| **Anti-scam v2 desde 17/12 18:50** | 119 | 10.1 % | 73 % | 9.2 % | -393.58 $ | -400.67 $ | -3.367 $ | -16.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 198 | 4.0 % | 75 % | 7.1 % | -851.21 $ | -854.40 $ | -4.315 $ | -33.6 |

Cierres: liquidez desaparecida (rug): 225, stop -30 %: 123, cierre a las 24h: 18, TP hecho; resto al stop: 11

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), EVE42 (+2.53 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 15 | 0.0 % | – | -50.98 $ | -52.08 $ | -3.472 $ | -7.0 |
| Azar + anti-scam v1 · plan | 13 | 0.0 % | – | -40.78 $ | -41.82 $ | -3.217 $ | -6.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 42 | 21.4 % | 90 % | -138.31 $ | -139.33 $ | -3.317 $ | -9.1 |
| 20 holders + anti-scam v2 · plan | 14 | 0.0 % | – | -55.93 $ | -56.79 $ | -4.056 $ | -10.6 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 102

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 4 | 0.0 % | – | -3.95 $ | -4.19 $ | -1.048 $ | -2.3 |
| Copia top semanal · espejo | 3 | 0.0 % | – | -1.66 $ | -1.90 $ | -0.633 $ | -3.6 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 1 | 0.0 % | – | -0.61 $ | -0.61 $ | -0.611 $ | – |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 3 | 0.0 % | – | -3.12 $ | -3.24 $ | -1.081 $ | -1.7 |
| Copia anti-scam v2 · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Confluencia anti-scam v2 · plan | 369 | 8.9 % | 37 % | -762.14 $ | -790.27 $ | -2.142 $ | -14.3 |
| Confluencia (3+ top) · plan | 429 | 8.6 % | 33 % | -870.21 $ | -902.94 $ | -2.105 $ | -12.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.39 $ · 7 % (nec. 68 %) · t -23.5 · 249 | -2.29 $ · 12 % (nec. 61 %) · t -10.9 · 128 | -2.82 $ · 10 % (nec. 56 %) · t -8.1 · 59 | -1.33 $ · 14 % (nec. 43 %) · t -9.0 · 187 | -0.36 $ · 0 % · t – · 1 | -3.58 $ · 0 % · t -3.6 · 6 | -2.88 $ · 0 % · t -4.5 · 15 | – |
| todo a +20 %, stop −30 % | -1.28 $ · 59 % (nec. 87 %) · t -8.1 · 249 | -0.61 $ · 66 % (nec. 83 %) · t -3.7 · 128 | -1.00 $ · 59 % (nec. 85 %) · t -3.5 · 59 | -0.97 $ · 43 % (nec. 79 %) · t -8.6 · 187 | -0.36 $ · 0 % · t – · 1 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -2.04 $ · 53 % (nec. 89 %) · t -2.6 · 15 | – |
| todo a +30 %, stop −20 % | -1.62 $ · 43 % (nec. 77 %) · t -9.4 · 249 | -0.71 $ · 49 % (nec. 70 %) · t -3.8 · 128 | -1.19 $ · 44 % (nec. 74 %) · t -3.7 · 59 | -0.87 $ · 29 % (nec. 62 %) · t -7.9 · 187 | -0.36 $ · 0 % · t – · 1 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.79 $ · 53 % (nec. 82 %) · t -2.1 · 15 | – |
| todo a +50 %, stop −30 % | -2.25 $ · 29 % (nec. 67 %) · t -11.7 · 249 | -1.22 $ · 35 % (nec. 60 %) · t -5.1 · 128 | -2.00 $ · 27 % (nec. 64 %) · t -5.4 · 59 | -0.89 $ · 28 % (nec. 51 %) · t -6.1 · 187 | -0.36 $ · 0 % · t – · 1 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.28 $ · 53 % (nec. 71 %) · t -1.3 · 15 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.24 $ · 28 % (nec. 77 %) · t -13.9 · 249 | -1.09 $ · 46 % (nec. 76 %) · t -5.4 · 128 | -1.85 $ · 31 % (nec. 75 %) · t -5.8 · 59 | -1.03 $ · 34 % (nec. 69 %) · t -8.0 · 187 | -0.36 $ · 0 % · t – · 1 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -1.23 $ · 47 % (nec. 63 %) · t -1.2 · 15 | – |
| salir a los 30 min (stop −30 %) | -3.57 $ · 8 % (nec. 68 %) · t -23.6 · 249 | -2.43 $ · 13 % (nec. 60 %) · t -10.2 · 128 | -2.92 $ · 10 % (nec. 57 %) · t -8.1 · 59 | -1.00 $ · 14 % (nec. 30 %) · t -3.8 · 187 | -0.04 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -692.7 · 15 | – |
| mitad a 2x, resto trailing 40 % | -3.19 $ · 10 % (nec. 54 %) · t -18.5 · 249 | -1.95 $ · 16 % (nec. 47 %) · t -7.5 · 128 | -2.71 $ · 12 % (nec. 52 %) · t -7.4 · 59 | -1.17 $ · 14 % (nec. 35 %) · t -7.0 · 187 | -0.36 $ · 0 % · t – · 1 | -3.58 $ · 0 % · t -3.6 · 6 | -2.88 $ · 0 % · t -4.5 · 15 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | – | – | – | – | – | – | – | – |
| todo a +20 %, stop −30 % | – | – | – | – | – | – | – | – |
| todo a +30 %, stop −20 % | – | – | – | – | – | – | – | – |
| todo a +50 %, stop −30 % | – | – | – | – | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | – | – | – | – | – | – | – | – |
| salir a los 30 min (stop −30 %) | – | – | – | – | – | – | – | – |
| mitad a 2x, resto trailing 40 % | – | – | – | – | – | – | – | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
