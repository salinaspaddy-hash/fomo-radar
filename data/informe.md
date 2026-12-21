# Prueba en papel del radar

Actualizado: 2026-12-21 09:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **880** · abiertas: **23**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 880 | 9.9 % | 71 % | 11.5 % | -3252.14 $ | -3277.61 $ | -3.725 $ | -44.9 |
| Alertas de explosión | 581 | 7.7 % | 76 % | 10.2 % | -2334.02 $ | -2347.81 $ | -4.041 $ | -46.7 |
| Momentum | 289 | 13.8 % | 64 % | 14.5 % | -905.77 $ | -917.24 $ | -3.174 $ | -18.0 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 50 | 12.0 % | 39 % | 14.0 % | -116.69 $ | -120.57 $ | -2.411 $ | -3.9 |
| Sin filtro ENTRAR YA | 830 | 9.8 % | 74 % | 11.3 % | -3135.45 $ | -3157.03 $ | -3.804 $ | -48.1 |
| Anti-scam (todas) | 342 | 13.2 % | 60 % | 12.6 % | -964.81 $ | -985.85 $ | -2.883 $ | -18.5 |
| **Anti-scam desde 17/12 17:00** | 323 | 12.4 % | 61 % | 12.4 % | -942.61 $ | -962.79 $ | -2.981 $ | -19.0 |
| Rechazadas por anti-scam | 538 | 7.8 % | 81 % | 10.8 % | -2287.34 $ | -2291.75 $ | -4.260 $ | -50.0 |
| **Anti-scam v2 desde 17/12 18:50** | 225 | 12.9 % | 61 % | 12.0 % | -647.07 $ | -661.59 $ | -2.940 $ | -14.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 595 | 8.4 % | 78 % | 11.6 % | -2441.40 $ | -2450.26 $ | -4.118 $ | -47.9 |

