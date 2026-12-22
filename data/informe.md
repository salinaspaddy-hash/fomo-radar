# Prueba en papel del radar

Actualizado: 2026-12-22 23:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1193** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1193 | 11.1 % | 70 % | 12.9 % | -4304.00 $ | -4339.35 $ | -3.637 $ | -50.0 |
| Alertas de explosión | 786 | 8.9 % | 73 % | 11.7 % | -3063.33 $ | -3084.19 $ | -3.924 $ | -49.0 |
| Momentum | 395 | 14.9 % | 66 % | 15.7 % | -1224.43 $ | -1238.72 $ | -3.136 $ | -21.4 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 73 | 19.2 % | 50 % | 20.5 % | -153.92 $ | -160.27 $ | -2.196 $ | -4.6 |
| Sin filtro ENTRAR YA | 1120 | 10.5 % | 73 % | 12.4 % | -4150.08 $ | -4179.08 $ | -3.731 $ | -53.0 |
| Anti-scam (todas) | 449 | 14.7 % | 61 % | 14.0 % | -1203.46 $ | -1232.21 $ | -2.744 $ | -20.4 |
| **Anti-scam desde 17/12 17:00** | 430 | 14.2 % | 62 % | 14.0 % | -1181.26 $ | -1209.15 $ | -2.812 $ | -20.8 |
| Rechazadas por anti-scam | 744 | 8.9 % | 78 % | 12.2 % | -3100.54 $ | -3107.14 $ | -4.176 $ | -53.9 |
| **Anti-scam v2 desde 17/12 18:50** | 300 | 14.3 % | 60 % | 13.3 % | -802.69 $ | -822.40 $ | -2.741 $ | -16.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 833 | 9.7 % | 76 % | 13.1 % | -3337.64 $ | -3351.20 $ | -4.023 $ | -51.9 |

