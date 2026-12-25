# Prueba en papel del radar

Actualizado: 2026-12-25 01:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1629** · abiertas: **16**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1629 | 12.2 % | 70 % | 14.0 % | -5717.35 $ | -5767.21 $ | -3.540 $ | -55.1 |
| Alertas de explosión | 1058 | 9.6 % | 72 % | 12.7 % | -4026.15 $ | -4057.02 $ | -3.835 $ | -53.1 |
| Momentum | 548 | 15.9 % | 66 % | 16.8 % | -1676.35 $ | -1695.00 $ | -3.093 $ | -24.9 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 113 | 18.6 % | 51 % | 21.2 % | -232.29 $ | -242.16 $ | -2.143 $ | -6.3 |
| Sin filtro ENTRAR YA | 1516 | 11.7 % | 72 % | 13.5 % | -5485.06 $ | -5525.06 $ | -3.644 $ | -57.4 |
| Anti-scam (todas) | 614 | 15.6 % | 60 % | 15.3 % | -1576.30 $ | -1616.76 $ | -2.633 $ | -22.8 |
| **Anti-scam desde 17/12 17:00** | 595 | 15.3 % | 60 % | 15.3 % | -1554.10 $ | -1593.70 $ | -2.678 $ | -23.1 |
| Rechazadas por anti-scam | 1015 | 10.1 % | 77 % | 13.2 % | -4141.05 $ | -4150.45 $ | -4.089 $ | -57.9 |
| **Anti-scam v2 desde 17/12 18:50** | 418 | 15.3 % | 60 % | 14.6 % | -1054.41 $ | -1081.78 $ | -2.588 $ | -18.6 |
| Rechazadas por v2 (desde 17/12 18:50) | 1151 | 11.0 % | 74 % | 14.1 % | -4499.26 $ | -4519.68 $ | -3.927 $ | -55.9 |

