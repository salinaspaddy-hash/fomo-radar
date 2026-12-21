# Prueba en papel del radar

Actualizado: 2026-12-21 17:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **940** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 940 | 10.5 % | 71 % | 12.1 % | -3441.51 $ | -3468.62 $ | -3.690 $ | -45.5 |
| Alertas de explosión | 616 | 8.0 % | 76 % | 10.4 % | -2464.32 $ | -2478.93 $ | -4.024 $ | -47.3 |
| Momentum | 314 | 15.3 % | 66 % | 15.9 % | -964.84 $ | -977.13 $ | -3.112 $ | -18.4 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 51 | 13.7 % | 42 % | 15.7 % | -115.10 $ | -119.13 $ | -2.336 $ | -3.8 |
| Sin filtro ENTRAR YA | 889 | 10.3 % | 74 % | 11.9 % | -3326.41 $ | -3349.48 $ | -3.768 $ | -48.6 |
| Anti-scam (todas) | 358 | 14.5 % | 61 % | 13.7 % | -975.74 $ | -998.24 $ | -2.788 $ | -18.1 |
| **Anti-scam desde 17/12 17:00** | 339 | 13.9 % | 62 % | 13.6 % | -953.54 $ | -975.17 $ | -2.877 $ | -18.6 |
| Rechazadas por anti-scam | 582 | 8.1 % | 81 % | 11.2 % | -2465.77 $ | -2470.38 $ | -4.245 $ | -51.4 |
| **Anti-scam v2 desde 17/12 18:50** | 239 | 14.2 % | 60 % | 13.0 % | -659.44 $ | -675.14 $ | -2.825 $ | -14.6 |
| Rechazadas por v2 (desde 17/12 18:50) | 641 | 8.9 % | 78 % | 12.2 % | -2618.39 $ | -2627.72 $ | -4.099 $ | -49.1 |

