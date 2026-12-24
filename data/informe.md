# Prueba en papel del radar

Actualizado: 2026-12-25 00:49 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1620** · abiertas: **18**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1620 | 12.3 % | 70 % | 14.0 % | -5684.89 $ | -5734.27 $ | -3.540 $ | -54.9 |
| Alertas de explosión | 1051 | 9.7 % | 72 % | 12.7 % | -4003.89 $ | -4034.33 $ | -3.839 $ | -52.9 |
| Momentum | 546 | 15.9 % | 66 % | 16.8 % | -1666.15 $ | -1684.74 $ | -3.086 $ | -24.8 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 111 | 18.9 % | 52 % | 20.7 % | -229.89 $ | -239.53 $ | -2.158 $ | -6.3 |
| Sin filtro ENTRAR YA | 1509 | 11.8 % | 72 % | 13.5 % | -5455.00 $ | -5494.74 $ | -3.641 $ | -57.1 |
| Anti-scam (todas) | 611 | 15.7 % | 60 % | 15.2 % | -1571.85 $ | -1611.99 $ | -2.638 $ | -22.8 |
| **Anti-scam desde 17/12 17:00** | 592 | 15.4 % | 60 % | 15.2 % | -1549.65 $ | -1588.92 $ | -2.684 $ | -23.1 |
| Rechazadas por anti-scam | 1009 | 10.2 % | 77 % | 13.3 % | -4113.04 $ | -4122.28 $ | -4.086 $ | -57.6 |
| **Anti-scam v2 desde 17/12 18:50** | 416 | 15.4 % | 60 % | 14.4 % | -1052.01 $ | -1079.15 $ | -2.594 $ | -18.6 |
| Rechazadas por v2 (desde 17/12 18:50) | 1144 | 11.1 % | 74 % | 14.2 % | -4469.20 $ | -4489.36 $ | -3.924 $ | -55.6 |

