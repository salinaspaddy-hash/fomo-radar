# Prueba en papel del radar

Actualizado: 2026-12-22 10:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1088** · abiertas: **16**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1088 | 10.8 % | 70 % | 12.7 % | -3956.16 $ | -3988.06 $ | -3.665 $ | -48.2 |
| Alertas de explosión | 722 | 8.3 % | 74 % | 11.1 % | -2860.96 $ | -2879.08 $ | -3.988 $ | -48.9 |
| Momentum | 355 | 15.5 % | 66 % | 16.3 % | -1077.75 $ | -1091.32 $ | -3.074 $ | -19.6 |
| Smart money | 11 | 18.2 % | 76 % | 0.0 % | -17.45 $ | -17.66 $ | -1.605 $ | -3.2 |
| Filtro ENTRAR YA | 65 | 16.9 % | 47 % | 18.5 % | -143.50 $ | -148.96 $ | -2.292 $ | -4.4 |
| Sin filtro ENTRAR YA | 1023 | 10.4 % | 73 % | 12.3 % | -3812.66 $ | -3839.11 $ | -3.753 $ | -51.3 |
| Anti-scam (todas) | 411 | 14.1 % | 61 % | 13.4 % | -1129.98 $ | -1155.99 $ | -2.813 $ | -19.9 |
| **Anti-scam desde 17/12 17:00** | 392 | 13.5 % | 62 % | 13.3 % | -1107.78 $ | -1132.92 $ | -2.890 $ | -20.3 |
| Rechazadas por anti-scam | 677 | 8.7 % | 79 % | 12.3 % | -2826.17 $ | -2832.08 $ | -4.183 $ | -51.8 |
| **Anti-scam v2 desde 17/12 18:50** | 275 | 13.5 % | 61 % | 12.4 % | -765.59 $ | -783.43 $ | -2.849 $ | -16.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 753 | 9.6 % | 76 % | 13.1 % | -3026.88 $ | -3038.88 $ | -4.036 $ | -49.6 |

