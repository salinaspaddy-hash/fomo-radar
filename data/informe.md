# Prueba en papel del radar

Actualizado: 2026-12-21 03:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **836** · abiertas: **24**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 836 | 9.8 % | 71 % | 11.4 % | -3080.13 $ | -3104.53 $ | -3.714 $ | -43.4 |
| Alertas de explosión | 549 | 7.3 % | 76 % | 9.7 % | -2212.66 $ | -2225.80 $ | -4.054 $ | -46.1 |
| Momentum | 277 | 14.4 % | 64 % | 15.2 % | -855.12 $ | -866.17 $ | -3.127 $ | -17.1 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 49 | 12.2 % | 40 % | 14.3 % | -114.13 $ | -117.92 $ | -2.406 $ | -3.8 |
| Sin filtro ENTRAR YA | 787 | 9.7 % | 74 % | 11.2 % | -2966.00 $ | -2986.61 $ | -3.795 $ | -46.7 |
| Anti-scam (todas) | 329 | 12.8 % | 60 % | 12.2 % | -932.43 $ | -952.66 $ | -2.896 $ | -18.2 |
| **Anti-scam desde 17/12 17:00** | 310 | 11.9 % | 61 % | 11.9 % | -910.23 $ | -929.59 $ | -2.999 $ | -18.7 |
| Rechazadas por anti-scam | 507 | 7.9 % | 81 % | 10.8 % | -2147.70 $ | -2151.87 $ | -4.244 $ | -47.9 |
| **Anti-scam v2 desde 17/12 18:50** | 218 | 12.4 % | 60 % | 11.5 % | -634.27 $ | -648.42 $ | -2.974 $ | -14.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 558 | 8.4 % | 78 % | 11.6 % | -2282.19 $ | -2290.35 $ | -4.105 $ | -45.9 |

