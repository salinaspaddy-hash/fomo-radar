# Prueba en papel del radar

Actualizado: 2026-12-20 19:47 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **758** · abiertas: **24**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 758 | 10.2 % | 74 % | 11.6 % | -2802.02 $ | -2824.30 $ | -3.726 $ | -44.3 |
| Alertas de explosión | 495 | 7.5 % | 75 % | 9.7 % | -1994.15 $ | -2005.75 $ | -4.052 $ | -43.2 |
| Momentum | 253 | 15.0 % | 72 % | 15.8 % | -795.52 $ | -806.00 $ | -3.186 $ | -19.5 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 46 | 10.9 % | 68 % | 13.0 % | -131.05 $ | -134.77 $ | -2.930 $ | -9.0 |
| Sin filtro ENTRAR YA | 712 | 10.1 % | 74 % | 11.5 % | -2670.98 $ | -2689.53 $ | -3.777 $ | -43.5 |
| Anti-scam (todas) | 298 | 13.4 % | 65 % | 12.8 % | -852.30 $ | -870.87 $ | -2.922 $ | -19.8 |
| **Anti-scam desde 17/12 17:00** | 279 | 12.5 % | 67 % | 12.5 % | -830.11 $ | -847.80 $ | -3.039 $ | -20.9 |
| Rechazadas por anti-scam | 460 | 8.0 % | 81 % | 10.9 % | -1949.72 $ | -1953.43 $ | -4.247 $ | -45.7 |
| **Anti-scam v2 desde 17/12 18:50** | 189 | 13.2 % | 69 % | 12.2 % | -562.01 $ | -574.65 $ | -3.040 $ | -17.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 509 | 8.6 % | 78 % | 11.8 % | -2076.34 $ | -2083.89 $ | -4.094 $ | -43.5 |

