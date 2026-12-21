# Prueba en papel del radar

Actualizado: 2026-12-21 11:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **894** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 894 | 10.2 % | 71 % | 11.9 % | -3287.56 $ | -3313.51 $ | -3.706 $ | -44.8 |
| Alertas de explosión | 589 | 7.8 % | 76 % | 10.4 % | -2358.59 $ | -2372.58 $ | -4.028 $ | -46.8 |
| Momentum | 295 | 14.6 % | 65 % | 15.3 % | -916.62 $ | -928.38 $ | -3.147 $ | -18.0 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 51 | 13.7 % | 42 % | 15.7 % | -115.10 $ | -119.13 $ | -2.336 $ | -3.8 |
| Sin filtro ENTRAR YA | 843 | 10.0 % | 74 % | 11.6 % | -3172.45 $ | -3194.38 $ | -3.789 $ | -48.1 |
| Anti-scam (todas) | 345 | 13.6 % | 61 % | 13.0 % | -964.21 $ | -985.64 $ | -2.857 $ | -18.4 |
| **Anti-scam desde 17/12 17:00** | 326 | 12.9 % | 62 % | 12.9 % | -942.01 $ | -962.58 $ | -2.953 $ | -18.8 |
| Rechazadas por anti-scam | 549 | 8.0 % | 82 % | 11.1 % | -2323.35 $ | -2327.87 $ | -4.240 $ | -49.9 |
| **Anti-scam v2 desde 17/12 18:50** | 227 | 13.2 % | 61 % | 12.3 % | -647.73 $ | -662.50 $ | -2.918 $ | -14.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 607 | 8.7 % | 78 % | 12.0 % | -2476.15 $ | -2485.26 $ | -4.094 $ | -47.6 |