Cierres: liquidez desaparecida (rug): 577, stop -30 %: 201, cierre a las 24h: 33, TP hecho; resto al stop: 25

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 81 | 19.8 % | 71 % | -222.39 $ | -228.63 $ | -2.823 $ | -9.1 |
| Azar + anti-scam v1 · plan | 69 | 23.2 % | 70 % | -166.22 $ | -171.96 $ | -2.492 $ | -7.3 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 309 | 18.4 % | 65 % | -915.45 $ | -924.25 $ | -2.991 $ | -15.0 |
| 20 holders + anti-scam v2 · plan | 118 | 18.6 % | 54 % | -288.52 $ | -295.48 $ | -2.504 $ | -7.6 |
| Control sin filtro · plan | 129 | 0.0 % | – | -523.35 $ | -530.75 $ | -4.114 $ | -24.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 7 · confluencia 99

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 33 | 21.2 % | 74 % | -42.92 $ | -44.66 $ | -1.353 $ | -5.0 |
| Copia top semanal · espejo | 29 | 31.0 % | 72 % | -27.89 $ | -29.47 $ | -1.016 $ | -2.9 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 27 | 33.3 % | 73 % | -26.84 $ | -28.18 $ | -1.044 $ | -2.8 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 28 | 14.3 % | 66 % | -42.95 $ | -44.18 $ | -1.578 $ | -5.3 |
| Copia anti-scam v2 · espejo | 24 | 25.0 % | 66 % | -27.92 $ | -28.99 $ | -1.208 $ | -3.0 |
| Confluencia anti-scam v2 · plan | 879 | 13.8 % | 30 % | -1213.69 $ | -1282.87 $ | -1.459 $ | -9.4 |
| Confluencia (3+ top) · plan | 1016 | 13.4 % | 30 % | -1483.49 $ | -1562.92 $ | -1.538 $ | -10.6 |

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
| plan actual (−30 %, mitad a 2x) | -3.58 $ · 6 % (nec. 63 %) · t -27.8 · 394 | -1.75 $ · 21 % (nec. 54 %) · t -4.7 · 86 | -2.72 $ · 9 % (nec. 51 %) · t -9.9 · 138 | -1.01 $ · 16 % (nec. 32 %) · t -5.0 · 295 | -0.84 $ · 29 % (nec. 57 %) · t -2.1 · 17 | -3.22 $ · 12 % (nec. 80 %) · t -9.4 · 49 | -3.11 $ · 6 % (nec. 64 %) · t -18.5 · 214 | -0.94 $ · 10 % (nec. 97 %) · t -2.0 · 10 |
| todo a +20 %, stop −30 % | -1.27 $ · 62 % (nec. 88 %) · t -9.8 · 394 | -0.98 $ · 57 % (nec. 85 %) · t -4.4 · 86 | -0.77 $ · 70 % (nec. 87 %) · t -4.0 · 138 | -0.94 $ · 44 % (nec. 79 %) · t -10.2 · 295 | -0.19 $ · 65 % (nec. 73 %) · t -0.7 · 17 | -0.70 $ · 73 % (nec. 89 %) · t -2.2 · 49 | -1.89 $ · 45 % (nec. 86 %) · t -10.4 · 214 | -0.94 $ · 10 % (nec. 97 %) · t -2.0 · 10 |
| todo a +30 %, stop −20 % | -1.67 $ · 47 % (nec. 79 %) · t -11.6 · 394 | -1.23 $ · 36 % (nec. 71 %) · t -5.2 · 86 | -0.90 $ · 57 % (nec. 76 %) · t -4.1 · 138 | -0.93 $ · 27 % (nec. 62 %) · t -10.5 · 295 | -0.03 $ · 53 % (nec. 54 %) · t -0.1 · 17 | -1.03 $ · 57 % (nec. 79 %) · t -2.7 · 49 | -1.88 $ · 39 % (nec. 77 %) · t -9.8 · 214 | -0.94 $ · 10 % (nec. 97 %) · t -2.0 · 10 |
| todo a +50 %, stop −30 % | -2.18 $ · 35 % (nec. 69 %) · t -13.1 · 394 | -1.23 $ · 36 % (nec. 61 %) · t -4.2 · 86 | -1.13 $ · 48 % (nec. 66 %) · t -4.1 · 138 | -1.00 $ · 26 % (nec. 51 %) · t -8.8 · 295 | -0.26 $ · 47 % (nec. 55 %) · t -0.6 · 17 | -1.77 $ · 41 % (nec. 71 %) · t -4.0 · 49 | -2.08 $ · 33 % (nec. 67 %) · t -9.5 · 214 | -0.94 $ · 10 % (nec. 97 %) · t -2.0 · 10 |
| mitad a +30 %, resto a 2x o a 0 % | -2.25 $ · 26 % (nec. 68 %) · t -15.8 · 394 | -1.27 $ · 38 % (nec. 69 %) · t -4.7 · 86 | -1.25 $ · 41 % (nec. 65 %) · t -5.1 · 138 | -1.06 $ · 34 % (nec. 69 %) · t -10.3 · 295 | -0.25 $ · 65 % (nec. 77 %) · t -0.8 · 17 | -1.86 $ · 31 % (nec. 70 %) · t -4.9 · 49 | -1.96 $ · 31 % (nec. 65 %) · t -9.3 · 214 | -0.94 $ · 10 % (nec. 97 %) · t -2.0 · 10 |
| salir a los 30 min (stop −30 %) | -4.09 $ · 4 % (nec. 44 %) · t -28.3 · 394 | -1.70 $ · 14 % (nec. 33 %) · t -3.3 · 86 | -3.42 $ · 8 % (nec. 39 %) · t -9.8 · 138 | -1.02 $ · 16 % (nec. 35 %) · t -6.0 · 295 | -0.22 $ · 35 % (nec. 52 %) · t -1.0 · 17 | -3.72 $ · 6 % (nec. 86 %) · t -11.8 · 49 | -4.09 $ · 3 % (nec. 76 %) · t -31.1 · 214 | -0.90 $ · 0 % · t -1.9 · 10 |
| mitad a 2x, resto trailing 40 % | -3.32 $ · 8 % (nec. 46 %) · t -20.7 · 394 | -1.31 $ · 22 % (nec. 40 %) · t -3.3 · 86 | -2.41 $ · 13 % (nec. 43 %) · t -8.1 · 138 | -1.11 $ · 16 % (nec. 36 %) · t -8.1 · 295 | -0.79 $ · 29 % (nec. 54 %) · t -1.8 · 17 | -3.22 $ · 12 % (nec. 80 %) · t -9.4 · 49 | -2.93 $ · 7 % (nec. 48 %) · t -14.7 · 214 | -0.94 $ · 10 % (nec. 97 %) · t -2.0 · 10 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
