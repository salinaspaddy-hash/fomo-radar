# Prueba en papel del radar

Actualizado: 2026-12-22 19:49 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1165** · abiertas: **23**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1165 | 10.8 % | 70 % | 12.7 % | -4225.13 $ | -4258.81 $ | -3.656 $ | -49.7 |
| Alertas de explosión | 769 | 8.5 % | 73 % | 11.3 % | -3022.67 $ | -3042.19 $ | -3.956 $ | -49.4 |
| Momentum | 384 | 15.1 % | 66 % | 15.9 % | -1186.22 $ | -1200.17 $ | -3.125 $ | -21.0 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 70 | 18.6 % | 49 % | 20.0 % | -148.53 $ | -154.57 $ | -2.208 $ | -4.5 |
| Sin filtro ENTRAR YA | 1095 | 10.3 % | 73 % | 12.2 % | -4076.60 $ | -4104.24 $ | -3.748 $ | -52.9 |
| Anti-scam (todas) | 433 | 14.5 % | 61 % | 13.9 % | -1167.64 $ | -1195.13 $ | -2.760 $ | -20.1 |
| **Anti-scam desde 17/12 17:00** | 414 | 14.0 % | 61 % | 13.8 % | -1145.44 $ | -1172.06 $ | -2.831 $ | -20.4 |
| Rechazadas por anti-scam | 732 | 8.6 % | 78 % | 12.0 % | -3057.49 $ | -3063.68 $ | -4.185 $ | -53.8 |
| **Anti-scam v2 desde 17/12 18:50** | 290 | 14.1 % | 61 % | 13.1 % | -783.58 $ | -802.49 $ | -2.767 $ | -16.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 815 | 9.4 % | 75 % | 12.9 % | -3277.87 $ | -3290.57 $ | -4.038 $ | -51.7 |

