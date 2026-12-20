# Prueba en papel del radar

Actualizado: 2026-12-20 16:17 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **719** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 719 | 9.9 % | 73 % | 11.0 % | -2677.14 $ | -2698.55 $ | -3.753 $ | -43.6 |
| Alertas de explosión | 471 | 7.4 % | 74 % | 9.6 % | -1904.01 $ | -1915.20 $ | -4.066 $ | -42.2 |
| Momentum | 238 | 14.3 % | 71 % | 14.3 % | -760.79 $ | -770.79 $ | -3.239 $ | -19.4 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 46 | 10.9 % | 68 % | 13.0 % | -131.05 $ | -134.77 $ | -2.930 $ | -9.0 |
| Sin filtro ENTRAR YA | 673 | 9.8 % | 73 % | 10.8 % | -2546.10 $ | -2563.78 $ | -3.809 $ | -42.9 |
| Anti-scam (todas) | 292 | 13.7 % | 65 % | 13.0 % | -830.37 $ | -848.51 $ | -2.906 $ | -19.4 |
| **Anti-scam desde 17/12 17:00** | 273 | 12.8 % | 67 % | 12.8 % | -808.17 $ | -825.44 $ | -3.024 $ | -20.4 |
| Rechazadas por anti-scam | 427 | 7.3 % | 81 % | 9.6 % | -1846.77 $ | -1850.04 $ | -4.333 $ | -46.8 |
| **Anti-scam v2 desde 17/12 18:50** | 183 | 13.7 % | 69 % | 12.6 % | -540.08 $ | -552.30 $ | -3.018 $ | -16.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 476 | 8.0 % | 77 % | 10.7 % | -1973.39 $ | -1980.49 $ | -4.161 $ | -43.8 |

