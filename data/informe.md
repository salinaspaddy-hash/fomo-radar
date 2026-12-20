# Prueba en papel del radar

Actualizado: 2026-12-20 10:05 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **663** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 663 | 9.4 % | 72 % | 10.3 % | -2468.88 $ | -2489.44 $ | -3.755 $ | -42.1 |
| Alertas de explosión | 435 | 7.6 % | 74 % | 9.4 % | -1746.62 $ | -1757.49 $ | -4.040 $ | -40.0 |
| Momentum | 218 | 12.4 % | 68 % | 12.4 % | -709.92 $ | -719.39 $ | -3.300 $ | -19.1 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 46 | 10.9 % | 68 % | 13.0 % | -131.05 $ | -134.77 $ | -2.930 $ | -9.0 |
| Sin filtro ENTRAR YA | 617 | 9.2 % | 72 % | 10.0 % | -2337.84 $ | -2354.68 $ | -3.816 $ | -41.4 |
| Anti-scam (todas) | 284 | 13.4 % | 65 % | 12.7 % | -814.05 $ | -831.56 $ | -2.928 $ | -19.3 |
| **Anti-scam desde 17/12 17:00** | 265 | 12.5 % | 66 % | 12.5 % | -791.85 $ | -808.49 $ | -3.051 $ | -20.3 |
| Rechazadas por anti-scam | 379 | 6.3 % | 80 % | 8.4 % | -1654.83 $ | -1657.89 $ | -4.374 $ | -45.9 |
| **Anti-scam v2 desde 17/12 18:50** | 176 | 13.1 % | 68 % | 11.9 % | -528.85 $ | -540.45 $ | -3.071 $ | -16.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 427 | 7.3 % | 76 % | 9.8 % | -1776.35 $ | -1783.24 $ | -4.176 $ | -42.2 |

