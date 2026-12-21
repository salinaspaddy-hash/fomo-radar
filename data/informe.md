# Prueba en papel del radar

Actualizado: 2026-12-21 11:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **898** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 898 | 10.2 % | 71 % | 11.8 % | -3301.66 $ | -3327.76 $ | -3.706 $ | -44.9 |
| Alertas de explosión | 592 | 7.9 % | 76 % | 10.3 % | -2367.59 $ | -2381.72 $ | -4.023 $ | -46.7 |
| Momentum | 296 | 14.5 % | 65 % | 15.2 % | -921.72 $ | -933.48 $ | -3.154 $ | -18.1 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 51 | 13.7 % | 42 % | 15.7 % | -115.10 $ | -119.13 $ | -2.336 $ | -3.8 |
| Sin filtro ENTRAR YA | 847 | 10.0 % | 75 % | 11.6 % | -3186.55 $ | -3208.62 $ | -3.788 $ | -48.1 |
| Anti-scam (todas) | 346 | 13.9 % | 61 % | 13.0 % | -963.00 $ | -984.59 $ | -2.846 $ | -18.3 |
| **Anti-scam desde 17/12 17:00** | 327 | 13.1 % | 62 % | 12.8 % | -940.81 $ | -961.52 $ | -2.940 $ | -18.8 |
| Rechazadas por anti-scam | 552 | 8.0 % | 82 % | 11.1 % | -2338.65 $ | -2343.17 $ | -4.245 $ | -50.2 |
| **Anti-scam v2 desde 17/12 18:50** | 228 | 13.6 % | 61 % | 12.3 % | -646.53 $ | -661.44 $ | -2.901 $ | -14.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 610 | 8.7 % | 78 % | 12.0 % | -2491.45 $ | -2500.56 $ | -4.099 $ | -47.9 |

