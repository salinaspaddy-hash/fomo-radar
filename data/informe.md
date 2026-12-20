# Prueba en papel del radar

Actualizado: 2026-12-20 22:35 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **789** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 789 | 10.0 % | 70 % | 11.4 % | -2900.88 $ | -2923.96 $ | -3.706 $ | -41.7 |
| Alertas de explosión | 515 | 7.4 % | 75 % | 9.5 % | -2077.31 $ | -2089.43 $ | -4.057 $ | -44.4 |
| Momentum | 264 | 14.8 % | 65 % | 15.5 % | -811.22 $ | -821.97 $ | -3.114 $ | -16.5 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 48 | 12.5 % | 39 % | 14.6 % | -109.01 $ | -112.73 $ | -2.349 $ | -3.7 |
| Sin filtro ENTRAR YA | 741 | 9.9 % | 74 % | 11.2 % | -2791.87 $ | -2811.22 $ | -3.794 $ | -45.1 |
| Anti-scam (todas) | 312 | 13.1 % | 60 % | 12.5 % | -875.30 $ | -894.51 $ | -2.867 $ | -17.2 |
| **Anti-scam desde 17/12 17:00** | 293 | 12.3 % | 60 % | 12.3 % | -853.10 $ | -871.45 $ | -2.974 $ | -17.7 |
| Rechazadas por anti-scam | 477 | 8.0 % | 82 % | 10.7 % | -2025.57 $ | -2029.44 $ | -4.255 $ | -47.0 |
| **Anti-scam v2 desde 17/12 18:50** | 203 | 12.8 % | 60 % | 11.8 % | -585.01 $ | -598.30 $ | -2.947 $ | -13.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 526 | 8.6 % | 78 % | 11.6 % | -2152.19 $ | -2159.90 $ | -4.106 $ | -44.7 |

