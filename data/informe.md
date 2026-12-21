# Prueba en papel del radar

Actualizado: 2026-12-21 06:32 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **853** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 853 | 10.0 % | 71 % | 11.6 % | -3135.43 $ | -3160.34 $ | -3.705 $ | -43.6 |
| Alertas de explosión | 561 | 7.7 % | 76 % | 10.2 % | -2245.95 $ | -2259.47 $ | -4.028 $ | -45.6 |
| Momentum | 282 | 14.2 % | 64 % | 14.9 % | -877.13 $ | -888.32 $ | -3.150 $ | -17.5 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 50 | 12.0 % | 39 % | 14.0 % | -116.69 $ | -120.57 $ | -2.411 $ | -3.9 |
| Sin filtro ENTRAR YA | 803 | 9.8 % | 74 % | 11.5 % | -3018.74 $ | -3039.77 $ | -3.786 $ | -46.8 |
| Anti-scam (todas) | 334 | 13.2 % | 60 % | 12.6 % | -939.15 $ | -959.77 $ | -2.874 $ | -18.1 |
| **Anti-scam desde 17/12 17:00** | 315 | 12.4 % | 61 % | 12.4 % | -916.95 $ | -936.70 $ | -2.974 $ | -18.6 |
| Rechazadas por anti-scam | 519 | 7.9 % | 81 % | 11.0 % | -2196.29 $ | -2200.58 $ | -4.240 $ | -48.5 |
| **Anti-scam v2 desde 17/12 18:50** | 221 | 12.7 % | 60 % | 11.8 % | -639.35 $ | -653.67 $ | -2.958 $ | -14.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 572 | 8.6 % | 78 % | 11.9 % | -2332.40 $ | -2340.92 $ | -4.093 $ | -46.1 |