Cierres: liquidez desaparecida (rug): 831, stop -30 %: 267, TP hecho; resto al stop: 48, cierre a las 24h: 47

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 138 | 15.9 % | 69 % | -411.01 $ | -421.35 $ | -3.053 $ | -13.3 |
| Azar + anti-scam v1 · plan | 122 | 18.0 % | 68 % | -334.44 $ | -344.28 $ | -2.822 $ | -11.3 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 532 | 18.4 % | 67 % | -1532.28 $ | -1548.32 $ | -2.910 $ | -20.6 |
| 20 holders + anti-scam v2 · plan | 212 | 16.5 % | 54 % | -479.28 $ | -491.66 $ | -2.319 $ | -10.3 |
| Control sin filtro · plan | 291 | 0.3 % | 97 % | -1177.11 $ | -1193.59 $ | -4.102 $ | -35.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 23 · confluencia 131

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 87 | 17.2 % | 38 % | -98.30 $ | -105.01 $ | -1.207 $ | -3.5 |
| Copia top semanal · espejo | 94 | 23.4 % | 37 % | -62.66 $ | -70.30 $ | -0.748 $ | -2.1 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 92 | 23.9 % | 38 % | -61.61 $ | -69.01 $ | -0.750 $ | -2.0 |
| Copia con 2+ traders vigilados · plan | 1 | 100.0 % | – | +1.56 $ | +1.41 $ | +1.410 $ | – |
| Copia anti-scam v2 · plan | 75 | 14.7 % | 42 % | -101.75 $ | -107.02 $ | -1.427 $ | -5.1 |
| Copia anti-scam v2 · espejo | 83 | 21.7 % | 39 % | -67.11 $ | -73.41 $ | -0.885 $ | -2.7 |
| Confluencia anti-scam v2 · plan | 1376 | 14.9 % | 33 % | -1929.64 $ | -2036.62 $ | -1.480 $ | -12.8 |
| Confluencia (3+ top) · plan | 1609 | 14.2 % | 33 % | -2393.50 $ | -2517.68 $ | -1.565 $ | -14.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): TermiApes (+27 %)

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
| plan actual (−30 %, mitad a 2x) | -3.42 $ · 6 % (nec. 66 %) · t -36.6 · 678 | -1.74 $ · 18 % (nec. 56 %) · t -8.4 · 179 | -2.71 $ · 8 % (nec. 54 %) · t -14.4 · 227 | -1.03 $ · 17 % (nec. 36 %) · t -9.1 · 684 | -1.15 $ · 20 % (nec. 50 %) · t -4.2 · 46 | -3.08 $ · 10 % (nec. 70 %) · t -12.6 · 99 | -2.81 $ · 7 % (nec. 72 %) · t -23.3 · 391 | -0.55 $ · 6 % (nec. 39 %) · t -3.0 · 32 |
| todo a +20 %, stop −30 % | -1.36 $ · 58 % (nec. 87 %) · t -13.9 · 678 | -0.85 $ · 54 % (nec. 82 %) · t -6.3 · 179 | -0.91 $ · 63 % (nec. 85 %) · t -6.1 · 227 | -0.81 $ · 47 % (nec. 78 %) · t -14.0 · 684 | -0.79 $ · 46 % (nec. 77 %) · t -3.9 · 46 | -0.96 $ · 66 % (nec. 88 %) · t -4.2 · 99 | -1.64 $ · 46 % (nec. 85 %) · t -12.9 · 391 | -0.52 $ · 9 % (nec. 60 %) · t -3.1 · 32 |
| todo a +30 %, stop −20 % | -1.64 $ · 45 % (nec. 78 %) · t -15.3 · 678 | -0.94 $ · 39 % (nec. 68 %) · t -6.3 · 179 | -0.99 $ · 50 % (nec. 74 %) · t -6.0 · 227 | -0.84 $ · 29 % (nec. 61 %) · t -14.9 · 684 | -0.76 $ · 28 % (nec. 59 %) · t -4.0 · 46 | -1.05 $ · 55 % (nec. 78 %) · t -4.1 · 99 | -1.63 $ · 39 % (nec. 76 %) · t -12.1 · 391 | -0.55 $ · 6 % (nec. 52 %) · t -3.3 · 32 |
| todo a +50 %, stop −30 % | -2.09 $ · 34 % (nec. 67 %) · t -16.9 · 678 | -1.03 $ · 35 % (nec. 57 %) · t -5.5 · 179 | -1.25 $ · 42 % (nec. 64 %) · t -6.0 · 227 | -0.93 $ · 27 % (nec. 51 %) · t -12.6 · 684 | -0.76 $ · 33 % (nec. 55 %) · t -2.9 · 46 | -1.54 $ · 41 % (nec. 69 %) · t -5.0 · 99 | -1.85 $ · 33 % (nec. 66 %) · t -12.0 · 391 | -0.54 $ · 6 % (nec. 38 %) · t -3.0 · 32 |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 27 % (nec. 70 %) · t -20.8 · 678 | -1.18 $ · 39 % (nec. 73 %) · t -7.3 · 179 | -1.39 $ · 36 % (nec. 65 %) · t -7.7 · 227 | -0.90 $ · 37 % (nec. 67 %) · t -13.2 · 684 | -0.86 $ · 41 % (nec. 75 %) · t -3.9 · 46 | -1.86 $ · 30 % (nec. 72 %) · t -7.5 · 99 | -1.76 $ · 30 % (nec. 64 %) · t -12.0 · 391 | -0.52 $ · 6 % (nec. 32 %) · t -2.7 · 32 |
| salir a los 30 min (stop −30 %) | -3.86 $ · 5 % (nec. 53 %) · t -37.3 · 678 | -1.49 $ · 16 % (nec. 39 %) · t -5.3 · 179 | -3.31 $ · 7 % (nec. 43 %) · t -14.3 · 227 | -0.76 $ · 18 % (nec. 31 %) · t -4.9 · 684 | -0.58 $ · 30 % (nec. 62 %) · t -3.0 · 46 | -3.48 $ · 6 % (nec. 82 %) · t -15.3 · 99 | -3.65 $ · 5 % (nec. 80 %) · t -34.1 · 391 | -0.52 $ · 0 % · t -3.3 · 32 |
| mitad a 2x, resto trailing 40 % | -3.17 $ · 9 % (nec. 48 %) · t -27.4 · 678 | -1.35 $ · 19 % (nec. 39 %) · t -5.7 · 179 | -2.43 $ · 11 % (nec. 43 %) · t -11.6 · 227 | -0.91 $ · 17 % (nec. 32 %) · t -8.1 · 684 | -1.11 $ · 20 % (nec. 47 %) · t -4.1 · 46 | -3.11 $ · 10 % (nec. 75 %) · t -13.5 · 99 | -2.66 $ · 9 % (nec. 54 %) · t -19.2 · 391 | -0.53 $ · 6 % (nec. 33 %) · t -2.8 · 32 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