Cierres: liquidez desaparecida (rug): 496, stop -30 %: 170, cierre a las 24h: 29, TP hecho; resto al stop: 24

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts), MISANTHROPIC (+4.52 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 66 | 16.7 % | 70 % | -194.78 $ | -199.71 $ | -3.026 $ | -9.1 |
| Azar + anti-scam v1 · plan | 55 | 20.0 % | 69 % | -138.68 $ | -143.23 $ | -2.604 $ | -7.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 245 | 19.6 % | 66 % | -704.33 $ | -710.86 $ | -2.901 $ | -12.6 |
| 20 holders + anti-scam v2 · plan | 90 | 20.0 % | 56 % | -211.22 $ | -216.41 $ | -2.405 $ | -6.4 |
| Control sin filtro · plan | 82 | 0.0 % | – | -322.52 $ | -327.37 $ | -3.992 $ | -17.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 98

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 25 | 20.0 % | 73 % | -34.81 $ | -36.41 $ | -1.457 $ | -4.3 |
| Copia top semanal · espejo | 23 | 34.8 % | 73 % | -22.13 $ | -23.71 $ | -1.031 $ | -2.4 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 21 | 38.1 % | 75 % | -21.08 $ | -22.42 $ | -1.068 $ | -2.3 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 20 | 10.0 % | 58 % | -34.84 $ | -35.94 $ | -1.797 $ | -4.7 |
| Copia anti-scam v2 · espejo | 18 | 27.8 % | 67 % | -22.16 $ | -23.23 $ | -1.290 $ | -2.4 |
| Confluencia anti-scam v2 · plan | 742 | 12.5 % | 31 % | -1133.47 $ | -1190.79 $ | -1.605 $ | -10.0 |
| Confluencia (3+ top) · plan | 861 | 12.4 % | 31 % | -1353.81 $ | -1420.10 $ | -1.649 $ | -10.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 10. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.87 $ · 4 % (nec. 75 %) · t -32.3 · 292 | -2.26 $ · 16 % (nec. 69 %) · t -7.5 · 56 | -3.12 $ · 7 % (nec. 71 %) · t -13.8 · 105 | -1.01 $ · 15 % (nec. 30 %) · t -3.2 · 162 | -1.12 $ · 23 % (nec. 58 %) · t -2.5 · 13 | -3.60 $ · 6 % (nec. 79 %) · t -9.9 · 35 | -3.12 $ · 5 % (nec. 65 %) · t -15.8 · 159 | -0.39 $ · 33 % (nec. 94 %) · t -1.8 · 3 |
| todo a +20 %, stop −30 % | -1.43 $ · 59 % (nec. 87 %) · t -9.3 · 292 | -1.54 $ · 45 % (nec. 86 %) · t -5.1 · 56 | -1.04 $ · 64 % (nec. 86 %) · t -4.4 · 105 | -1.08 $ · 40 % (nec. 79 %) · t -8.3 · 162 | -0.17 $ · 69 % (nec. 76 %) · t -0.5 · 13 | -0.73 $ · 74 % (nec. 89 %) · t -1.9 · 35 | -1.95 $ · 45 % (nec. 86 %) · t -9.1 · 159 | -0.39 $ · 33 % (nec. 94 %) · t -1.8 · 3 |
| todo a +30 %, stop −20 % | -1.85 $ · 44 % (nec. 79 %) · t -10.9 · 292 | -1.69 $ · 27 % (nec. 72 %) · t -5.6 · 56 | -1.14 $ · 52 % (nec. 77 %) · t -4.3 · 105 | -1.07 $ · 24 % (nec. 62 %) · t -8.6 · 162 | +0.12 $ · 62 % (nec. 57 %) · t +0.3 · 13 | -1.15 $ · 54 % (nec. 79 %) · t -2.5 · 35 | -1.94 $ · 38 % (nec. 78 %) · t -8.6 · 159 | -0.39 $ · 33 % (nec. 94 %) · t -1.8 · 3 |
| todo a +50 %, stop −30 % | -2.42 $ · 33 % (nec. 69 %) · t -12.6 · 292 | -1.48 $ · 32 % (nec. 61 %) · t -4.0 · 56 | -1.35 $ · 46 % (nec. 67 %) · t -4.1 · 105 | -1.13 $ · 24 % (nec. 52 %) · t -7.3 · 162 | -0.34 $ · 46 % (nec. 57 %) · t -0.7 · 13 | -2.11 $ · 34 % (nec. 70 %) · t -4.0 · 35 | -1.96 $ · 36 % (nec. 68 %) · t -7.6 · 159 | -0.39 $ · 33 % (nec. 94 %) · t -1.8 · 3 |
| mitad a +30 %, resto a 2x o a 0 % | -2.50 $ · 23 % (nec. 68 %) · t -15.5 · 292 | -1.71 $ · 32 % (nec. 71 %) · t -4.9 · 56 | -1.53 $ · 37 % (nec. 67 %) · t -5.4 · 105 | -1.16 $ · 31 % (nec. 68 %) · t -8.0 · 162 | -0.20 $ · 69 % (nec. 77 %) · t -0.5 · 13 | -2.11 $ · 26 % (nec. 69 %) · t -4.8 · 35 | -1.96 $ · 31 % (nec. 64 %) · t -7.8 · 159 | -0.39 $ · 33 % (nec. 94 %) · t -1.8 · 3 |
| salir a los 30 min (stop −30 %) | -4.51 $ · 2 % (nec. 70 %) · t -51.1 · 292 | -2.75 $ · 9 % (nec. 62 %) · t -8.8 · 56 | -4.19 $ · 4 % (nec. 72 %) · t -23.7 · 105 | -1.03 $ · 15 % (nec. 34 %) · t -4.0 · 162 | -0.25 $ · 38 % (nec. 54 %) · t -0.9 · 13 | -3.90 $ · 9 % (nec. 87 %) · t -10.5 · 35 | -4.20 $ · 4 % (nec. 78 %) · t -27.9 · 159 | -0.48 $ · 0 % · t -4.1 · 3 |
| mitad a 2x, resto trailing 40 % | -3.68 $ · 7 % (nec. 54 %) · t -24.8 · 292 | -1.91 $ · 18 % (nec. 49 %) · t -5.0 · 56 | -2.84 $ · 10 % (nec. 50 %) · t -10.1 · 105 | -1.19 $ · 15 % (nec. 36 %) · t -6.3 · 162 | -1.12 $ · 23 % (nec. 58 %) · t -2.5 · 13 | -3.60 $ · 6 % (nec. 79 %) · t -9.9 · 35 | -3.04 $ · 6 % (nec. 56 %) · t -14.5 · 159 | -0.39 $ · 33 % (nec. 94 %) · t -1.8 · 3 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