Cierres: liquidez desaparecida (rug): 547, stop -30 %: 186, cierre a las 24h: 32, TP hecho; resto al stop: 24

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 73 | 19.2 % | 73 % | -205.07 $ | -210.57 $ | -2.885 $ | -9.1 |
| Azar + anti-scam v1 · plan | 61 | 23.0 % | 72 % | -148.90 $ | -153.91 $ | -2.523 $ | -7.1 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 289 | 18.0 % | 64 % | -851.02 $ | -859.37 $ | -2.974 $ | -14.2 |
| 20 holders + anti-scam v2 · plan | 111 | 18.0 % | 52 % | -267.51 $ | -274.12 $ | -2.470 $ | -7.2 |
| Control sin filtro · plan | 106 | 0.0 % | – | -426.02 $ | -432.11 $ | -4.077 $ | -21.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 92

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 30 | 20.0 % | 74 % | -39.92 $ | -41.65 $ | -1.388 $ | -4.8 |
| Copia top semanal · espejo | 27 | 29.6 % | 71 % | -27.27 $ | -28.85 $ | -1.069 $ | -2.9 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 25 | 32.0 % | 73 % | -26.23 $ | -27.56 $ | -1.103 $ | -2.8 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 25 | 12.0 % | 64 % | -39.95 $ | -41.17 $ | -1.647 $ | -5.1 |
| Copia anti-scam v2 · espejo | 22 | 22.7 % | 65 % | -27.30 $ | -28.37 $ | -1.290 $ | -3.0 |
| Confluencia anti-scam v2 · plan | 819 | 13.3 % | 30 % | -1166.71 $ | -1231.18 $ | -1.503 $ | -9.2 |
| Confluencia (3+ top) · plan | 949 | 13.1 % | 30 % | -1409.35 $ | -1483.68 $ | -1.563 $ | -10.3 |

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
| plan actual (−30 %, mitad a 2x) | -3.69 $ · 5 % (nec. 61 %) · t -27.1 · 349 | -1.85 $ · 20 % (nec. 51 %) · t -4.2 · 71 | -2.79 $ · 9 % (nec. 50 %) · t -9.6 · 127 | -0.93 $ · 16 % (nec. 31 %) · t -3.6 · 220 | -0.92 $ · 25 % (nec. 53 %) · t -2.2 · 16 | -3.25 $ · 12 % (nec. 82 %) · t -9.0 · 42 | -3.20 $ · 5 % (nec. 62 %) · t -18.0 · 192 | -1.07 $ · 14 % (nec. 97 %) · t -1.6 · 7 |
| todo a +20 %, stop −30 % | -1.32 $ · 61 % (nec. 87 %) · t -9.4 · 349 | -1.17 $ · 54 % (nec. 85 %) · t -4.5 · 71 | -0.84 $ · 68 % (nec. 86 %) · t -4.1 · 127 | -0.95 $ · 44 % (nec. 79 %) · t -8.9 · 220 | -0.25 $ · 62 % (nec. 74 %) · t -0.9 · 16 | -0.72 $ · 74 % (nec. 89 %) · t -2.1 · 42 | -2.01 $ · 43 % (nec. 86 %) · t -10.4 · 192 | -1.07 $ · 14 % (nec. 97 %) · t -1.6 · 7 |
| todo a +30 %, stop −20 % | -1.76 $ · 46 % (nec. 79 %) · t -11.4 · 349 | -1.43 $ · 34 % (nec. 72 %) · t -5.2 · 71 | -0.98 $ · 55 % (nec. 76 %) · t -4.2 · 127 | -0.95 $ · 27 % (nec. 62 %) · t -9.2 · 220 | +0.05 $ · 56 % (nec. 54 %) · t +0.2 · 16 | -1.02 $ · 57 % (nec. 79 %) · t -2.5 · 42 | -2.00 $ · 37 % (nec. 78 %) · t -9.8 · 192 | -1.07 $ · 14 % (nec. 97 %) · t -1.6 · 7 |
| todo a +50 %, stop −30 % | -2.28 $ · 34 % (nec. 69 %) · t -12.8 · 349 | -1.37 $ · 35 % (nec. 62 %) · t -4.1 · 71 | -1.17 $ · 48 % (nec. 67 %) · t -4.0 · 127 | -1.03 $ · 25 % (nec. 52 %) · t -7.9 · 220 | -0.30 $ · 44 % (nec. 53 %) · t -0.7 · 16 | -1.95 $ · 38 % (nec. 72 %) · t -4.1 · 42 | -2.17 $ · 32 % (nec. 68 %) · t -9.4 · 192 | -1.07 $ · 14 % (nec. 97 %) · t -1.6 · 7 |
| mitad a +30 %, resto a 2x o a 0 % | -2.37 $ · 25 % (nec. 68 %) · t -15.7 · 349 | -1.44 $ · 37 % (nec. 68 %) · t -4.6 · 71 | -1.32 $ · 40 % (nec. 66 %) · t -5.1 · 127 | -1.06 $ · 33 % (nec. 67 %) · t -8.6 · 220 | -0.29 $ · 62 % (nec. 76 %) · t -0.9 · 16 | -1.87 $ · 31 % (nec. 71 %) · t -4.6 · 42 | -2.10 $ · 29 % (nec. 65 %) · t -9.5 · 192 | -1.07 $ · 14 % (nec. 97 %) · t -1.6 · 7 |
| salir a los 30 min (stop −30 %) | -4.27 $ · 3 % (nec. 45 %) · t -29.9 · 349 | -1.98 $ · 13 % (nec. 34 %) · t -3.4 · 71 | -3.60 $ · 7 % (nec. 40 %) · t -10.2 · 127 | -1.02 $ · 16 % (nec. 37 %) · t -5.1 · 220 | -0.23 $ · 38 % (nec. 54 %) · t -1.0 · 16 | -3.68 $ · 7 % (nec. 86 %) · t -10.5 · 42 | -4.13 $ · 4 % (nec. 77 %) · t -29.5 · 192 | -1.11 $ · 0 % · t -1.6 · 7 |
| mitad a 2x, resto trailing 40 % | -3.49 $ · 7 % (nec. 49 %) · t -22.7 · 349 | -1.49 $ · 21 % (nec. 41 %) · t -3.3 · 71 | -2.46 $ · 13 % (nec. 42 %) · t -7.8 · 127 | -1.11 $ · 16 % (nec. 37 %) · t -7.0 · 220 | -0.86 $ · 25 % (nec. 50 %) · t -1.9 · 16 | -3.25 $ · 12 % (nec. 82 %) · t -9.0 · 42 | -3.11 $ · 6 % (nec. 55 %) · t -16.3 · 192 | -1.07 $ · 14 % (nec. 97 %) · t -1.6 · 7 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