Cierres: liquidez desaparecida (rug): 1116, stop -30 %: 371, TP hecho; resto al stop: 68, cierre a las 24h: 65

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 193 | 14.0 % | 70 % | -600.67 $ | -614.78 $ | -3.185 $ | -17.2 |
| Azar + anti-scam v1 · plan | 174 | 15.5 % | 69 % | -508.81 $ | -522.35 $ | -3.002 $ | -15.1 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 742 | 19.0 % | 65 % | -1991.10 $ | -2015.14 $ | -2.716 $ | -22.5 |
| 20 holders + anti-scam v2 · plan | 304 | 16.4 % | 50 % | -623.02 $ | -641.61 $ | -2.111 $ | -11.0 |
| Control sin filtro · plan | 479 | 0.6 % | 31 % | -1936.07 $ | -1962.60 $ | -4.097 $ | -38.2 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 14 · confluencia 113

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 130 | 23.8 % | 38 % | -92.47 $ | -103.22 $ | -0.794 $ | -2.8 |
| Copia top semanal · espejo | 125 | 22.4 % | 38 % | -93.86 $ | -103.84 $ | -0.831 $ | -2.8 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 6 | 16.7 % | 30 % | -2.26 $ | -2.84 $ | -0.473 $ | -0.6 |
| Copia resto del top · espejo | 119 | 22.7 % | 38 % | -91.60 $ | -101.00 $ | -0.849 $ | -2.7 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 114 | 22.8 % | 38 % | -89.37 $ | -98.25 $ | -0.862 $ | -3.3 |
| Copia anti-scam v2 · espejo | 109 | 21.1 % | 42 % | -100.24 $ | -108.48 $ | -0.995 $ | -3.8 |
| Confluencia anti-scam v2 · plan | 2062 | 15.4 % | 33 % | -2768.25 $ | -2924.95 $ | -1.419 $ | -15.4 |
| Confluencia (3+ top) · plan | 2428 | 14.9 % | 33 % | -3458.99 $ | -3641.92 $ | -1.500 $ | -17.9 |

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
| plan actual (−30 %, mitad a 2x) | -3.22 $ · 8 % (nec. 67 %) · t -42.7 · 1039 | -1.75 $ · 18 % (nec. 58 %) · t -12.5 · 312 | -2.56 $ · 9 % (nec. 56 %) · t -17.7 · 354 | -0.98 $ · 17 % (nec. 36 %) · t -12.9 · 1324 | -1.06 $ · 19 % (nec. 45 %) · t -5.5 · 97 | -2.94 $ · 13 % (nec. 71 %) · t -14.6 · 150 | -2.51 $ · 9 % (nec. 63 %) · t -24.1 · 582 | -0.44 $ · 8 % (nec. 36 %) · t -3.4 · 49 |
| todo a +20 %, stop −30 % | -1.20 $ · 61 % (nec. 87 %) · t -15.7 · 1039 | -0.81 $ · 56 % (nec. 82 %) · t -7.9 · 312 | -0.90 $ · 63 % (nec. 85 %) · t -7.6 · 354 | -0.78 $ · 46 % (nec. 77 %) · t -20.0 · 1324 | -0.79 $ · 44 % (nec. 77 %) · t -6.1 · 97 | -0.96 $ · 65 % (nec. 88 %) · t -5.2 · 150 | -1.57 $ · 44 % (nec. 85 %) · t -15.4 · 582 | -0.42 $ · 12 % (nec. 53 %) · t -3.7 · 49 |
| todo a +30 %, stop −20 % | -1.46 $ · 46 % (nec. 77 %) · t -17.3 · 1039 | -0.86 $ · 40 % (nec. 67 %) · t -7.9 · 312 | -0.96 $ · 51 % (nec. 74 %) · t -7.3 · 354 | -0.77 $ · 29 % (nec. 59 %) · t -20.4 · 1324 | -0.76 $ · 27 % (nec. 58 %) · t -6.5 · 97 | -1.04 $ · 53 % (nec. 77 %) · t -5.0 · 150 | -1.51 $ · 38 % (nec. 75 %) · t -14.1 · 582 | -0.43 $ · 10 % (nec. 46 %) · t -3.6 · 49 |
| todo a +50 %, stop −30 % | -1.91 $ · 36 % (nec. 67 %) · t -19.2 · 1039 | -0.91 $ · 37 % (nec. 57 %) · t -6.5 · 312 | -1.21 $ · 42 % (nec. 64 %) · t -7.4 · 354 | -0.87 $ · 27 % (nec. 50 %) · t -17.0 · 1324 | -0.81 $ · 29 % (nec. 52 %) · t -4.7 · 97 | -1.44 $ · 42 % (nec. 68 %) · t -5.8 · 150 | -1.66 $ · 33 % (nec. 65 %) · t -13.4 · 582 | -0.39 $ · 10 % (nec. 32 %) · t -2.8 · 49 |
| mitad a +30 %, resto a 2x o a 0 % | -1.97 $ · 30 % (nec. 69 %) · t -23.0 · 1039 | -1.04 $ · 42 % (nec. 71 %) · t -8.3 · 312 | -1.28 $ · 38 % (nec. 65 %) · t -8.8 · 354 | -0.84 $ · 36 % (nec. 65 %) · t -17.8 · 1324 | -0.86 $ · 37 % (nec. 69 %) · t -5.6 · 97 | -1.79 $ · 32 % (nec. 73 %) · t -8.8 · 150 | -1.57 $ · 31 % (nec. 62 %) · t -13.0 · 582 | -0.40 $ · 10 % (nec. 33 %) · t -2.8 · 49 |
| salir a los 30 min (stop −30 %) | -3.73 $ · 6 % (nec. 57 %) · t -46.2 · 1039 | -1.72 $ · 15 % (nec. 44 %) · t -9.3 · 312 | -3.26 $ · 8 % (nec. 50 %) · t -19.5 · 354 | -0.76 $ · 17 % (nec. 31 %) · t -7.9 · 1324 | -0.62 $ · 26 % (nec. 47 %) · t -3.4 · 97 | -3.20 $ · 10 % (nec. 83 %) · t -16.5 · 150 | -3.38 $ · 7 % (nec. 74 %) · t -35.5 · 582 | -0.46 $ · 0 % · t -4.5 · 49 |
| mitad a 2x, resto trailing 40 % | -2.97 $ · 10 % (nec. 50 %) · t -32.2 · 1039 | -1.36 $ · 20 % (nec. 41 %) · t -8.2 · 312 | -2.24 $ · 13 % (nec. 44 %) · t -13.3 · 354 | -0.90 $ · 17 % (nec. 33 %) · t -12.2 · 1324 | -0.97 $ · 20 % (nec. 42 %) · t -4.9 · 97 | -2.89 $ · 13 % (nec. 65 %) · t -13.8 · 150 | -2.36 $ · 10 % (nec. 51 %) · t -20.2 · 582 | -0.41 $ · 8 % (nec. 29 %) · t -2.9 · 49 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
