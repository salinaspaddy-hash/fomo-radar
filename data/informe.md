# Prueba en papel del radar

Actualizado: 2026-12-22 18:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1156** · abiertas: **14**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1156 | 10.9 % | 70 % | 12.8 % | -4185.32 $ | -4218.83 $ | -3.650 $ | -49.3 |
| Alertas de explosión | 762 | 8.5 % | 73 % | 11.4 % | -2993.06 $ | -3012.42 $ | -3.953 $ | -49.0 |
| Momentum | 382 | 15.2 % | 66 % | 16.0 % | -1176.02 $ | -1189.97 $ | -3.115 $ | -20.8 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 68 | 19.1 % | 49 % | 20.6 % | -141.71 $ | -147.58 $ | -2.170 $ | -4.3 |
| Sin filtro ENTRAR YA | 1088 | 10.4 % | 73 % | 12.3 % | -4043.61 $ | -4071.25 $ | -3.742 $ | -52.5 |
| Anti-scam (todas) | 430 | 14.7 % | 61 % | 14.0 % | -1158.43 $ | -1185.75 $ | -2.758 $ | -19.9 |
| **Anti-scam desde 17/12 17:00** | 411 | 14.1 % | 61 % | 13.9 % | -1136.23 $ | -1162.68 $ | -2.829 $ | -20.3 |
| Rechazadas por anti-scam | 726 | 8.7 % | 78 % | 12.1 % | -3026.89 $ | -3033.08 $ | -4.178 $ | -53.3 |
| **Anti-scam v2 desde 17/12 18:50** | 288 | 14.2 % | 61 % | 13.2 % | -776.77 $ | -795.50 $ | -2.762 $ | -16.2 |
| Rechazadas por v2 (desde 17/12 18:50) | 808 | 9.5 % | 75 % | 13.0 % | -3244.88 $ | -3257.58 $ | -4.032 $ | -51.2 |