Cierres: liquidez desaparecida (rug): 622, stop -30 %: 210, cierre a las 24h: 33, TP hecho; resto al stop: 29

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 91 | 17.6 % | 71 % | -265.92 $ | -272.83 $ | -2.998 $ | -10.6 |
| Azar + anti-scam v1 · plan | 78 | 20.5 % | 70 % | -204.66 $ | -211.06 $ | -2.706 $ | -8.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 341 | 18.5 % | 66 % | -1026.70 $ | -1036.01 $ | -3.038 $ | -16.4 |
| 20 holders + anti-scam v2 · plan | 128 | 18.8 % | 56 % | -316.98 $ | -324.22 $ | -2.533 $ | -8.2 |
| Control sin filtro · plan | 158 | 0.0 % | – | -646.90 $ | -655.60 $ | -4.149 $ | -27.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 5 · confluencia 90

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
| Confluencia anti-scam v2 · plan | 964 | 15.0 % | 30 % | -1237.46 $ | -1314.35 $ | -1.363 $ | -9.1 |
| Confluencia (3+ top) · plan | 1115 | 14.3 % | 31 % | -1545.63 $ | -1633.87 $ | -1.465 $ | -10.5 |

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
| plan actual (−30 %, mitad a 2x) | -3.57 $ · 5 % (nec. 63 %) · t -29.9 · 439 | -1.80 $ · 20 % (nec. 55 %) · t -5.2 · 94 | -2.75 $ · 9 % (nec. 52 %) · t -10.8 · 153 | -0.90 $ · 17 % (nec. 31 %) · t -5.0 · 367 | -0.72 $ · 26 % (nec. 44 %) · t -1.5 · 23 | -3.11 $ · 10 % (nec. 79 %) · t -10.6 · 59 | -3.04 $ · 6 % (nec. 67 %) · t -19.2 · 240 | -0.74 $ · 7 % (nec. 96 %) · t -2.3 · 15 |
| todo a +20 %, stop −30 % | -1.33 $ · 61 % (nec. 87 %) · t -10.8 · 439 | -1.08 $ · 54 % (nec. 85 %) · t -5.0 · 94 | -0.77 $ · 69 % (nec. 86 %) · t -4.2 · 153 | -0.86 $ · 46 % (nec. 78 %) · t -10.9 · 367 | -0.42 $ · 57 % (nec. 75 %) · t -1.7 · 23 | -0.72 $ · 71 % (nec. 88 %) · t -2.5 · 59 | -1.79 $ · 47 % (nec. 86 %) · t -10.5 · 240 | -0.74 $ · 7 % (nec. 96 %) · t -2.3 · 15 |
| todo a +30 %, stop −20 % | -1.67 $ · 46 % (nec. 79 %) · t -12.2 · 439 | -1.27 $ · 35 % (nec. 71 %) · t -5.6 · 94 | -0.86 $ · 56 % (nec. 76 %) · t -4.2 · 153 | -0.85 $ · 29 % (nec. 61 %) · t -11.2 · 367 | -0.28 $ · 43 % (nec. 55 %) · t -1.1 · 23 | -0.96 $ · 56 % (nec. 78 %) · t -2.9 · 59 | -1.75 $ · 40 % (nec. 77 %) · t -9.8 · 240 | -0.74 $ · 7 % (nec. 96 %) · t -2.3 · 15 |
| todo a +50 %, stop −30 % | -2.20 $ · 34 % (nec. 68 %) · t -14.1 · 439 | -1.32 $ · 34 % (nec. 60 %) · t -4.7 · 94 | -1.21 $ · 46 % (nec. 66 %) · t -4.6 · 153 | -0.95 $ · 26 % (nec. 51 %) · t -9.5 · 367 | -0.34 $ · 43 % (nec. 54 %) · t -0.9 · 23 | -1.77 $ · 37 % (nec. 69 %) · t -4.5 · 59 | -1.95 $ · 35 % (nec. 67 %) · t -9.4 · 240 | -0.74 $ · 7 % (nec. 96 %) · t -2.3 · 15 |
| mitad a +30 %, resto a 2x o a 0 % | -2.25 $ · 26 % (nec. 68 %) · t -16.8 · 439 | -1.32 $ · 37 % (nec. 69 %) · t -5.1 · 94 | -1.27 $ · 39 % (nec. 65 %) · t -5.5 · 153 | -0.95 $ · 35 % (nec. 67 %) · t -10.4 · 367 | -0.49 $ · 57 % (nec. 79 %) · t -1.9 · 23 | -1.78 $ · 32 % (nec. 73 %) · t -5.5 · 59 | -1.87 $ · 32 % (nec. 65 %) · t -9.5 · 240 | -0.74 $ · 7 % (nec. 96 %) · t -2.3 · 15 |
| salir a los 30 min (stop −30 %) | -4.10 $ · 4 % (nec. 46 %) · t -31.1 · 439 | -1.81 $ · 13 % (nec. 33 %) · t -3.8 · 94 | -3.44 $ · 8 % (nec. 41 %) · t -10.8 · 153 | -0.73 $ · 16 % (nec. 27 %) · t -2.9 · 367 | -0.43 $ · 30 % (nec. 58 %) · t -2.1 · 23 | -3.51 $ · 5 % (nec. 86 %) · t -12.2 · 59 | -4.02 $ · 4 % (nec. 79 %) · t -31.8 · 240 | -0.70 $ · 0 % · t -2.2 · 15 |
| mitad a 2x, resto trailing 40 % | -3.31 $ · 8 % (nec. 45 %) · t -22.2 · 439 | -1.34 $ · 21 % (nec. 40 %) · t -3.6 · 94 | -2.44 $ · 12 % (nec. 42 %) · t -8.8 · 153 | -0.91 $ · 17 % (nec. 31 %) · t -5.5 · 367 | -0.87 $ · 26 % (nec. 51 %) · t -2.4 · 23 | -3.11 $ · 10 % (nec. 79 %) · t -10.6 · 59 | -2.86 $ · 8 % (nec. 50 %) · t -15.4 · 240 | -0.74 $ · 7 % (nec. 96 %) · t -2.3 · 15 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