Cierres: liquidez desaparecida (rug): 1121, stop -30 %: 374, TP hecho; resto al stop: 69, cierre a las 24h: 65

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 194 | 13.9 % | 70 % | -605.77 $ | -619.88 $ | -3.195 $ | -17.3 |
| Azar + anti-scam v1 · plan | 175 | 15.4 % | 69 % | -513.91 $ | -527.45 $ | -3.014 $ | -15.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 743 | 19.0 % | 65 % | -1996.20 $ | -2020.24 $ | -2.719 $ | -22.5 |
| 20 holders + anti-scam v2 · plan | 304 | 16.4 % | 50 % | -623.02 $ | -641.61 $ | -2.111 $ | -11.0 |
| Control sin filtro · plan | 483 | 0.6 % | 31 % | -1951.46 $ | -1978.18 $ | -4.096 $ | -38.3 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 13 · confluencia 112

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 130 | 23.8 % | 38 % | -92.47 $ | -103.22 $ | -0.794 $ | -2.8 |
| Copia top semanal · espejo | 126 | 22.2 % | 38 % | -98.36 $ | -108.42 $ | -0.860 $ | -2.9 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 6 | 16.7 % | 30 % | -2.26 $ | -2.84 $ | -0.473 $ | -0.6 |
| Copia resto del top · espejo | 120 | 22.5 % | 39 % | -96.10 $ | -105.58 $ | -0.880 $ | -2.8 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 114 | 22.8 % | 38 % | -89.37 $ | -98.25 $ | -0.862 $ | -3.3 |
| Copia anti-scam v2 · espejo | 109 | 21.1 % | 42 % | -100.24 $ | -108.48 $ | -0.995 $ | -3.8 |
| Confluencia anti-scam v2 · plan | 2070 | 15.6 % | 32 % | -2740.20 $ | -2897.52 $ | -1.400 $ | -15.0 |
| Confluencia (3+ top) · plan | 2440 | 15.0 % | 33 % | -3429.43 $ | -3613.51 $ | -1.481 $ | -17.6 |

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
| plan actual (−30 %, mitad a 2x) | -3.23 $ · 7 % (nec. 67 %) · t -42.9 · 1044 | -1.75 $ · 18 % (nec. 58 %) · t -12.5 · 312 | -2.57 $ · 9 % (nec. 56 %) · t -17.9 · 356 | -0.98 $ · 17 % (nec. 36 %) · t -12.9 · 1343 | -1.07 $ · 18 % (nec. 45 %) · t -5.6 · 98 | -2.96 $ · 13 % (nec. 71 %) · t -14.8 · 151 | -2.51 $ · 9 % (nec. 63 %) · t -24.2 · 584 | -0.44 $ · 8 % (nec. 36 %) · t -3.4 · 49 |
| todo a +20 %, stop −30 % | -1.20 $ · 61 % (nec. 87 %) · t -15.8 · 1044 | -0.81 $ · 56 % (nec. 82 %) · t -7.9 · 312 | -0.91 $ · 63 % (nec. 85 %) · t -7.7 · 356 | -0.79 $ · 46 % (nec. 77 %) · t -20.2 · 1343 | -0.80 $ · 44 % (nec. 77 %) · t -6.2 · 98 | -0.95 $ · 66 % (nec. 88 %) · t -5.1 · 151 | -1.57 $ · 44 % (nec. 85 %) · t -15.5 · 584 | -0.42 $ · 12 % (nec. 53 %) · t -3.7 · 49 |
| todo a +30 %, stop −20 % | -1.46 $ · 46 % (nec. 77 %) · t -17.3 · 1044 | -0.86 $ · 40 % (nec. 67 %) · t -7.9 · 312 | -0.96 $ · 51 % (nec. 74 %) · t -7.3 · 356 | -0.78 $ · 29 % (nec. 59 %) · t -20.6 · 1343 | -0.76 $ · 27 % (nec. 58 %) · t -6.6 · 98 | -1.03 $ · 54 % (nec. 77 %) · t -5.0 · 151 | -1.52 $ · 38 % (nec. 75 %) · t -14.1 · 584 | -0.43 $ · 10 % (nec. 46 %) · t -3.6 · 49 |
| todo a +50 %, stop −30 % | -1.92 $ · 36 % (nec. 67 %) · t -19.4 · 1044 | -0.91 $ · 37 % (nec. 57 %) · t -6.5 · 312 | -1.23 $ · 42 % (nec. 64 %) · t -7.5 · 356 | -0.87 $ · 27 % (nec. 50 %) · t -17.1 · 1343 | -0.82 $ · 29 % (nec. 52 %) · t -4.8 · 98 | -1.47 $ · 42 % (nec. 68 %) · t -5.9 · 151 | -1.67 $ · 33 % (nec. 65 %) · t -13.5 · 584 | -0.39 $ · 10 % (nec. 32 %) · t -2.8 · 49 |
| mitad a +30 %, resto a 2x o a 0 % | -1.97 $ · 30 % (nec. 69 %) · t -23.1 · 1044 | -1.04 $ · 42 % (nec. 71 %) · t -8.3 · 312 | -1.30 $ · 38 % (nec. 65 %) · t -8.9 · 356 | -0.84 $ · 36 % (nec. 65 %) · t -18.0 · 1343 | -0.87 $ · 37 % (nec. 69 %) · t -5.7 · 98 | -1.79 $ · 32 % (nec. 73 %) · t -8.9 · 151 | -1.58 $ · 31 % (nec. 62 %) · t -13.1 · 584 | -0.40 $ · 10 % (nec. 33 %) · t -2.8 · 49 |
| salir a los 30 min (stop −30 %) | -3.73 $ · 6 % (nec. 57 %) · t -46.4 · 1044 | -1.72 $ · 15 % (nec. 44 %) · t -9.3 · 312 | -3.27 $ · 8 % (nec. 50 %) · t -19.7 · 356 | -0.74 $ · 17 % (nec. 30 %) · t -7.7 · 1343 | -0.62 $ · 26 % (nec. 47 %) · t -3.4 · 98 | -3.22 $ · 10 % (nec. 83 %) · t -16.6 · 151 | -3.38 $ · 7 % (nec. 74 %) · t -35.6 · 584 | -0.46 $ · 0 % · t -4.5 · 49 |
| mitad a 2x, resto trailing 40 % | -2.98 $ · 10 % (nec. 50 %) · t -32.4 · 1044 | -1.36 $ · 20 % (nec. 41 %) · t -8.2 · 312 | -2.25 $ · 13 % (nec. 44 %) · t -13.5 · 356 | -0.90 $ · 17 % (nec. 33 %) · t -12.3 · 1343 | -0.98 $ · 19 % (nec. 42 %) · t -5.0 · 98 | -2.90 $ · 13 % (nec. 65 %) · t -13.9 · 151 | -2.37 $ · 10 % (nec. 51 %) · t -20.3 · 584 | -0.41 $ · 8 % (nec. 29 %) · t -2.9 · 49 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
