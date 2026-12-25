# Prueba en papel del radar

Actualizado: 2026-12-25 05:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1667** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1667 | 12.2 % | 70 % | 14.0 % | -5852.42 $ | -5903.94 $ | -3.542 $ | -55.9 |
| Alertas de explosión | 1080 | 9.6 % | 71 % | 12.7 % | -4099.87 $ | -4131.83 $ | -3.826 $ | -53.5 |
| Momentum | 564 | 16.0 % | 67 % | 16.8 % | -1737.70 $ | -1756.92 $ | -3.115 $ | -25.6 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 116 | 19.0 % | 52 % | 21.6 % | -236.44 $ | -246.64 $ | -2.126 $ | -6.4 |
| Sin filtro ENTRAR YA | 1551 | 11.7 % | 72 % | 13.5 % | -5615.98 $ | -5657.31 $ | -3.648 $ | -58.2 |
| Anti-scam (todas) | 626 | 15.5 % | 60 % | 15.2 % | -1610.75 $ | -1652.32 $ | -2.639 $ | -23.2 |
| **Anti-scam desde 17/12 17:00** | 607 | 15.2 % | 60 % | 15.2 % | -1588.56 $ | -1629.25 $ | -2.684 $ | -23.4 |
| Rechazadas por anti-scam | 1041 | 10.3 % | 78 % | 13.4 % | -4241.67 $ | -4251.63 $ | -4.084 $ | -58.6 |
| **Anti-scam v2 desde 17/12 18:50** | 427 | 15.0 % | 60 % | 14.3 % | -1087.44 $ | -1115.54 $ | -2.613 $ | -19.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 1180 | 11.2 % | 74 % | 14.2 % | -4601.30 $ | -4622.65 $ | -3.917 $ | -56.4 |