Cierres: liquidez desaparecida (rug): 655, stop -30 %: 217, cierre a las 24h: 36, TP hecho; resto al stop: 32

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), e/opt (+5.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 101 | 15.8 % | 71 % | -307.59 $ | -315.24 $ | -3.121 $ | -11.9 |
| Azar + anti-scam v1 · plan | 88 | 18.2 % | 71 % | -246.33 $ | -253.47 $ | -2.880 $ | -10.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 373 | 19.0 % | 67 % | -1118.17 $ | -1128.28 $ | -3.025 $ | -17.2 |
| 20 holders + anti-scam v2 · plan | 140 | 20.0 % | 57 % | -335.49 $ | -343.35 $ | -2.452 $ | -8.3 |
| Control sin filtro · plan | 180 | 0.0 % | – | -740.11 $ | -750.06 $ | -4.167 $ | -29.2 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 92

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 41 | 22.0 % | 47 % | -39.62 $ | -42.22 $ | -1.030 $ | -2.5 |
| Copia top semanal · espejo | 42 | 23.8 % | 56 % | -44.41 $ | -46.96 $ | -1.118 $ | -2.9 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 40 | 25.0 % | 57 % | -43.36 $ | -45.67 $ | -1.142 $ | -2.9 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 36 | 16.7 % | 39 % | -39.66 $ | -41.74 $ | -1.159 $ | -2.5 |
| Copia anti-scam v2 · espejo | 37 | 18.9 % | 49 % | -44.44 $ | -46.48 $ | -1.256 $ | -2.9 |
| Confluencia anti-scam v2 · plan | 1023 | 15.2 % | 30 % | -1277.29 $ | -1359.29 $ | -1.329 $ | -8.9 |
| Confluencia (3+ top) · plan | 1181 | 14.6 % | 30 % | -1594.82 $ | -1688.56 $ | -1.430 $ | -10.4 |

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
| plan actual (−30 %, mitad a 2x) | -3.54 $ · 6 % (nec. 64 %) · t -31.0 · 477 | -1.70 $ · 22 % (nec. 55 %) · t -5.3 · 102 | -2.74 $ · 9 % (nec. 53 %) · t -11.5 · 166 | -0.88 $ · 18 % (nec. 32 %) · t -5.1 · 413 | -0.72 $ · 26 % (nec. 44 %) · t -1.5 · 23 | -3.25 $ · 9 % (nec. 79 %) · t -11.8 · 66 | -3.00 $ · 6 % (nec. 70 %) · t -20.1 · 265 | -0.60 $ · 10 % (nec. 43 %) · t -2.1 · 20 |
| todo a +20 %, stop −30 % | -1.39 $ · 59 % (nec. 87 %) · t -11.7 · 477 | -1.00 $ · 56 % (nec. 84 %) · t -5.0 · 102 | -0.86 $ · 66 % (nec. 86 %) · t -4.9 · 166 | -0.85 $ · 46 % (nec. 79 %) · t -11.3 · 413 | -0.42 $ · 57 % (nec. 75 %) · t -1.7 · 23 | -0.84 $ · 70 % (nec. 88 %) · t -3.0 · 66 | -1.79 $ · 46 % (nec. 86 %) · t -11.2 · 265 | -0.67 $ · 10 % (nec. 69 %) · t -2.6 · 20 |
| todo a +30 %, stop −20 % | -1.68 $ · 46 % (nec. 79 %) · t -12.8 · 477 | -1.14 $ · 38 % (nec. 71 %) · t -5.3 · 102 | -0.92 $ · 55 % (nec. 75 %) · t -4.6 · 166 | -0.86 $ · 29 % (nec. 61 %) · t -11.6 · 413 | -0.28 $ · 43 % (nec. 55 %) · t -1.1 · 23 | -1.03 $ · 56 % (nec. 79 %) · t -3.2 · 66 | -1.74 $ · 40 % (nec. 77 %) · t -10.3 · 265 | -0.62 $ · 10 % (nec. 56 %) · t -2.4 · 20 |
| todo a +50 %, stop −30 % | -2.17 $ · 35 % (nec. 68 %) · t -14.4 · 477 | -1.17 $ · 36 % (nec. 60 %) · t -4.4 · 102 | -1.24 $ · 45 % (nec. 65 %) · t -5.0 · 166 | -0.94 $ · 27 % (nec. 51 %) · t -9.8 · 413 | -0.34 $ · 43 % (nec. 54 %) · t -0.9 · 23 | -1.70 $ · 39 % (nec. 69 %) · t -4.5 · 66 | -1.92 $ · 35 % (nec. 67 %) · t -9.9 · 265 | -0.59 $ · 10 % (nec. 42 %) · t -2.1 · 20 |
| mitad a +30 %, resto a 2x o a 0 % | -2.24 $ · 27 % (nec. 68 %) · t -17.3 · 477 | -1.19 $ · 40 % (nec. 69 %) · t -4.8 · 102 | -1.30 $ · 39 % (nec. 65 %) · t -5.9 · 166 | -0.94 $ · 36 % (nec. 66 %) · t -10.5 · 413 | -0.49 $ · 57 % (nec. 79 %) · t -1.9 · 23 | -1.88 $ · 30 % (nec. 72 %) · t -6.1 · 66 | -1.86 $ · 31 % (nec. 65 %) · t -10.0 · 265 | -0.56 $ · 10 % (nec. 36 %) · t -1.8 · 20 |
| salir a los 30 min (stop −30 %) | -4.06 $ · 4 % (nec. 48 %) · t -32.2 · 477 | -1.61 $ · 16 % (nec. 36 %) · t -3.6 · 102 | -3.46 $ · 7 % (nec. 41 %) · t -11.6 · 166 | -0.67 $ · 18 % (nec. 28 %) · t -2.8 · 413 | -0.43 $ · 30 % (nec. 58 %) · t -2.1 · 23 | -3.69 $ · 5 % (nec. 86 %) · t -13.9 · 66 | -3.95 $ · 4 % (nec. 82 %) · t -32.3 · 265 | -0.59 $ · 0 % · t -2.5 · 20 |
| mitad a 2x, resto trailing 40 % | -3.29 $ · 8 % (nec. 46 %) · t -23.1 · 477 | -1.24 $ · 23 % (nec. 40 %) · t -3.5 · 102 | -2.43 $ · 12 % (nec. 42 %) · t -9.3 · 166 | -0.86 $ · 18 % (nec. 32 %) · t -5.4 · 413 | -0.87 $ · 26 % (nec. 51 %) · t -2.4 · 23 | -3.25 $ · 9 % (nec. 79 %) · t -11.8 · 66 | -2.84 $ · 8 % (nec. 52 %) · t -16.4 · 265 | -0.57 $ · 10 % (nec. 37 %) · t -1.9 · 20 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
