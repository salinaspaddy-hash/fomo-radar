# Prueba en papel del radar

Actualizado: 2026-12-25 15:49 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1752** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1752 | 12.3 % | 70 % | 14.1 % | -6181.20 $ | -6234.11 $ | -3.558 $ | -57.8 |
| Alertas de explosión | 1141 | 9.8 % | 72 % | 12.8 % | -4338.57 $ | -4371.64 $ | -3.831 $ | -55.0 |
| Momentum | 588 | 16.0 % | 68 % | 16.8 % | -1827.78 $ | -1847.27 $ | -3.142 $ | -26.5 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 119 | 18.5 % | 52 % | 21.8 % | -243.83 $ | -254.31 $ | -2.137 $ | -6.6 |
| Sin filtro ENTRAR YA | 1633 | 11.9 % | 72 % | 13.5 % | -5937.37 $ | -5979.80 $ | -3.662 $ | -60.1 |
| Anti-scam (todas) | 642 | 15.6 % | 60 % | 15.4 % | -1644.49 $ | -1687.23 $ | -2.628 $ | -23.3 |
| **Anti-scam desde 17/12 17:00** | 623 | 15.2 % | 60 % | 15.4 % | -1622.30 $ | -1664.16 $ | -2.671 $ | -23.6 |
| Rechazadas por anti-scam | 1110 | 10.5 % | 78 % | 13.3 % | -4536.70 $ | -4546.88 $ | -4.096 $ | -61.2 |
| **Anti-scam v2 desde 17/12 18:50** | 440 | 15.0 % | 60 % | 14.5 % | -1117.30 $ | -1146.29 $ | -2.605 $ | -19.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 1252 | 11.3 % | 75 % | 14.2 % | -4900.23 $ | -4922.06 $ | -3.931 $ | -58.6 |