Cierres: liquidez desaparecida (rug): 527, stop -30 %: 176, cierre a las 24h: 31, TP hecho; resto al stop: 24

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts), MISANTHROPIC (+4.52 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 68 | 17.6 % | 71 % | -198.59 $ | -203.66 $ | -2.995 $ | -9.1 |
| Azar + anti-scam v1 · plan | 57 | 21.1 % | 69 % | -142.49 $ | -147.19 $ | -2.582 $ | -7.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 267 | 18.4 % | 66 % | -783.65 $ | -790.86 $ | -2.962 $ | -13.8 |
| 20 holders + anti-scam v2 · plan | 102 | 17.6 % | 56 % | -255.27 $ | -261.08 $ | -2.560 $ | -7.6 |
| Control sin filtro · plan | 94 | 0.0 % | – | -369.73 $ | -375.39 $ | -3.994 $ | -19.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 100

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 28 | 17.9 % | 72 % | -38.10 $ | -39.70 $ | -1.418 $ | -4.7 |
| Copia top semanal · espejo | 24 | 33.3 % | 72 % | -23.18 $ | -24.76 $ | -1.032 $ | -2.5 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 22 | 36.4 % | 74 % | -22.13 $ | -23.47 $ | -1.067 $ | -2.4 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 23 | 8.7 % | 56 % | -38.13 $ | -39.22 $ | -1.705 $ | -5.0 |
| Copia anti-scam v2 · espejo | 19 | 26.3 % | 66 % | -23.21 $ | -24.28 $ | -1.278 $ | -2.5 |
| Confluencia anti-scam v2 · plan | 778 | 12.6 % | 31 % | -1188.88 $ | -1248.93 $ | -1.605 $ | -10.4 |
| Confluencia (3+ top) · plan | 903 | 12.5 % | 32 % | -1416.53 $ | -1486.05 $ | -1.646 $ | -11.3 |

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
| plan actual (−30 %, mitad a 2x) | -3.77 $ · 4 % (nec. 75 %) · t -32.2 · 326 | -2.19 $ · 18 % (nec. 69 %) · t -7.5 · 61 | -3.02 $ · 7 % (nec. 69 %) · t -13.9 · 117 | -1.01 $ · 16 % (nec. 32 %) · t -3.7 · 186 | -1.12 $ · 20 % (nec. 56 %) · t -2.8 · 15 | -3.51 $ · 8 % (nec. 78 %) · t -9.5 · 37 | -3.14 $ · 5 % (nec. 65 %) · t -16.8 · 174 | -1.19 $ · 17 % (nec. 98 %) · t -1.5 · 6 |
| todo a +20 %, stop −30 % | -1.37 $ · 60 % (nec. 87 %) · t -9.4 · 326 | -1.37 $ · 49 % (nec. 86 %) · t -4.8 · 61 | -0.92 $ · 67 % (nec. 87 %) · t -4.2 · 117 | -1.01 $ · 42 % (nec. 79 %) · t -8.6 · 186 | -0.30 $ · 60 % (nec. 73 %) · t -1.0 · 15 | -0.81 $ · 73 % (nec. 89 %) · t -2.1 · 37 | -1.94 $ · 44 % (nec. 86 %) · t -9.6 · 174 | -1.19 $ · 17 % (nec. 98 %) · t -1.5 · 6 |
| todo a +30 %, stop −20 % | -1.85 $ · 44 % (nec. 79 %) · t -11.5 · 326 | -1.65 $ · 28 % (nec. 72 %) · t -5.7 · 61 | -1.11 $ · 53 % (nec. 77 %) · t -4.5 · 117 | -1.00 $ · 26 % (nec. 62 %) · t -8.8 · 186 | -0.02 $ · 53 % (nec. 54 %) · t -0.1 · 15 | -1.20 $ · 54 % (nec. 79 %) · t -2.7 · 37 | -1.94 $ · 38 % (nec. 78 %) · t -9.0 · 174 | -1.19 $ · 17 % (nec. 98 %) · t -1.5 · 6 |
| todo a +50 %, stop −30 % | -2.37 $ · 33 % (nec. 69 %) · t -13.0 · 326 | -1.38 $ · 34 % (nec. 61 %) · t -3.8 · 61 | -1.22 $ · 48 % (nec. 67 %) · t -4.0 · 117 | -1.07 $ · 25 % (nec. 52 %) · t -7.4 · 186 | -0.45 $ · 40 % (nec. 54 %) · t -1.0 · 15 | -2.10 $ · 35 % (nec. 70 %) · t -4.1 · 37 | -2.00 $ · 34 % (nec. 67 %) · t -8.2 · 174 | -1.19 $ · 17 % (nec. 98 %) · t -1.5 · 6 |
| mitad a +30 %, resto a 2x o a 0 % | -2.42 $ · 24 % (nec. 68 %) · t -15.5 · 326 | -1.59 $ · 34 % (nec. 70 %) · t -4.7 · 61 | -1.40 $ · 40 % (nec. 67 %) · t -5.1 · 117 | -1.10 $ · 33 % (nec. 69 %) · t -8.3 · 186 | -0.32 $ · 60 % (nec. 75 %) · t -0.9 · 15 | -2.11 $ · 27 % (nec. 71 %) · t -4.9 · 37 | -1.97 $ · 30 % (nec. 65 %) · t -8.3 · 174 | -1.19 $ · 17 % (nec. 98 %) · t -1.5 · 6 |
| salir a los 30 min (stop −30 %) | -4.43 $ · 2 % (nec. 69 %) · t -48.6 · 326 | -2.68 $ · 10 % (nec. 66 %) · t -9.1 · 61 | -4.08 $ · 5 % (nec. 66 %) · t -21.8 · 117 | -1.00 $ · 17 % (nec. 36 %) · t -4.4 · 186 | -0.25 $ · 33 % (nec. 50 %) · t -1.0 · 15 | -3.84 $ · 8 % (nec. 87 %) · t -10.5 · 37 | -4.15 $ · 3 % (nec. 78 %) · t -28.5 · 174 | -1.23 $ · 0 % · t -1.6 · 6 |
| mitad a 2x, resto trailing 40 % | -3.57 $ · 7 % (nec. 53 %) · t -24.6 · 326 | -1.82 $ · 20 % (nec. 50 %) · t -5.0 · 61 | -2.69 $ · 11 % (nec. 48 %) · t -9.7 · 117 | -1.16 $ · 16 % (nec. 38 %) · t -6.8 · 186 | -1.12 $ · 20 % (nec. 56 %) · t -2.8 · 15 | -3.51 $ · 8 % (nec. 78 %) · t -9.5 · 37 | -3.04 $ · 6 % (nec. 55 %) · t -15.1 · 174 | -1.19 $ · 17 % (nec. 98 %) · t -1.5 · 6 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
