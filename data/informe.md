# Prueba en papel del radar

Actualizado: 2026-12-19 21:19 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **530** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 530 | 7.9 % | 72 % | 8.3 % | -2007.10 $ | -2023.34 $ | -3.818 $ | -39.8 |
| Alertas de explosión | 351 | 7.1 % | 74 % | 8.3 % | -1416.58 $ | -1425.38 $ | -4.061 $ | -37.0 |
| Momentum | 170 | 8.8 % | 66 % | 8.8 % | -578.56 $ | -585.79 $ | -3.446 $ | -18.6 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 495 | 7.9 % | 72 % | 8.3 % | -1901.18 $ | -1914.78 $ | -3.868 $ | -38.8 |
| Anti-scam (todas) | 243 | 11.5 % | 65 % | 10.7 % | -719.72 $ | -733.63 $ | -3.019 $ | -19.1 |
| **Anti-scam desde 17/12 17:00** | 224 | 10.3 % | 68 % | 10.3 % | -697.52 $ | -710.57 $ | -3.172 $ | -20.6 |
| Rechazadas por anti-scam | 287 | 4.9 % | 81 % | 6.3 % | -1287.38 $ | -1289.70 $ | -4.494 $ | -44.8 |
| **Anti-scam v2 desde 17/12 18:50** | 143 | 10.5 % | 71 % | 9.1 % | -454.82 $ | -463.49 $ | -3.241 $ | -17.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 327 | 5.8 % | 75 % | 8.0 % | -1388.60 $ | -1394.09 $ | -4.263 $ | -39.6 |

