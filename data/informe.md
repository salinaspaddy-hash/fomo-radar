# Prueba en papel del radar

Actualizado: 2026-12-26 20:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1994** · abiertas: **18**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1994 | 12.5 % | 70 % | 14.3 % | -7015.16 $ | -7074.79 $ | -3.548 $ | -59.8 |
| Alertas de explosión | 1317 | 9.7 % | 72 % | 12.6 % | -5041.16 $ | -5078.60 $ | -3.856 $ | -60.3 |
| Momentum | 652 | 17.0 % | 65 % | 17.9 % | -1959.24 $ | -1981.08 $ | -3.038 $ | -24.9 |
| Smart money | 25 | 44.0 % | 64 % | 8.0 % | -14.77 $ | -15.11 $ | -0.604 $ | -1.5 |
| Filtro ENTRAR YA | 127 | 18.9 % | 53 % | 22.0 % | -257.89 $ | -269.11 $ | -2.119 $ | -6.9 |
| Sin filtro ENTRAR YA | 1867 | 12.1 % | 71 % | 13.8 % | -6757.27 $ | -6805.68 $ | -3.645 $ | -61.6 |
| Anti-scam (todas) | 704 | 15.9 % | 58 % | 15.8 % | -1768.75 $ | -1816.83 $ | -2.581 $ | -23.0 |
| **Anti-scam desde 17/12 17:00** | 685 | 15.6 % | 58 % | 15.8 % | -1746.55 $ | -1793.77 $ | -2.619 $ | -23.2 |
| Rechazadas por anti-scam | 1290 | 10.7 % | 78 % | 13.5 % | -5246.41 $ | -5257.95 $ | -4.076 $ | -63.9 |
| **Anti-scam v2 desde 17/12 18:50** | 481 | 15.2 % | 57 % | 14.8 % | -1196.25 $ | -1228.80 $ | -2.555 $ | -18.6 |
| Rechazadas por v2 (desde 17/12 18:50) | 1453 | 11.6 % | 75 % | 14.4 % | -5655.24 $ | -5680.23 $ | -3.909 $ | -61.7 |