Cierres: liquidez desaparecida (rug): 1214, stop -30 %: 397, TP hecho; resto al stop: 75, cierre a las 24h: 66

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 217 | 12.9 % | 70 % | -691.57 $ | -707.46 $ | -3.260 $ | -19.1 |
| Azar + anti-scam v1 · plan | 196 | 14.3 % | 70 % | -594.46 $ | -609.60 $ | -3.110 $ | -17.1 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 812 | 18.7 % | 65 % | -2208.18 $ | -2234.25 $ | -2.752 $ | -24.2 |
| 20 holders + anti-scam v2 · plan | 338 | 16.3 % | 51 % | -710.56 $ | -730.62 $ | -2.162 $ | -12.1 |
| Control sin filtro · plan | 538 | 0.6 % | 31 % | -2177.77 $ | -2206.92 $ | -4.102 $ | -41.2 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 21 · confluencia 87

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 131 | 23.7 % | 38 % | -94.17 $ | -105.04 $ | -0.802 $ | -2.9 |
| Copia top semanal · espejo | 134 | 20.9 % | 38 % | -112.28 $ | -122.75 $ | -0.916 $ | -3.2 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 8 | 12.5 % | 38 % | -7.03 $ | -7.69 $ | -0.961 $ | -1.4 |
| Copia resto del top · espejo | 126 | 21.4 % | 38 % | -105.26 $ | -115.07 $ | -0.913 $ | -3.0 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 115 | 22.6 % | 38 % | -91.08 $ | -100.06 $ | -0.870 $ | -3.3 |
| Copia anti-scam v2 · espejo | 117 | 19.7 % | 42 % | -114.16 $ | -122.82 $ | -1.050 $ | -4.2 |
| Confluencia anti-scam v2 · plan | 2201 | 15.6 % | 32 % | -2836.57 $ | -3005.55 $ | -1.366 $ | -15.1 |
| Confluencia (3+ top) · plan | 2609 | 15.3 % | 12 % | +2286.14 $ | +2014.13 $ | +0.772 $ | +0.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 15. Con backtest positivo (copia a 60 s, 7 días): Manmemes (+14 %), TermiApes (+14 %), MINHxDYNASTY (+6 %)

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
| plan actual (−30 %, mitad a 2x) | -3.25 $ · 7 % (nec. 67 %) · t -45.4 · 1143 | -1.74 $ · 18 % (nec. 58 %) · t -13.0 · 337 | -2.61 $ · 9 % (nec. 57 %) · t -19.1 · 385 | -0.97 $ · 17 % (nec. 36 %) · t -13.8 · 1516 | -1.08 $ · 19 % (nec. 46 %) · t -6.0 · 107 | -3.00 $ · 11 % (nec. 71 %) · t -16.4 · 170 | -2.53 $ · 9 % (nec. 64 %) · t -25.5 · 637 | -0.43 $ · 8 % (nec. 35 %) · t -3.6 · 53 |
| todo a +20 %, stop −30 % | -1.22 $ · 60 % (nec. 87 %) · t -16.6 · 1143 | -0.82 $ · 56 % (nec. 82 %) · t -8.4 · 337 | -0.97 $ · 62 % (nec. 85 %) · t -8.4 · 385 | -0.78 $ · 46 % (nec. 77 %) · t -21.3 · 1516 | -0.85 $ · 42 % (nec. 77 %) · t -6.9 · 107 | -0.98 $ · 65 % (nec. 87 %) · t -5.6 · 170 | -1.57 $ · 44 % (nec. 84 %) · t -16.2 · 637 | -0.41 $ · 11 % (nec. 52 %) · t -3.9 · 53 |
| todo a +30 %, stop −20 % | -1.45 $ · 47 % (nec. 77 %) · t -18.0 · 1143 | -0.88 $ · 39 % (nec. 67 %) · t -8.4 · 337 | -1.00 $ · 50 % (nec. 74 %) · t -7.9 · 385 | -0.77 $ · 29 % (nec. 59 %) · t -21.9 · 1516 | -0.77 $ · 26 % (nec. 58 %) · t -7.0 · 107 | -1.08 $ · 52 % (nec. 77 %) · t -5.6 · 170 | -1.52 $ · 38 % (nec. 75 %) · t -14.9 · 637 | -0.43 $ · 9 % (nec. 45 %) · t -3.9 · 53 |
| todo a +50 %, stop −30 % | -1.94 $ · 35 % (nec. 67 %) · t -20.6 · 1143 | -0.92 $ · 36 % (nec. 57 %) · t -6.9 · 337 | -1.29 $ · 42 % (nec. 64 %) · t -8.2 · 385 | -0.85 $ · 27 % (nec. 49 %) · t -18.0 · 1516 | -0.84 $ · 28 % (nec. 52 %) · t -5.1 · 107 | -1.48 $ · 41 % (nec. 67 %) · t -6.4 · 170 | -1.69 $ · 33 % (nec. 65 %) · t -14.4 · 637 | -0.38 $ · 9 % (nec. 31 %) · t -3.0 · 53 |
| mitad a +30 %, resto a 2x o a 0 % | -1.99 $ · 29 % (nec. 69 %) · t -24.5 · 1143 | -1.06 $ · 42 % (nec. 71 %) · t -8.9 · 337 | -1.33 $ · 38 % (nec. 65 %) · t -9.4 · 385 | -0.84 $ · 36 % (nec. 65 %) · t -19.2 · 1516 | -0.87 $ · 36 % (nec. 67 %) · t -5.8 · 107 | -1.84 $ · 31 % (nec. 73 %) · t -9.8 · 170 | -1.60 $ · 30 % (nec. 62 %) · t -14.0 · 637 | -0.39 $ · 9 % (nec. 32 %) · t -3.0 · 53 |
| salir a los 30 min (stop −30 %) | -3.75 $ · 6 % (nec. 57 %) · t -49.4 · 1143 | -1.69 $ · 15 % (nec. 43 %) · t -9.6 · 337 | -3.34 $ · 7 % (nec. 51 %) · t -21.4 · 385 | -0.74 $ · 17 % (nec. 30 %) · t -8.3 · 1516 | -0.54 $ · 25 % (nec. 42 %) · t -2.8 · 107 | -3.22 $ · 10 % (nec. 83 %) · t -17.8 · 170 | -3.36 $ · 7 % (nec. 74 %) · t -36.8 · 637 | -0.45 $ · 0 % · t -4.8 · 53 |
| mitad a 2x, resto trailing 40 % | -3.01 $ · 10 % (nec. 50 %) · t -34.4 · 1143 | -1.34 $ · 20 % (nec. 41 %) · t -8.3 · 337 | -2.31 $ · 13 % (nec. 45 %) · t -14.5 · 385 | -0.89 $ · 17 % (nec. 33 %) · t -13.2 · 1516 | -0.95 $ · 20 % (nec. 41 %) · t -4.9 · 107 | -2.95 $ · 11 % (nec. 65 %) · t -15.5 · 170 | -2.38 $ · 10 % (nec. 52 %) · t -21.3 · 637 | -0.40 $ · 8 % (nec. 28 %) · t -3.1 · 53 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