Cierres: liquidez desaparecida (rug): 343, stop -30 %: 148, cierre a las 24h: 23, TP hecho; resto al stop: 16

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), MISANTHROPIC (+4.52 $, momentum), LAURA (+4.44 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 39 | 20.5 % | 65 % | -95.06 $ | -98.33 $ | -2.521 $ | -5.5 |
| Azar + anti-scam v1 · plan | 34 | 23.5 % | 63 % | -69.56 $ | -72.64 $ | -2.136 $ | -4.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 130 | 20.0 % | 66 % | -386.54 $ | -389.41 $ | -2.995 $ | -8.5 |
| 20 holders + anti-scam v2 · plan | 46 | 13.0 % | 56 % | -136.71 $ | -139.16 $ | -3.025 $ | -6.0 |
| Control sin filtro · plan | 13 | 0.0 % | – | -46.89 $ | -47.52 $ | -3.655 $ | -5.6 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 11 · confluencia 99

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 16 | 6.2 % | 85 % | -27.31 $ | -28.33 $ | -1.771 $ | -4.6 |
| Copia top semanal · espejo | 14 | 28.6 % | 64 % | -13.44 $ | -14.18 $ | -1.013 $ | -1.8 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 12 | 33.3 % | 68 % | -12.40 $ | -12.89 $ | -1.074 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 14 | 7.1 % | 86 % | -26.46 $ | -27.37 $ | -1.955 $ | -4.8 |
| Copia anti-scam v2 · espejo | 12 | 33.3 % | 68 % | -12.60 $ | -13.22 $ | -1.101 $ | -1.7 |
| Confluencia anti-scam v2 · plan | 531 | 11.7 % | 35 % | -934.43 $ | -975.63 $ | -1.837 $ | -12.1 |
| Confluencia (3+ top) · plan | 620 | 11.6 % | 34 % | -1092.94 $ | -1140.64 $ | -1.840 $ | -11.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.12 $ · 9 % (nec. 70 %) · t -22.9 · 284 | -2.12 $ · 13 % (nec. 62 %) · t -12.0 · 158 | -2.58 $ · 9 % (nec. 57 %) · t -9.2 · 75 | -1.16 $ · 14 % (nec. 38 %) · t -9.6 · 348 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.09 $ · 32 % (nec. 53 %) · t -1.6 · 19 | -1.46 $ · 12 % (nec. 33 %) · t -2.0 · 25 | -0.31 $ · 0 % · t – · 1 |
| todo a +20 %, stop −30 % | -1.16 $ · 60 % (nec. 86 %) · t -8.2 · 284 | -0.54 $ · 66 % (nec. 82 %) · t -3.8 · 158 | -0.86 $ · 60 % (nec. 84 %) · t -3.6 · 75 | -0.81 $ · 44 % (nec. 77 %) · t -10.8 · 348 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.45 $ · 74 % (nec. 86 %) · t -1.0 · 19 | -1.37 $ · 52 % (nec. 86 %) · t -2.7 · 25 | -0.31 $ · 0 % · t – · 1 |
| todo a +30 %, stop −20 % | -1.49 $ · 42 % (nec. 76 %) · t -9.7 · 284 | -0.68 $ · 46 % (nec. 67 %) · t -4.4 · 158 | -1.10 $ · 40 % (nec. 71 %) · t -4.3 · 75 | -0.72 $ · 31 % (nec. 59 %) · t -9.8 · 348 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.28 $ · 63 % (nec. 71 %) · t -0.6 · 19 | -1.47 $ · 36 % (nec. 74 %) · t -2.9 · 25 | -0.31 $ · 0 % · t – · 1 |
| todo a +50 %, stop −30 % | -2.03 $ · 30 % (nec. 66 %) · t -11.6 · 284 | -1.10 $ · 35 % (nec. 58 %) · t -5.4 · 158 | -1.73 $ · 28 % (nec. 63 %) · t -5.6 · 75 | -0.84 $ · 27 % (nec. 49 %) · t -8.6 · 348 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.30 $ · 53 % (nec. 60 %) · t -0.5 · 19 | -0.82 $ · 48 % (nec. 64 %) · t -1.3 · 25 | -0.31 $ · 0 % · t – · 1 |
| mitad a +30 %, resto a 2x o a 0 % | -2.01 $ · 31 % (nec. 77 %) · t -13.4 · 284 | -0.96 $ · 47 % (nec. 75 %) · t -5.5 · 158 | -1.65 $ · 33 % (nec. 78 %) · t -6.3 · 75 | -0.91 $ · 36 % (nec. 70 %) · t -10.6 · 348 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.45 $ · 53 % (nec. 63 %) · t -0.8 · 19 | -0.71 $ · 44 % (nec. 56 %) · t -1.1 · 25 | -0.31 $ · 0 % · t – · 1 |
| salir a los 30 min (stop −30 %) | -3.25 $ · 9 % (nec. 71 %) · t -22.6 · 284 | -2.15 $ · 14 % (nec. 61 %) · t -10.8 · 158 | -2.56 $ · 8 % (nec. 53 %) · t -8.6 · 75 | -0.64 $ · 15 % (nec. 23 %) · t -1.9 · 348 | -0.10 $ · 0 % · t – · 2 | -1.91 $ · 11 % (nec. 92 %) · t -3.6 · 19 | -2.71 $ · 12 % (nec. 38 %) · t -2.8 · 25 | -0.31 $ · 0 % · t – · 1 |
| mitad a 2x, resto trailing 40 % | -2.90 $ · 11 % (nec. 54 %) · t -17.7 · 284 | -1.78 $ · 16 % (nec. 45 %) · t -7.9 · 158 | -2.50 $ · 11 % (nec. 52 %) · t -8.5 · 75 | -1.09 $ · 14 % (nec. 34 %) · t -9.3 · 348 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.09 $ · 32 % (nec. 53 %) · t -1.6 · 19 | -1.71 $ · 12 % (nec. 46 %) · t -3.0 · 25 | -0.31 $ · 0 % · t – · 1 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.36 $ · 1 % (nec. 79 %) · t -29.4 · 127 | -3.53 $ · 0 % · t -6.2 · 11 | -3.81 $ · 0 % · t -12.3 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.14 $ · 0 % · t -538.8 · 10 | -3.51 $ · 1 % (nec. 73 %) · t -12.7 · 70 | – |
| todo a +20 %, stop −30 % | -1.58 $ · 59 % (nec. 88 %) · t -6.5 · 127 | -2.19 $ · 36 % (nec. 88 %) · t -2.9 · 11 | -1.43 $ · 59 % (nec. 87 %) · t -3.5 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -1.72 $ · 60 % (nec. 90 %) · t -1.9 · 10 | -2.39 $ · 47 % (nec. 89 %) · t -6.9 · 70 | – |
| todo a +30 %, stop −20 % | -2.08 $ · 43 % (nec. 80 %) · t -7.8 · 127 | -2.89 $ · 9 % (nec. 77 %) · t -4.3 · 11 | -1.67 $ · 46 % (nec. 78 %) · t -3.7 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -2.05 $ · 50 % (nec. 83 %) · t -2.0 · 10 | -2.38 $ · 43 % (nec. 81 %) · t -6.4 · 70 | – |
| todo a +50 %, stop −30 % | -2.83 $ · 29 % (nec. 70 %) · t -9.8 · 127 | -2.67 $ · 18 % (nec. 65 %) · t -3.2 · 11 | -1.91 $ · 39 % (nec. 68 %) · t -3.6 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.72 $ · 20 % (nec. 73 %) · t -3.9 · 10 | -2.33 $ · 39 % (nec. 71 %) · t -5.5 · 70 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.94 $ · 17 % (nec. 70 %) · t -12.9 · 127 | -2.99 $ · 18 % (nec. 95 %) · t -4.6 · 11 | -2.30 $ · 24 % (nec. 65 %) · t -5.1 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.62 $ · 0 % · t -7.1 · 10 | -2.21 $ · 36 % (nec. 67 %) · t -5.2 · 70 | – |
| salir a los 30 min (stop −30 %) | -4.93 $ · 0 % · t -74.4 · 127 | -4.26 $ · 0 % · t -9.4 · 11 | -4.71 $ · 0 % · t -27.9 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.14 $ · 0 % · t -538.8 · 10 | -5.06 $ · 0 % · t -107.1 · 70 | – |
| mitad a 2x, resto trailing 40 % | -4.21 $ · 5 % (nec. 59 %) · t -22.1 · 127 | -3.23 $ · 9 % (nec. 57 %) · t -4.1 · 11 | -3.53 $ · 7 % (nec. 53 %) · t -8.5 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.14 $ · 0 % · t -538.8 · 10 | -3.36 $ · 4 % (nec. 50 %) · t -10.6 · 70 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