Cierres: liquidez desaparecida (rug): 821, stop -30 %: 257, cierre a las 24h: 45, TP hecho; resto al stop: 42

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 130 | 16.2 % | 70 % | -394.59 $ | -404.22 $ | -3.109 $ | -13.1 |
| Azar + anti-scam v1 · plan | 114 | 18.4 % | 69 % | -318.02 $ | -327.15 $ | -2.870 $ | -11.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 519 | 18.7 % | 67 % | -1492.48 $ | -1507.75 $ | -2.905 $ | -20.2 |
| 20 holders + anti-scam v2 · plan | 205 | 17.1 % | 54 % | -464.83 $ | -476.69 $ | -2.325 $ | -10.1 |
| Control sin filtro · plan | 279 | 0.0 % | – | -1130.93 $ | -1146.72 $ | -4.110 $ | -35.4 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 25 · confluencia 114

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 83 | 14.5 % | 50 % | -122.77 $ | -128.87 $ | -1.553 $ | -6.5 |
| Copia top semanal · espejo | 93 | 23.7 % | 37 % | -59.54 $ | -67.09 $ | -0.721 $ | -2.0 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 91 | 24.2 % | 38 % | -58.50 $ | -65.81 $ | -0.723 $ | -1.9 |
| Copia con 2+ traders vigilados · plan | 1 | 100.0 % | – | +1.56 $ | +1.41 $ | +1.410 $ | – |
| Copia anti-scam v2 · plan | 73 | 12.3 % | 43 % | -109.38 $ | -114.50 $ | -1.568 $ | -5.9 |
| Copia anti-scam v2 · espejo | 82 | 22.0 % | 39 % | -64.00 $ | -70.21 $ | -0.856 $ | -2.6 |
| Confluencia anti-scam v2 · plan | 1327 | 14.8 % | 32 % | -1846.14 $ | -1949.69 $ | -1.469 $ | -12.3 |
| Confluencia (3+ top) · plan | 1544 | 14.1 % | 32 % | -2268.40 $ | -2388.28 $ | -1.547 $ | -14.1 |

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
| plan actual (−30 %, mitad a 2x) | -3.44 $ · 6 % (nec. 66 %) · t -36.1 · 659 | -1.72 $ · 20 % (nec. 56 %) · t -7.8 · 167 | -2.74 $ · 8 % (nec. 54 %) · t -14.1 · 217 | -1.02 $ · 17 % (nec. 35 %) · t -8.8 · 658 | -1.22 $ · 17 % (nec. 47 %) · t -4.2 · 42 | -3.16 $ · 10 % (nec. 69 %) · t -12.7 · 94 | -2.81 $ · 7 % (nec. 71 %) · t -22.8 · 376 | -0.57 $ · 7 % (nec. 40 %) · t -2.9 · 30 |
| todo a +20 %, stop −30 % | -1.38 $ · 59 % (nec. 87 %) · t -13.7 · 659 | -0.80 $ · 57 % (nec. 83 %) · t -5.6 · 167 | -0.90 $ · 64 % (nec. 85 %) · t -5.9 · 217 | -0.82 $ · 47 % (nec. 78 %) · t -13.9 · 658 | -0.86 $ · 43 % (nec. 77 %) · t -4.1 · 42 | -1.01 $ · 65 % (nec. 88 %) · t -4.2 · 94 | -1.64 $ · 46 % (nec. 85 %) · t -12.6 · 376 | -0.54 $ · 10 % (nec. 61 %) · t -3.1 · 30 |
| todo a +30 %, stop −20 % | -1.66 $ · 45 % (nec. 78 %) · t -15.1 · 659 | -0.89 $ · 41 % (nec. 68 %) · t -5.7 · 167 | -0.98 $ · 51 % (nec. 74 %) · t -5.8 · 217 | -0.84 $ · 29 % (nec. 61 %) · t -14.7 · 658 | -0.75 $ · 29 % (nec. 59 %) · t -3.8 · 42 | -1.13 $ · 53 % (nec. 78 %) · t -4.2 · 94 | -1.63 $ · 39 % (nec. 76 %) · t -11.9 · 376 | -0.57 $ · 7 % (nec. 53 %) · t -3.2 · 30 |
| todo a +50 %, stop −30 % | -2.09 $ · 35 % (nec. 68 %) · t -16.5 · 659 | -0.96 $ · 37 % (nec. 58 %) · t -4.8 · 167 | -1.22 $ · 44 % (nec. 65 %) · t -5.7 · 217 | -0.95 $ · 27 % (nec. 51 %) · t -12.6 · 658 | -0.81 $ · 31 % (nec. 54 %) · t -2.9 · 42 | -1.67 $ · 39 % (nec. 69 %) · t -5.3 · 94 | -1.86 $ · 33 % (nec. 66 %) · t -11.9 · 376 | -0.56 $ · 7 % (nec. 39 %) · t -2.9 · 30 |
| mitad a +30 %, resto a 2x o a 0 % | -2.21 $ · 28 % (nec. 71 %) · t -20.5 · 659 | -1.11 $ · 42 % (nec. 73 %) · t -6.5 · 167 | -1.39 $ · 37 % (nec. 66 %) · t -7.4 · 217 | -0.91 $ · 37 % (nec. 67 %) · t -13.1 · 658 | -0.93 $ · 40 % (nec. 79 %) · t -4.2 · 42 | -1.98 $ · 29 % (nec. 74 %) · t -7.9 · 94 | -1.75 $ · 31 % (nec. 64 %) · t -11.6 · 376 | -0.54 $ · 7 % (nec. 33 %) · t -2.6 · 30 |
| salir a los 30 min (stop −30 %) | -3.91 $ · 5 % (nec. 53 %) · t -37.4 · 659 | -1.49 $ · 17 % (nec. 39 %) · t -5.0 · 167 | -3.41 $ · 6 % (nec. 43 %) · t -14.4 · 217 | -0.74 $ · 18 % (nec. 31 %) · t -4.6 · 658 | -0.56 $ · 29 % (nec. 59 %) · t -2.7 · 42 | -3.48 $ · 6 % (nec. 82 %) · t -14.8 · 94 | -3.67 $ · 5 % (nec. 80 %) · t -33.7 · 376 | -0.53 $ · 0 % · t -3.2 · 30 |
| mitad a 2x, resto trailing 40 % | -3.18 $ · 9 % (nec. 48 %) · t -26.9 · 659 | -1.30 $ · 20 % (nec. 40 %) · t -5.2 · 167 | -2.45 $ · 11 % (nec. 43 %) · t -11.3 · 217 | -0.92 $ · 17 % (nec. 32 %) · t -7.9 · 658 | -1.22 $ · 17 % (nec. 47 %) · t -4.5 · 42 | -3.20 $ · 10 % (nec. 75 %) · t -13.6 · 94 | -2.66 $ · 9 % (nec. 54 %) · t -18.6 · 376 | -0.55 $ · 7 % (nec. 34 %) · t -2.7 · 30 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