Cierres: liquidez desaparecida (rug): 814, stop -30 %: 255, cierre a las 24h: 45, TP hecho; resto al stop: 42

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 127 | 15.7 % | 69 % | -385.05 $ | -394.42 $ | -3.106 $ | -12.9 |
| Azar + anti-scam v1 · plan | 111 | 18.0 % | 68 % | -308.48 $ | -317.35 $ | -2.859 $ | -10.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 508 | 18.3 % | 66 % | -1479.58 $ | -1494.15 $ | -2.941 $ | -20.1 |
| 20 holders + anti-scam v2 · plan | 201 | 16.9 % | 54 % | -463.40 $ | -474.76 $ | -2.362 $ | -10.1 |
| Control sin filtro · plan | 273 | 0.0 % | – | -1108.77 $ | -1124.08 $ | -4.117 $ | -35.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 26 · confluencia 110

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 83 | 14.5 % | 50 % | -122.77 $ | -128.87 $ | -1.553 $ | -6.5 |
| Copia top semanal · espejo | 92 | 23.9 % | 37 % | -55.89 $ | -63.35 $ | -0.689 $ | -1.9 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 90 | 24.4 % | 37 % | -54.84 $ | -62.07 $ | -0.690 $ | -1.8 |
| Copia con 2+ traders vigilados · plan | 1 | 100.0 % | – | +1.56 $ | +1.41 $ | +1.410 $ | – |
| Copia anti-scam v2 · plan | 73 | 12.3 % | 43 % | -109.38 $ | -114.50 $ | -1.568 $ | -5.9 |
| Copia anti-scam v2 · espejo | 81 | 22.2 % | 39 % | -60.34 $ | -66.47 $ | -0.821 $ | -2.5 |
| Confluencia anti-scam v2 · plan | 1306 | 14.9 % | 32 % | -1795.84 $ | -1898.00 $ | -1.453 $ | -12.0 |
| Confluencia (3+ top) · plan | 1521 | 14.3 % | 32 % | -2215.98 $ | -2334.37 $ | -1.535 $ | -13.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.44 $ · 6 % (nec. 66 %) · t -35.8 · 651 | -1.72 $ · 20 % (nec. 57 %) · t -7.6 · 163 | -2.74 $ · 8 % (nec. 54 %) · t -13.9 · 214 | -1.02 $ · 17 % (nec. 35 %) · t -8.6 · 647 | -1.15 $ · 18 % (nec. 47 %) · t -3.6 · 38 | -3.13 $ · 10 % (nec. 69 %) · t -12.3 · 91 | -2.83 $ · 8 % (nec. 71 %) · t -22.6 · 367 | -0.53 $ · 7 % (nec. 38 %) · t -2.7 · 29 |
| todo a +20 %, stop −30 % | -1.37 $ · 59 % (nec. 87 %) · t -13.6 · 651 | -0.79 $ · 58 % (nec. 83 %) · t -5.4 · 163 | -0.91 $ · 64 % (nec. 86 %) · t -5.9 · 214 | -0.82 $ · 47 % (nec. 78 %) · t -13.7 · 647 | -0.75 $ · 47 % (nec. 77 %) · t -3.3 · 38 | -1.00 $ · 65 % (nec. 88 %) · t -4.2 · 91 | -1.66 $ · 46 % (nec. 85 %) · t -12.6 · 367 | -0.58 $ · 7 % (nec. 65 %) · t -3.2 · 29 |
| todo a +30 %, stop −20 % | -1.66 $ · 45 % (nec. 78 %) · t -14.9 · 651 | -0.87 $ · 42 % (nec. 69 %) · t -5.5 · 163 | -0.99 $ · 51 % (nec. 74 %) · t -5.7 · 214 | -0.85 $ · 29 % (nec. 61 %) · t -14.6 · 647 | -0.69 $ · 32 % (nec. 59 %) · t -3.1 · 38 | -1.13 $ · 53 % (nec. 78 %) · t -4.2 · 91 | -1.65 $ · 39 % (nec. 76 %) · t -11.9 · 367 | -0.54 $ · 7 % (nec. 52 %) · t -3.0 · 29 |
| todo a +50 %, stop −30 % | -2.08 $ · 35 % (nec. 68 %) · t -16.3 · 651 | -0.93 $ · 38 % (nec. 58 %) · t -4.6 · 163 | -1.23 $ · 44 % (nec. 65 %) · t -5.7 · 214 | -0.95 $ · 27 % (nec. 51 %) · t -12.5 · 647 | -0.69 $ · 34 % (nec. 54 %) · t -2.3 · 38 | -1.71 $ · 38 % (nec. 69 %) · t -5.4 · 91 | -1.87 $ · 33 % (nec. 66 %) · t -11.8 · 367 | -0.53 $ · 7 % (nec. 38 %) · t -2.7 · 29 |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 28 % (nec. 71 %) · t -20.2 · 651 | -1.09 $ · 43 % (nec. 74 %) · t -6.3 · 163 | -1.38 $ · 38 % (nec. 66 %) · t -7.2 · 214 | -0.91 $ · 37 % (nec. 67 %) · t -13.0 · 647 | -0.84 $ · 45 % (nec. 79 %) · t -3.5 · 38 | -1.97 $ · 29 % (nec. 73 %) · t -7.7 · 91 | -1.78 $ · 31 % (nec. 64 %) · t -11.6 · 367 | -0.50 $ · 7 % (nec. 31 %) · t -2.4 · 29 |
| salir a los 30 min (stop −30 %) | -3.93 $ · 5 % (nec. 53 %) · t -37.3 · 651 | -1.52 $ · 17 % (nec. 39 %) · t -4.9 · 163 | -3.43 $ · 6 % (nec. 41 %) · t -14.3 · 214 | -0.74 $ · 18 % (nec. 30 %) · t -4.5 · 647 | -0.46 $ · 32 % (nec. 57 %) · t -2.1 · 38 | -3.49 $ · 5 % (nec. 83 %) · t -14.9 · 91 | -3.69 $ · 5 % (nec. 79 %) · t -33.6 · 367 | -0.50 $ · 0 % · t -3.0 · 29 |
| mitad a 2x, resto trailing 40 % | -3.18 $ · 9 % (nec. 48 %) · t -26.6 · 651 | -1.29 $ · 21 % (nec. 40 %) · t -5.0 · 163 | -2.45 $ · 11 % (nec. 43 %) · t -11.2 · 214 | -0.93 $ · 17 % (nec. 32 %) · t -7.9 · 647 | -1.15 $ · 18 % (nec. 47 %) · t -3.9 · 38 | -3.17 $ · 10 % (nec. 74 %) · t -13.2 · 91 | -2.67 $ · 9 % (nec. 54 %) · t -18.4 · 367 | -0.51 $ · 7 % (nec. 33 %) · t -2.5 · 29 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