Cierres: liquidez desaparecida (rug): 445, stop -30 %: 168, cierre a las 24h: 27, TP hecho; resto al stop: 23

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts), MISANTHROPIC (+4.52 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 59 | 18.6 % | 70 % | -164.75 $ | -169.30 $ | -2.869 $ | -8.0 |
| Azar + anti-scam v1 · plan | 49 | 22.4 % | 68 % | -113.75 $ | -117.92 $ | -2.407 $ | -6.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 194 | 18.6 % | 66 % | -576.62 $ | -581.70 $ | -2.998 $ | -11.3 |
| 20 holders + anti-scam v2 · plan | 72 | 16.7 % | 55 % | -184.85 $ | -188.86 $ | -2.623 $ | -6.3 |
| Control sin filtro · plan | 59 | 0.0 % | – | -229.29 $ | -232.83 $ | -3.946 $ | -14.6 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 13 · confluencia 105

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 22 | 13.6 % | 63 % | -33.36 $ | -34.70 $ | -1.577 $ | -4.3 |
| Copia top semanal · espejo | 20 | 25.0 % | 69 % | -23.99 $ | -25.16 $ | -1.258 $ | -2.7 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 18 | 27.8 % | 71 % | -22.94 $ | -23.87 $ | -1.326 $ | -2.5 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 19 | 10.5 % | 58 % | -33.03 $ | -34.12 $ | -1.796 $ | -4.5 |
| Copia anti-scam v2 · espejo | 17 | 23.5 % | 69 % | -23.66 $ | -24.59 $ | -1.446 $ | -2.7 |
| Confluencia anti-scam v2 · plan | 695 | 12.4 % | 30 % | -1067.18 $ | -1121.01 $ | -1.613 $ | -9.6 |
| Confluencia (3+ top) · plan | 806 | 12.3 % | 31 % | -1271.06 $ | -1333.32 $ | -1.654 $ | -10.4 |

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
| plan actual (−30 %, mitad a 2x) | -3.96 $ · 3 % (nec. 75 %) · t -30.7 · 236 | -2.48 $ · 14 % (nec. 68 %) · t -7.3 · 44 | -3.33 $ · 4 % (nec. 67 %) · t -13.4 · 81 | -0.67 $ · 20 % (nec. 30 %) · t -1.4 · 103 | -0.76 $ · 29 % (nec. 49 %) · t -1.0 · 7 | -3.56 $ · 7 % (nec. 79 %) · t -8.7 · 29 | -3.38 $ · 2 % (nec. 73 %) · t -16.2 · 119 | -0.61 $ · 0 % · t – · 2 |
| todo a +20 %, stop −30 % | -1.40 $ · 60 % (nec. 88 %) · t -8.1 · 236 | -1.66 $ · 43 % (nec. 86 %) · t -4.8 · 44 | -1.00 $ · 65 % (nec. 87 %) · t -3.7 · 81 | -0.92 $ · 48 % (nec. 80 %) · t -5.6 · 103 | -0.44 $ · 57 % (nec. 75 %) · t -0.9 · 7 | -0.80 $ · 72 % (nec. 89 %) · t -1.8 · 29 | -2.24 $ · 42 % (nec. 87 %) · t -8.8 · 119 | -0.61 $ · 0 % · t – · 2 |
| todo a +30 %, stop −20 % | -1.87 $ · 44 % (nec. 79 %) · t -9.9 · 236 | -1.84 $ · 25 % (nec. 73 %) · t -5.3 · 44 | -1.20 $ · 52 % (nec. 77 %) · t -4.0 · 81 | -0.90 $ · 31 % (nec. 63 %) · t -5.5 · 103 | -0.32 $ · 43 % (nec. 56 %) · t -0.6 · 7 | -1.01 $ · 59 % (nec. 79 %) · t -2.0 · 29 | -2.22 $ · 36 % (nec. 78 %) · t -8.3 · 119 | -0.61 $ · 0 % · t – · 2 |
| todo a +50 %, stop −30 % | -2.55 $ · 31 % (nec. 69 %) · t -12.0 · 236 | -1.63 $ · 32 % (nec. 63 %) · t -3.8 · 44 | -1.53 $ · 44 % (nec. 68 %) · t -4.1 · 81 | -0.89 $ · 31 % (nec. 53 %) · t -4.3 · 103 | -0.98 $ · 29 % (nec. 61 %) · t -1.6 · 7 | -2.08 $ · 34 % (nec. 70 %) · t -3.6 · 29 | -2.12 $ · 35 % (nec. 68 %) · t -6.9 · 119 | -0.61 $ · 0 % · t – · 2 |
| mitad a +30 %, resto a 2x o a 0 % | -2.56 $ · 22 % (nec. 69 %) · t -14.5 · 236 | -1.92 $ · 32 % (nec. 76 %) · t -5.0 · 44 | -1.66 $ · 37 % (nec. 69 %) · t -5.1 · 81 | -0.96 $ · 39 % (nec. 69 %) · t -5.0 · 103 | -0.24 $ · 57 % (nec. 65 %) · t -0.4 · 7 | -2.04 $ · 24 % (nec. 68 %) · t -4.4 · 29 | -2.19 $ · 29 % (nec. 63 %) · t -7.3 · 119 | -0.61 $ · 0 % · t – · 2 |
| salir a los 30 min (stop −30 %) | -4.59 $ · 1 % (nec. 72 %) · t -51.5 · 236 | -3.00 $ · 7 % (nec. 65 %) · t -9.4 · 44 | -4.36 $ · 2 % (nec. 78 %) · t -25.3 · 81 | -0.84 $ · 18 % (nec. 33 %) · t -2.3 · 103 | -0.55 $ · 29 % (nec. 73 %) · t -1.5 · 7 | -3.85 $ · 7 % (nec. 88 %) · t -9.5 · 29 | -4.59 $ · 0 % · t -36.6 · 119 | -0.60 $ · 0 % · t – · 2 |
| mitad a 2x, resto trailing 40 % | -3.77 $ · 6 % (nec. 55 %) · t -23.3 · 236 | -2.21 $ · 16 % (nec. 52 %) · t -5.4 · 44 | -3.09 $ · 9 % (nec. 52 %) · t -10.2 · 81 | -0.94 $ · 20 % (nec. 37 %) · t -3.7 · 103 | -0.76 $ · 29 % (nec. 49 %) · t -1.0 · 7 | -3.56 $ · 7 % (nec. 79 %) · t -8.7 · 29 | -3.28 $ · 3 % (nec. 50 %) · t -14.3 · 119 | -0.61 $ · 0 % · t – · 2 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