Cierres: liquidez desaparecida (rug): 764, stop -30 %: 244, cierre a las 24h: 41, TP hecho; resto al stop: 39

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 122 | 15.6 % | 69 % | -375.16 $ | -384.12 $ | -3.149 $ | -12.8 |
| Azar + anti-scam v1 · plan | 106 | 17.9 % | 68 % | -298.59 $ | -307.05 $ | -2.897 $ | -10.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 451 | 18.6 % | 67 % | -1316.28 $ | -1329.42 $ | -2.948 $ | -19.0 |
| 20 holders + anti-scam v2 · plan | 177 | 18.1 % | 57 % | -405.69 $ | -416.01 $ | -2.350 $ | -9.7 |
| Control sin filtro · plan | 243 | 0.0 % | – | -998.03 $ | -1011.54 $ | -4.163 $ | -33.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 41 · confluencia 103

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 68 | 14.7 % | 52 % | -103.92 $ | -108.77 $ | -1.599 $ | -5.8 |
| Copia top semanal · espejo | 82 | 25.6 % | 35 % | -36.19 $ | -42.84 $ | -0.522 $ | -1.3 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 80 | 26.2 % | 36 % | -35.14 $ | -41.56 $ | -0.519 $ | -1.2 |
| Copia con 2+ traders vigilados · plan | 1 | 100.0 % | – | +1.56 $ | +1.41 $ | +1.410 $ | – |
| Copia anti-scam v2 · plan | 59 | 11.9 % | 44 % | -92.91 $ | -96.87 $ | -1.642 $ | -5.3 |
| Copia anti-scam v2 · espejo | 73 | 23.3 % | 37 % | -45.22 $ | -50.74 $ | -0.695 $ | -1.9 |
| Confluencia anti-scam v2 · plan | 1217 | 14.8 % | 31 % | -1663.60 $ | -1759.50 $ | -1.446 $ | -11.3 |
| Confluencia (3+ top) · plan | 1420 | 14.1 % | 32 % | -2072.83 $ | -2183.88 $ | -1.538 $ | -13.1 |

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
| plan actual (−30 %, mitad a 2x) | -3.44 $ · 6 % (nec. 65 %) · t -34.2 · 599 | -1.72 $ · 20 % (nec. 56 %) · t -7.1 · 148 | -2.69 $ · 8 % (nec. 53 %) · t -12.9 · 198 | -1.02 $ · 17 % (nec. 35 %) · t -8.0 · 581 | -1.06 $ · 21 % (nec. 46 %) · t -2.6 · 29 | -3.21 $ · 9 % (nec. 69 %) · t -12.3 · 86 | -2.84 $ · 8 % (nec. 72 %) · t -21.1 · 322 | -0.57 $ · 8 % (nec. 41 %) · t -2.5 · 25 |
| todo a +20 %, stop −30 % | -1.39 $ · 59 % (nec. 87 %) · t -13.2 · 599 | -0.82 $ · 57 % (nec. 83 %) · t -5.4 · 148 | -0.87 $ · 65 % (nec. 85 %) · t -5.5 · 198 | -0.82 $ · 47 % (nec. 78 %) · t -13.0 · 581 | -0.82 $ · 45 % (nec. 77 %) · t -3.0 · 29 | -0.99 $ · 65 % (nec. 88 %) · t -4.0 · 86 | -1.64 $ · 47 % (nec. 86 %) · t -11.6 · 322 | -0.62 $ · 8 % (nec. 67 %) · t -3.0 · 25 |
| todo a +30 %, stop −20 % | -1.65 $ · 46 % (nec. 78 %) · t -14.3 · 599 | -0.94 $ · 41 % (nec. 69 %) · t -5.6 · 148 | -0.97 $ · 52 % (nec. 75 %) · t -5.4 · 198 | -0.85 $ · 29 % (nec. 61 %) · t -13.8 · 581 | -0.63 $ · 34 % (nec. 59 %) · t -2.4 · 29 | -1.13 $ · 53 % (nec. 78 %) · t -4.0 · 86 | -1.64 $ · 39 % (nec. 76 %) · t -11.0 · 322 | -0.58 $ · 8 % (nec. 54 %) · t -2.8 · 25 |
| todo a +50 %, stop −30 % | -2.08 $ · 35 % (nec. 68 %) · t -15.6 · 599 | -0.98 $ · 37 % (nec. 58 %) · t -4.6 · 148 | -1.18 $ · 44 % (nec. 65 %) · t -5.3 · 198 | -0.98 $ · 26 % (nec. 51 %) · t -12.3 · 581 | -0.76 $ · 34 % (nec. 57 %) · t -2.2 · 29 | -1.74 $ · 38 % (nec. 69 %) · t -5.3 · 86 | -1.87 $ · 34 % (nec. 67 %) · t -11.0 · 322 | -0.57 $ · 8 % (nec. 40 %) · t -2.5 · 25 |
| mitad a +30 %, resto a 2x o a 0 % | -2.18 $ · 28 % (nec. 70 %) · t -19.1 · 599 | -1.11 $ · 43 % (nec. 73 %) · t -6.0 · 148 | -1.31 $ · 39 % (nec. 66 %) · t -6.6 · 198 | -0.92 $ · 36 % (nec. 67 %) · t -12.4 · 581 | -0.88 $ · 45 % (nec. 81 %) · t -3.2 · 29 | -1.99 $ · 28 % (nec. 73 %) · t -7.5 · 86 | -1.78 $ · 31 % (nec. 65 %) · t -10.9 · 322 | -0.54 $ · 8 % (nec. 33 %) · t -2.2 · 25 |
| salir a los 30 min (stop −30 %) | -3.96 $ · 5 % (nec. 51 %) · t -35.9 · 599 | -1.56 $ · 16 % (nec. 38 %) · t -4.7 · 148 | -3.43 $ · 7 % (nec. 42 %) · t -13.4 · 198 | -0.76 $ · 17 % (nec. 30 %) · t -4.2 · 581 | -0.63 $ · 24 % (nec. 61 %) · t -2.7 · 29 | -3.65 $ · 3 % (nec. 86 %) · t -15.8 · 86 | -3.69 $ · 5 % (nec. 80 %) · t -31.1 · 322 | -0.54 $ · 0 % · t -2.8 · 25 |
| mitad a 2x, resto trailing 40 % | -3.17 $ · 9 % (nec. 47 %) · t -25.3 · 599 | -1.26 $ · 21 % (nec. 39 %) · t -4.6 · 148 | -2.40 $ · 11 % (nec. 42 %) · t -10.5 · 198 | -0.93 $ · 17 % (nec. 32 %) · t -7.3 · 581 | -1.18 $ · 21 % (nec. 53 %) · t -3.6 · 29 | -3.25 $ · 9 % (nec. 75 %) · t -13.3 · 86 | -2.68 $ · 10 % (nec. 55 %) · t -17.1 · 322 | -0.55 $ · 8 % (nec. 35 %) · t -2.3 · 25 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