Cierres: liquidez desaparecida (rug): 589, stop -30 %: 204, cierre a las 24h: 33, TP hecho; resto al stop: 27

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 86 | 18.6 % | 71 % | -243.33 $ | -249.95 $ | -2.906 $ | -9.8 |
| Azar + anti-scam v1 · plan | 74 | 21.6 % | 70 % | -187.16 $ | -193.28 $ | -2.612 $ | -8.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 315 | 18.4 % | 65 % | -934.89 $ | -943.69 $ | -2.996 $ | -15.2 |
| 20 holders + anti-scam v2 · plan | 119 | 18.5 % | 54 % | -289.23 $ | -296.19 $ | -2.489 $ | -7.6 |
| Control sin filtro · plan | 138 | 0.0 % | – | -569.25 $ | -577.08 $ | -4.182 $ | -25.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 6 · confluencia 90

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 33 | 21.2 % | 74 % | -42.92 $ | -44.66 $ | -1.353 $ | -5.0 |
| Copia top semanal · espejo | 30 | 30.0 % | 73 % | -32.21 $ | -33.86 $ | -1.129 $ | -3.2 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 28 | 32.1 % | 74 % | -31.16 $ | -32.57 $ | -1.163 $ | -3.1 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 28 | 14.3 % | 66 % | -42.95 $ | -44.18 $ | -1.578 $ | -5.3 |
| Copia anti-scam v2 · espejo | 25 | 24.0 % | 68 % | -32.24 $ | -33.38 $ | -1.335 $ | -3.3 |
| Confluencia anti-scam v2 · plan | 917 | 14.6 % | 31 % | -1240.26 $ | -1312.84 $ | -1.432 $ | -9.5 |
| Confluencia (3+ top) · plan | 1057 | 14.1 % | 31 % | -1518.28 $ | -1601.28 $ | -1.515 $ | -10.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 8. Con backtest positivo (copia a 60 s, 7 días): ninguno

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.04 $ · 9 % (nec. 70 %) · t -22.9 · 296 | -2.05 $ · 14 % (nec. 62 %) · t -12.1 · 167 | -2.46 $ · 10 % (nec. 57 %) · t -9.2 · 81 | -1.13 $ · 15 % (nec. 38 %) · t -9.8 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.89 $ · 38 % (nec. 57 %) · t -1.4 · 21 | -1.31 $ · 17 % (nec. 41 %) · t -2.1 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |
| todo a +20 %, stop −30 % | -1.10 $ · 60 % (nec. 86 %) · t -8.1 · 296 | -0.51 $ · 66 % (nec. 82 %) · t -3.8 · 167 | -0.82 $ · 59 % (nec. 83 %) · t -3.7 · 81 | -0.78 $ · 45 % (nec. 77 %) · t -10.9 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.36 $ · 76 % (nec. 86 %) · t -0.9 · 21 | -1.12 $ · 59 % (nec. 86 %) · t -2.5 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |
| todo a +30 %, stop −20 % | -1.47 $ · 41 % (nec. 75 %) · t -9.9 · 296 | -0.70 $ · 44 % (nec. 67 %) · t -4.7 · 167 | -1.08 $ · 38 % (nec. 70 %) · t -4.5 · 81 | -0.69 $ · 31 % (nec. 59 %) · t -10.0 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.17 $ · 67 % (nec. 72 %) · t -0.4 · 21 | -1.38 $ · 34 % (nec. 72 %) · t -3.1 · 29 | -0.60 $ · 0 % · t -2.7 · 6 |
| todo a +50 %, stop −30 % | -1.99 $ · 29 % (nec. 65 %) · t -11.7 · 296 | -1.08 $ · 34 % (nec. 58 %) · t -5.6 · 167 | -1.67 $ · 27 % (nec. 62 %) · t -5.7 · 81 | -0.83 $ · 27 % (nec. 49 %) · t -8.9 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.14 $ · 57 % (nec. 60 %) · t -0.3 · 21 | -0.76 $ · 48 % (nec. 64 %) · t -1.4 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |
| mitad a +30 %, resto a 2x o a 0 % | -1.97 $ · 31 % (nec. 77 %) · t -13.6 · 296 | -0.97 $ · 46 % (nec. 75 %) · t -5.9 · 167 | -1.61 $ · 32 % (nec. 77 %) · t -6.6 · 81 | -0.88 $ · 37 % (nec. 70 %) · t -10.8 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.25 $ · 57 % (nec. 63 %) · t -0.5 · 21 | -0.66 $ · 48 % (nec. 61 %) · t -1.1 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |
| salir a los 30 min (stop −30 %) | -3.15 $ · 9 % (nec. 70 %) · t -22.2 · 296 | -2.07 $ · 14 % (nec. 60 %) · t -10.7 · 167 | -2.46 $ · 7 % (nec. 52 %) · t -8.8 · 81 | -0.64 $ · 15 % (nec. 24 %) · t -2.0 · 378 | -0.10 $ · 0 % · t – · 2 | -1.72 $ · 14 % (nec. 87 %) · t -3.4 · 21 | -2.47 $ · 14 % (nec. 43 %) · t -2.9 · 29 | -0.69 $ · 0 % · t -2.6 · 6 |
| mitad a 2x, resto trailing 40 % | -2.81 $ · 11 % (nec. 54 %) · t -17.6 · 296 | -1.71 $ · 17 % (nec. 45 %) · t -7.9 · 167 | -2.36 $ · 11 % (nec. 52 %) · t -8.4 · 81 | -1.06 $ · 15 % (nec. 35 %) · t -9.6 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.75 $ · 38 % (nec. 53 %) · t -1.1 · 21 | -1.51 $ · 17 % (nec. 51 %) · t -3.0 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.58 $ · 6 % (nec. 63 %) · t -28.5 · 406 | -1.76 $ · 20 % (nec. 54 %) · t -4.8 · 88 | -2.74 $ · 9 % (nec. 51 %) · t -10.2 · 142 | -0.99 $ · 16 % (nec. 32 %) · t -5.2 · 315 | -0.84 $ · 29 % (nec. 57 %) · t -2.1 · 17 | -3.07 $ · 11 % (nec. 79 %) · t -10.0 · 55 | -3.12 $ · 5 % (nec. 64 %) · t -19.0 · 222 | -0.89 $ · 9 % (nec. 96 %) · t -2.1 · 11 |
| todo a +20 %, stop −30 % | -1.29 $ · 61 % (nec. 87 %) · t -10.1 · 406 | -1.00 $ · 56 % (nec. 84 %) · t -4.6 · 88 | -0.80 $ · 68 % (nec. 86 %) · t -4.2 · 142 | -0.91 $ · 44 % (nec. 79 %) · t -10.4 · 315 | -0.19 $ · 65 % (nec. 73 %) · t -0.7 · 17 | -0.70 $ · 71 % (nec. 87 %) · t -2.4 · 55 | -1.90 $ · 45 % (nec. 86 %) · t -10.7 · 222 | -0.89 $ · 9 % (nec. 96 %) · t -2.1 · 11 |
| todo a +30 %, stop −20 % | -1.68 $ · 46 % (nec. 79 %) · t -11.8 · 406 | -1.23 $ · 35 % (nec. 71 %) · t -5.3 · 88 | -0.92 $ · 56 % (nec. 76 %) · t -4.2 · 142 | -0.92 $ · 27 % (nec. 61 %) · t -10.9 · 315 | -0.03 $ · 53 % (nec. 54 %) · t -0.1 · 17 | -0.94 $ · 56 % (nec. 78 %) · t -2.8 · 55 | -1.88 $ · 39 % (nec. 77 %) · t -10.0 · 222 | -0.89 $ · 9 % (nec. 96 %) · t -2.1 · 11 |
| todo a +50 %, stop −30 % | -2.22 $ · 34 % (nec. 68 %) · t -13.6 · 406 | -1.25 $ · 35 % (nec. 60 %) · t -4.3 · 88 | -1.20 $ · 46 % (nec. 66 %) · t -4.4 · 142 | -0.97 $ · 27 % (nec. 51 %) · t -8.8 · 315 | -0.26 $ · 47 % (nec. 55 %) · t -0.6 · 17 | -1.64 $ · 40 % (nec. 70 %) · t -4.0 · 55 | -2.09 $ · 33 % (nec. 67 %) · t -9.8 · 222 | -0.89 $ · 9 % (nec. 96 %) · t -2.1 · 11 |
| mitad a +30 %, resto a 2x o a 0 % | -2.26 $ · 26 % (nec. 68 %) · t -16.2 · 406 | -1.28 $ · 38 % (nec. 68 %) · t -4.8 · 88 | -1.29 $ · 39 % (nec. 65 %) · t -5.3 · 142 | -1.03 $ · 34 % (nec. 69 %) · t -10.5 · 315 | -0.25 $ · 65 % (nec. 77 %) · t -0.8 · 17 | -1.75 $ · 33 % (nec. 72 %) · t -5.1 · 55 | -1.97 $ · 31 % (nec. 65 %) · t -9.6 · 222 | -0.89 $ · 9 % (nec. 96 %) · t -2.1 · 11 |
| salir a los 30 min (stop −30 %) | -4.09 $ · 4 % (nec. 44 %) · t -29.0 · 406 | -1.70 $ · 14 % (nec. 33 %) · t -3.4 · 88 | -3.42 $ · 8 % (nec. 39 %) · t -10.0 · 142 | -1.01 $ · 16 % (nec. 35 %) · t -6.2 · 315 | -0.22 $ · 35 % (nec. 52 %) · t -1.0 · 17 | -3.54 $ · 5 % (nec. 86 %) · t -11.9 · 55 | -4.07 $ · 3 % (nec. 76 %) · t -31.3 · 222 | -0.84 $ · 0 % · t -1.9 · 11 |
| mitad a 2x, resto trailing 40 % | -3.32 $ · 8 % (nec. 46 %) · t -21.3 · 406 | -1.32 $ · 22 % (nec. 40 %) · t -3.4 · 88 | -2.43 $ · 13 % (nec. 43 %) · t -8.4 · 142 | -1.08 $ · 16 % (nec. 35 %) · t -8.1 · 315 | -0.79 $ · 29 % (nec. 54 %) · t -1.8 · 17 | -3.07 $ · 11 % (nec. 79 %) · t -10.0 · 55 | -2.94 $ · 7 % (nec. 48 %) · t -15.1 · 222 | -0.89 $ · 9 % (nec. 96 %) · t -2.1 · 11 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