Cierres: liquidez desaparecida (rug): 1145, stop -30 %: 384, TP hecho; resto al stop: 73, cierre a las 24h: 65

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 200 | 13.5 % | 70 % | -625.35 $ | -639.97 $ | -3.200 $ | -17.7 |
| Azar + anti-scam v1 · plan | 179 | 15.1 % | 69 % | -528.24 $ | -542.11 $ | -3.029 $ | -15.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 766 | 19.2 % | 65 % | -2048.87 $ | -2073.83 $ | -2.707 $ | -22.8 |
| 20 holders + anti-scam v2 · plan | 315 | 17.1 % | 50 % | -634.82 $ | -653.95 $ | -2.076 $ | -11.0 |
| Control sin filtro · plan | 497 | 0.6 % | 31 % | -2017.85 $ | -2045.19 $ | -4.115 $ | -39.4 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 14 · confluencia 90

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 130 | 23.8 % | 38 % | -92.47 $ | -103.22 $ | -0.794 $ | -2.8 |
| Copia top semanal · espejo | 128 | 21.9 % | 38 % | -101.03 $ | -111.31 $ | -0.870 $ | -3.0 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 6 | 16.7 % | 30 % | -2.26 $ | -2.84 $ | -0.473 $ | -0.6 |
| Copia resto del top · espejo | 122 | 22.1 % | 38 % | -98.77 $ | -108.47 $ | -0.889 $ | -2.9 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 114 | 22.8 % | 38 % | -89.37 $ | -98.25 $ | -0.862 $ | -3.3 |
| Copia anti-scam v2 · espejo | 111 | 20.7 % | 42 % | -102.91 $ | -111.37 $ | -1.003 $ | -3.9 |
| Confluencia anti-scam v2 · plan | 2114 | 15.6 % | 32 % | -2752.81 $ | -2914.83 $ | -1.379 $ | -14.9 |
| Confluencia (3+ top) · plan | 2495 | 15.2 % | 12 % | +2394.14 $ | +2131.14 $ | +0.854 $ | +0.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 11. Con backtest positivo (copia a 60 s, 7 días): Crypton_on_x (+7 %), StereoxxxX (+1 %)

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
| plan actual (−30 %, mitad a 2x) | -3.23 $ · 8 % (nec. 67 %) · t -43.7 · 1075 | -1.75 $ · 18 % (nec. 58 %) · t -12.8 · 324 | -2.60 $ · 9 % (nec. 57 %) · t -18.4 · 366 | -0.97 $ · 17 % (nec. 35 %) · t -12.9 · 1403 | -1.05 $ · 19 % (nec. 45 %) · t -5.6 · 100 | -2.93 $ · 12 % (nec. 70 %) · t -15.3 · 159 | -2.50 $ · 9 % (nec. 64 %) · t -24.5 · 604 | -0.44 $ · 8 % (nec. 36 %) · t -3.4 · 49 |
| todo a +20 %, stop −30 % | -1.21 $ · 60 % (nec. 86 %) · t -16.1 · 1075 | -0.84 $ · 55 % (nec. 82 %) · t -8.4 · 324 | -0.93 $ · 62 % (nec. 85 %) · t -8.0 · 366 | -0.78 $ · 46 % (nec. 77 %) · t -20.4 · 1403 | -0.80 $ · 44 % (nec. 77 %) · t -6.3 · 100 | -0.94 $ · 65 % (nec. 87 %) · t -5.2 · 159 | -1.57 $ · 44 % (nec. 85 %) · t -15.8 · 604 | -0.42 $ · 12 % (nec. 53 %) · t -3.7 · 49 |
| todo a +30 %, stop −20 % | -1.46 $ · 46 % (nec. 77 %) · t -17.6 · 1075 | -0.87 $ · 40 % (nec. 67 %) · t -8.2 · 324 | -0.98 $ · 50 % (nec. 74 %) · t -7.6 · 366 | -0.77 $ · 29 % (nec. 60 %) · t -21.0 · 1403 | -0.75 $ · 27 % (nec. 58 %) · t -6.5 · 100 | -1.03 $ · 53 % (nec. 77 %) · t -5.2 · 159 | -1.52 $ · 38 % (nec. 75 %) · t -14.5 · 604 | -0.43 $ · 10 % (nec. 46 %) · t -3.6 · 49 |
| todo a +50 %, stop −30 % | -1.94 $ · 35 % (nec. 67 %) · t -20.0 · 1075 | -0.93 $ · 36 % (nec. 57 %) · t -6.7 · 324 | -1.29 $ · 41 % (nec. 64 %) · t -8.0 · 366 | -0.86 $ · 27 % (nec. 50 %) · t -17.3 · 1403 | -0.81 $ · 29 % (nec. 52 %) · t -4.7 · 100 | -1.46 $ · 41 % (nec. 67 %) · t -6.1 · 159 | -1.66 $ · 33 % (nec. 65 %) · t -13.7 · 604 | -0.39 $ · 10 % (nec. 32 %) · t -2.8 · 49 |
| mitad a +30 %, resto a 2x o a 0 % | -1.99 $ · 30 % (nec. 69 %) · t -23.7 · 1075 | -1.05 $ · 42 % (nec. 71 %) · t -8.7 · 324 | -1.33 $ · 38 % (nec. 65 %) · t -9.2 · 366 | -0.83 $ · 37 % (nec. 66 %) · t -18.2 · 1403 | -0.84 $ · 37 % (nec. 68 %) · t -5.5 · 100 | -1.76 $ · 32 % (nec. 73 %) · t -9.0 · 159 | -1.58 $ · 31 % (nec. 62 %) · t -13.4 · 604 | -0.40 $ · 10 % (nec. 33 %) · t -2.8 · 49 |
| salir a los 30 min (stop −30 %) | -3.72 $ · 6 % (nec. 56 %) · t -46.9 · 1075 | -1.70 $ · 15 % (nec. 43 %) · t -9.4 · 324 | -3.29 $ · 7 % (nec. 50 %) · t -20.2 · 366 | -0.74 $ · 17 % (nec. 31 %) · t -7.8 · 1403 | -0.56 $ · 26 % (nec. 44 %) · t -3.0 · 100 | -3.20 $ · 9 % (nec. 82 %) · t -17.1 · 159 | -3.34 $ · 7 % (nec. 74 %) · t -35.4 · 604 | -0.46 $ · 0 % · t -4.5 · 49 |
| mitad a 2x, resto trailing 40 % | -2.98 $ · 10 % (nec. 50 %) · t -33.0 · 1075 | -1.35 $ · 19 % (nec. 41 %) · t -8.3 · 324 | -2.28 $ · 13 % (nec. 45 %) · t -13.9 · 366 | -0.89 $ · 17 % (nec. 33 %) · t -12.5 · 1403 | -0.94 $ · 20 % (nec. 41 %) · t -4.7 · 100 | -2.88 $ · 12 % (nec. 65 %) · t -14.4 · 159 | -2.35 $ · 11 % (nec. 52 %) · t -20.5 · 604 | -0.41 $ · 8 % (nec. 29 %) · t -2.9 · 49 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