Cierres: liquidez desaparecida (rug): 1396, stop -30 %: 438, TP hecho; resto al stop: 83, cierre a las 24h: 77

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 247 | 13.4 % | 71 % | -786.90 $ | -804.95 $ | -3.259 $ | -20.5 |
| Azar + anti-scam v1 · plan | 225 | 14.7 % | 71 % | -684.70 $ | -701.99 $ | -3.120 $ | -18.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 905 | 18.7 % | 66 % | -2451.21 $ | -2480.86 $ | -2.741 $ | -25.8 |
| 20 holders + anti-scam v2 · plan | 378 | 15.6 % | 51 % | -811.21 $ | -833.87 $ | -2.206 $ | -13.3 |
| Control sin filtro · plan | 648 | 0.8 % | 33 % | -2652.45 $ | -2687.21 $ | -4.147 $ | -45.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 26 · confluencia 101

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 172 | 23.3 % | 38 % | -131.47 $ | -144.48 $ | -0.840 $ | -3.5 |
| Copia top semanal · espejo | 164 | 23.2 % | 39 % | -124.44 $ | -136.89 $ | -0.835 $ | -3.2 |
| Copia backtest+ · plan | 17 | 11.8 % | 30 % | -21.24 $ | -22.59 $ | -1.329 $ | -1.9 |
| Copia backtest+ · espejo | 15 | 13.3 % | 26 % | -12.78 $ | -14.04 $ | -0.936 $ | -1.2 |
| Copia resto del top · espejo | 149 | 24.2 % | 40 % | -111.66 $ | -122.85 $ | -0.825 $ | -3.0 |
| Copia con 2+ traders vigilados · plan | 6 | 50.0 % | 39 % | +4.44 $ | +4.13 $ | +0.688 $ | +0.4 |
| Copia anti-scam v2 · plan | 151 | 22.5 % | 39 % | -124.57 $ | -135.38 $ | -0.897 $ | -4.0 |
| Copia anti-scam v2 · espejo | 145 | 22.8 % | 42 % | -122.78 $ | -133.21 $ | -0.919 $ | -3.9 |
| Confluencia anti-scam v2 · plan | 2474 | 15.2 % | 33 % | -3332.82 $ | -3522.80 $ | -1.424 $ | -17.3 |
| Confluencia (3+ top) · plan | 2951 | 14.9 % | 34 % | -4194.03 $ | -4418.76 $ | -1.497 $ | -20.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 20. Con backtest positivo (copia a 60 s, 7 días): CryptoHood55 (+15 %), TermiApes (+27 %), BasedShillBH (+1 %)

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
| plan actual (−30 %, mitad a 2x) | -3.22 $ · 8 % (nec. 65 %) · t -48.1 · 1361 | -1.67 $ · 18 % (nec. 56 %) · t -13.3 · 400 | -2.48 $ · 9 % (nec. 51 %) · t -18.2 · 434 | -1.03 $ · 16 % (nec. 36 %) · t -16.2 · 1773 | -0.91 $ · 23 % (nec. 47 %) · t -5.4 · 130 | -2.93 $ · 12 % (nec. 72 %) · t -17.5 · 200 | -2.49 $ · 9 % (nec. 65 %) · t -26.5 · 715 | -0.49 $ · 8 % (nec. 34 %) · t -3.5 · 61 |
| todo a +20 %, stop −30 % | -1.16 $ · 61 % (nec. 86 %) · t -17.5 · 1361 | -0.79 $ · 56 % (nec. 82 %) · t -8.9 · 400 | -0.89 $ · 63 % (nec. 85 %) · t -8.4 · 434 | -0.80 $ · 45 % (nec. 77 %) · t -23.6 · 1773 | -0.77 $ · 44 % (nec. 77 %) · t -7.1 · 130 | -0.92 $ · 65 % (nec. 87 %) · t -5.9 · 200 | -1.52 $ · 45 % (nec. 84 %) · t -16.7 · 715 | -0.51 $ · 11 % (nec. 56 %) · t -4.1 · 61 |
| todo a +30 %, stop −20 % | -1.40 $ · 47 % (nec. 77 %) · t -19.1 · 1361 | -0.81 $ · 40 % (nec. 67 %) · t -8.7 · 400 | -0.94 $ · 51 % (nec. 73 %) · t -8.0 · 434 | -0.78 $ · 29 % (nec. 60 %) · t -23.8 · 1773 | -0.69 $ · 29 % (nec. 58 %) · t -6.8 · 130 | -1.08 $ · 50 % (nec. 76 %) · t -6.2 · 200 | -1.50 $ · 38 % (nec. 75 %) · t -15.5 · 715 | -0.50 $ · 10 % (nec. 47 %) · t -4.0 · 61 |
| todo a +50 %, stop −30 % | -1.95 $ · 35 % (nec. 67 %) · t -22.6 · 1361 | -0.89 $ · 37 % (nec. 56 %) · t -7.3 · 400 | -1.24 $ · 42 % (nec. 64 %) · t -8.4 · 434 | -0.87 $ · 27 % (nec. 49 %) · t -19.8 · 1773 | -0.67 $ · 32 % (nec. 51 %) · t -4.4 · 130 | -1.41 $ · 40 % (nec. 67 %) · t -6.8 · 200 | -1.66 $ · 33 % (nec. 65 %) · t -14.9 · 715 | -0.46 $ · 10 % (nec. 33 %) · t -3.2 · 61 |
| mitad a +30 %, resto a 2x o a 0 % | -1.96 $ · 29 % (nec. 69 %) · t -26.6 · 1361 | -0.99 $ · 42 % (nec. 70 %) · t -9.1 · 400 | -1.23 $ · 39 % (nec. 65 %) · t -9.2 · 434 | -0.86 $ · 36 % (nec. 66 %) · t -21.4 · 1773 | -0.74 $ · 38 % (nec. 65 %) · t -5.4 · 130 | -1.82 $ · 30 % (nec. 74 %) · t -10.8 · 200 | -1.57 $ · 31 % (nec. 63 %) · t -14.5 · 715 | -0.45 $ · 10 % (nec. 32 %) · t -3.0 · 61 |
| salir a los 30 min (stop −30 %) | -3.69 $ · 6 % (nec. 54 %) · t -50.5 · 1361 | -1.61 $ · 15 % (nec. 42 %) · t -10.0 · 400 | -3.27 $ · 7 % (nec. 47 %) · t -20.9 · 434 | -0.78 $ · 17 % (nec. 31 %) · t -9.8 · 1773 | -0.39 $ · 27 % (nec. 39 %) · t -2.2 · 130 | -3.07 $ · 10 % (nec. 81 %) · t -18.2 · 200 | -3.33 $ · 7 % (nec. 72 %) · t -37.6 · 715 | -0.51 $ · 2 % (nec. 75 %) · t -4.5 · 61 |
| mitad a 2x, resto trailing 40 % | -2.96 $ · 10 % (nec. 50 %) · t -36.5 · 1361 | -1.28 $ · 20 % (nec. 40 %) · t -8.7 · 400 | -2.18 $ · 14 % (nec. 44 %) · t -14.4 · 434 | -0.92 $ · 16 % (nec. 32 %) · t -14.8 · 1773 | -0.72 $ · 24 % (nec. 40 %) · t -3.8 · 130 | -2.86 $ · 12 % (nec. 65 %) · t -16.2 · 200 | -2.33 $ · 11 % (nec. 51 %) · t -21.8 · 715 | -0.44 $ · 8 % (nec. 25 %) · t -2.8 · 61 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