Cierres: liquidez desaparecida (rug): 625, stop -30 %: 210, cierre a las 24h: 34, TP hecho; resto al stop: 29

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 92 | 17.4 % | 71 % | -267.71 $ | -274.72 $ | -2.986 $ | -10.6 |
| Azar + anti-scam v1 · plan | 79 | 20.3 % | 70 % | -206.45 $ | -212.95 $ | -2.696 $ | -8.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 347 | 18.4 % | 67 % | -1049.46 $ | -1058.93 $ | -3.052 $ | -16.7 |
| 20 holders + anti-scam v2 · plan | 131 | 19.1 % | 57 % | -324.43 $ | -331.84 $ | -2.533 $ | -8.4 |
| Control sin filtro · plan | 159 | 0.0 % | – | -652.00 $ | -660.70 $ | -4.155 $ | -27.3 |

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
| Confluencia anti-scam v2 · plan | 972 | 14.9 % | 30 % | -1262.71 $ | -1340.00 $ | -1.379 $ | -9.2 |
| Confluencia (3+ top) · plan | 1123 | 14.2 % | 31 % | -1570.89 $ | -1659.52 $ | -1.478 $ | -10.7 |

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
| plan actual (−30 %, mitad a 2x) | -3.58 $ · 5 % (nec. 63 %) · t -30.2 · 442 | -1.80 $ · 20 % (nec. 55 %) · t -5.2 · 94 | -2.77 $ · 9 % (nec. 52 %) · t -11.0 · 154 | -0.93 $ · 16 % (nec. 31 %) · t -5.2 · 371 | -0.72 $ · 26 % (nec. 44 %) · t -1.5 · 23 | -3.11 $ · 10 % (nec. 79 %) · t -10.6 · 59 | -3.03 $ · 7 % (nec. 69 %) · t -19.3 · 243 | -0.74 $ · 7 % (nec. 96 %) · t -2.3 · 15 |
| todo a +20 %, stop −30 % | -1.33 $ · 61 % (nec. 87 %) · t -10.8 · 442 | -1.08 $ · 54 % (nec. 85 %) · t -5.0 · 94 | -0.76 $ · 69 % (nec. 86 %) · t -4.2 · 154 | -0.88 $ · 45 % (nec. 79 %) · t -11.0 · 371 | -0.42 $ · 57 % (nec. 75 %) · t -1.7 · 23 | -0.72 $ · 71 % (nec. 88 %) · t -2.5 · 59 | -1.77 $ · 47 % (nec. 86 %) · t -10.5 · 243 | -0.74 $ · 7 % (nec. 96 %) · t -2.3 · 15 |
| todo a +30 %, stop −20 % | -1.66 $ · 47 % (nec. 79 %) · t -12.2 · 442 | -1.27 $ · 35 % (nec. 71 %) · t -5.6 · 94 | -0.85 $ · 56 % (nec. 76 %) · t -4.1 · 154 | -0.87 $ · 29 % (nec. 61 %) · t -11.3 · 371 | -0.28 $ · 43 % (nec. 55 %) · t -1.1 · 23 | -0.96 $ · 56 % (nec. 78 %) · t -2.9 · 59 | -1.73 $ · 41 % (nec. 77 %) · t -9.7 · 243 | -0.74 $ · 7 % (nec. 96 %) · t -2.3 · 15 |
| todo a +50 %, stop −30 % | -2.21 $ · 34 % (nec. 68 %) · t -14.2 · 442 | -1.32 $ · 34 % (nec. 60 %) · t -4.7 · 94 | -1.18 $ · 46 % (nec. 66 %) · t -4.6 · 154 | -0.96 $ · 26 % (nec. 51 %) · t -9.6 · 371 | -0.34 $ · 43 % (nec. 54 %) · t -0.9 · 23 | -1.77 $ · 37 % (nec. 69 %) · t -4.5 · 59 | -1.92 $ · 35 % (nec. 68 %) · t -9.4 · 243 | -0.74 $ · 7 % (nec. 96 %) · t -2.3 · 15 |
| mitad a +30 %, resto a 2x o a 0 % | -2.25 $ · 26 % (nec. 68 %) · t -16.9 · 442 | -1.32 $ · 37 % (nec. 69 %) · t -5.1 · 94 | -1.27 $ · 39 % (nec. 65 %) · t -5.6 · 154 | -0.98 $ · 35 % (nec. 67 %) · t -10.6 · 371 | -0.49 $ · 57 % (nec. 79 %) · t -1.9 · 23 | -1.78 $ · 32 % (nec. 73 %) · t -5.5 · 59 | -1.86 $ · 32 % (nec. 65 %) · t -9.5 · 243 | -0.74 $ · 7 % (nec. 96 %) · t -2.3 · 15 |
| salir a los 30 min (stop −30 %) | -4.11 $ · 4 % (nec. 46 %) · t -31.4 · 442 | -1.81 $ · 13 % (nec. 33 %) · t -3.8 · 94 | -3.45 $ · 8 % (nec. 41 %) · t -10.9 · 154 | -0.75 $ · 16 % (nec. 28 %) · t -3.0 · 371 | -0.43 $ · 30 % (nec. 58 %) · t -2.1 · 23 | -3.51 $ · 5 % (nec. 86 %) · t -12.2 · 59 | -4.00 $ · 4 % (nec. 81 %) · t -31.6 · 243 | -0.70 $ · 0 % · t -2.2 · 15 |
| mitad a 2x, resto trailing 40 % | -3.33 $ · 8 % (nec. 45 %) · t -22.4 · 442 | -1.34 $ · 21 % (nec. 40 %) · t -3.6 · 94 | -2.45 $ · 12 % (nec. 42 %) · t -8.9 · 154 | -0.94 $ · 16 % (nec. 31 %) · t -5.7 · 371 | -0.87 $ · 26 % (nec. 51 %) · t -2.4 · 23 | -3.11 $ · 10 % (nec. 79 %) · t -10.6 · 59 | -2.86 $ · 8 % (nec. 51 %) · t -15.5 · 243 | -0.74 $ · 7 % (nec. 96 %) · t -2.3 · 15 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