Cierres: liquidez desaparecida (rug): 611, stop -30 %: 208, cierre a las 24h: 33, TP hecho; resto al stop: 28

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 87 | 18.4 % | 71 % | -248.43 $ | -255.11 $ | -2.932 $ | -10.0 |
| Azar + anti-scam v1 · plan | 75 | 21.3 % | 70 % | -192.26 $ | -198.44 $ | -2.646 $ | -8.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 330 | 18.2 % | 66 % | -992.19 $ | -1001.33 $ | -3.034 $ | -16.0 |
| 20 holders + anti-scam v2 · plan | 126 | 18.3 % | 55 % | -311.90 $ | -319.15 $ | -2.533 $ | -8.1 |
| Control sin filtro · plan | 150 | 0.0 % | – | -615.81 $ | -624.02 $ | -4.160 $ | -26.6 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 2 · confluencia 89

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 34 | 23.5 % | 47 % | -30.37 $ | -32.39 $ | -0.953 $ | -2.0 |
| Copia top semanal · espejo | 35 | 28.6 % | 58 % | -36.76 $ | -38.74 $ | -1.107 $ | -2.4 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 33 | 30.3 % | 60 % | -35.71 $ | -37.45 $ | -1.135 $ | -2.4 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 29 | 17.2 % | 38 % | -30.40 $ | -31.91 $ | -1.101 $ | -2.0 |
| Copia anti-scam v2 · espejo | 30 | 23.3 % | 52 % | -36.79 $ | -38.26 $ | -1.275 $ | -2.4 |
| Confluencia anti-scam v2 · plan | 946 | 14.9 % | 30 % | -1227.88 $ | -1302.81 $ | -1.377 $ | -9.0 |
| Confluencia (3+ top) · plan | 1094 | 14.3 % | 31 % | -1527.94 $ | -1613.92 $ | -1.475 $ | -10.4 |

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
| plan actual (−30 %, mitad a 2x) | -3.60 $ · 5 % (nec. 63 %) · t -29.7 · 426 | -1.83 $ · 20 % (nec. 54 %) · t -5.1 · 91 | -2.77 $ · 9 % (nec. 51 %) · t -10.7 · 148 | -0.91 $ · 16 % (nec. 31 %) · t -4.8 · 347 | -0.72 $ · 26 % (nec. 44 %) · t -1.5 · 23 | -3.05 $ · 11 % (nec. 78 %) · t -10.1 · 56 | -3.08 $ · 6 % (nec. 65 %) · t -19.2 · 233 | -0.84 $ · 8 % (nec. 96 %) · t -2.1 · 12 |
| todo a +20 %, stop −30 % | -1.34 $ · 61 % (nec. 87 %) · t -10.7 · 426 | -1.08 $ · 55 % (nec. 85 %) · t -4.9 · 91 | -0.76 $ · 69 % (nec. 86 %) · t -4.1 · 148 | -0.88 $ · 45 % (nec. 78 %) · t -10.7 · 347 | -0.42 $ · 57 % (nec. 75 %) · t -1.7 · 23 | -0.68 $ · 71 % (nec. 87 %) · t -2.4 · 56 | -1.82 $ · 46 % (nec. 86 %) · t -10.5 · 233 | -0.84 $ · 8 % (nec. 96 %) · t -2.1 · 12 |
| todo a +30 %, stop −20 % | -1.70 $ · 46 % (nec. 79 %) · t -12.2 · 426 | -1.29 $ · 35 % (nec. 71 %) · t -5.6 · 91 | -0.87 $ · 56 % (nec. 76 %) · t -4.1 · 148 | -0.89 $ · 27 % (nec. 61 %) · t -11.4 · 347 | -0.28 $ · 43 % (nec. 55 %) · t -1.1 · 23 | -0.91 $ · 57 % (nec. 78 %) · t -2.7 · 56 | -1.79 $ · 39 % (nec. 77 %) · t -9.8 · 233 | -0.84 $ · 8 % (nec. 96 %) · t -2.1 · 12 |
| todo a +50 %, stop −30 % | -2.26 $ · 34 % (nec. 68 %) · t -14.3 · 426 | -1.34 $ · 34 % (nec. 61 %) · t -4.7 · 91 | -1.24 $ · 45 % (nec. 66 %) · t -4.7 · 148 | -0.96 $ · 26 % (nec. 51 %) · t -9.4 · 347 | -0.34 $ · 43 % (nec. 54 %) · t -0.9 · 23 | -1.65 $ · 39 % (nec. 69 %) · t -4.1 · 56 | -2.01 $ · 34 % (nec. 67 %) · t -9.6 · 233 | -0.84 $ · 8 % (nec. 96 %) · t -2.1 · 12 |
| mitad a +30 %, resto a 2x o a 0 % | -2.30 $ · 26 % (nec. 68 %) · t -17.0 · 426 | -1.35 $ · 37 % (nec. 70 %) · t -5.1 · 91 | -1.29 $ · 39 % (nec. 65 %) · t -5.5 · 148 | -0.99 $ · 34 % (nec. 67 %) · t -10.6 · 347 | -0.49 $ · 57 % (nec. 79 %) · t -1.9 · 23 | -1.71 $ · 34 % (nec. 73 %) · t -5.1 · 56 | -1.91 $ · 31 % (nec. 65 %) · t -9.5 · 233 | -0.84 $ · 8 % (nec. 96 %) · t -2.1 · 12 |
| salir a los 30 min (stop −30 %) | -4.11 $ · 4 % (nec. 46 %) · t -30.4 · 426 | -1.78 $ · 13 % (nec. 33 %) · t -3.6 · 91 | -3.41 $ · 8 % (nec. 41 %) · t -10.4 · 148 | -0.74 $ · 16 % (nec. 27 %) · t -2.8 · 347 | -0.43 $ · 30 % (nec. 58 %) · t -2.1 · 23 | -3.48 $ · 5 % (nec. 86 %) · t -11.6 · 56 | -4.04 $ · 3 % (nec. 78 %) · t -31.7 · 233 | -0.79 $ · 0 % · t -2.0 · 12 |
| mitad a 2x, resto trailing 40 % | -3.35 $ · 8 % (nec. 46 %) · t -22.2 · 426 | -1.41 $ · 21 % (nec. 40 %) · t -3.8 · 91 | -2.48 $ · 12 % (nec. 43 %) · t -8.9 · 148 | -0.93 $ · 16 % (nec. 31 %) · t -5.4 · 347 | -0.87 $ · 26 % (nec. 51 %) · t -2.4 · 23 | -3.05 $ · 11 % (nec. 78 %) · t -10.1 · 56 | -2.91 $ · 7 % (nec. 49 %) · t -15.5 · 233 | -0.84 $ · 8 % (nec. 96 %) · t -2.1 · 12 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
