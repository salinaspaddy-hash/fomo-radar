# Prueba en papel del radar

Actualizado: 2026-12-25 19:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1781** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1781 | 12.4 % | 70 % | 14.1 % | -6288.03 $ | -6341.32 $ | -3.561 $ | -58.4 |
| Alertas de explosión | 1159 | 9.9 % | 72 % | 12.9 % | -4400.86 $ | -4434.14 $ | -3.826 $ | -55.2 |
| Momentum | 599 | 15.9 % | 68 % | 16.7 % | -1872.32 $ | -1891.98 $ | -3.159 $ | -27.1 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 119 | 18.5 % | 52 % | 21.8 % | -243.83 $ | -254.31 $ | -2.137 $ | -6.6 |
| Sin filtro ENTRAR YA | 1662 | 11.9 % | 72 % | 13.5 % | -6044.21 $ | -6087.01 $ | -3.662 $ | -60.7 |
| Anti-scam (todas) | 647 | 15.6 % | 59 % | 15.5 % | -1651.48 $ | -1694.50 $ | -2.619 $ | -23.3 |
| **Anti-scam desde 17/12 17:00** | 628 | 15.3 % | 60 % | 15.4 % | -1629.28 $ | -1671.43 $ | -2.662 $ | -23.6 |
| Rechazadas por anti-scam | 1134 | 10.5 % | 79 % | 13.3 % | -4636.55 $ | -4646.82 $ | -4.098 $ | -62.0 |
| **Anti-scam v2 desde 17/12 18:50** | 444 | 15.1 % | 60 % | 14.6 % | -1122.35 $ | -1151.63 $ | -2.594 $ | -19.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 1277 | 11.4 % | 75 % | 14.2 % | -5002.00 $ | -5023.93 $ | -3.934 $ | -59.4 |

Cierres: liquidez desaparecida (rug): 1236, stop -30 %: 402, TP hecho; resto al stop: 76, cierre a las 24h: 67

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 220 | 13.2 % | 71 % | -695.31 $ | -711.44 $ | -3.234 $ | -19.1 |
| Azar + anti-scam v1 · plan | 199 | 14.6 % | 70 % | -598.21 $ | -613.58 $ | -3.083 $ | -17.1 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 828 | 18.7 % | 65 % | -2253.28 $ | -2279.96 $ | -2.754 $ | -24.4 |
| 20 holders + anti-scam v2 · plan | 345 | 16.2 % | 51 % | -726.47 $ | -747.03 $ | -2.165 $ | -12.2 |
| Control sin filtro · plan | 551 | 0.5 % | 31 % | -2244.07 $ | -2273.66 $ | -4.126 $ | -42.3 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 18 · confluencia 80

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 137 | 23.4 % | 37 % | -99.58 $ | -110.84 $ | -0.809 $ | -2.9 |
| Copia top semanal · espejo | 138 | 21.0 % | 36 % | -110.45 $ | -121.18 $ | -0.878 $ | -3.0 |
| Copia backtest+ · plan | 8 | 0.0 % | – | -12.84 $ | -13.59 $ | -1.699 $ | -4.8 |
| Copia backtest+ · espejo | 8 | 12.5 % | 38 % | -7.03 $ | -7.69 $ | -0.961 $ | -1.4 |
| Copia resto del top · espejo | 130 | 21.5 % | 37 % | -103.42 $ | -113.50 $ | -0.873 $ | -2.9 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 119 | 21.8 % | 39 % | -101.92 $ | -111.17 $ | -0.934 $ | -3.7 |
| Copia anti-scam v2 · espejo | 120 | 20.0 % | 40 % | -112.00 $ | -120.81 $ | -1.007 $ | -3.8 |
| Confluencia anti-scam v2 · plan | 2233 | 15.6 % | 32 % | -2904.27 $ | -3075.82 $ | -1.377 $ | -15.4 |
| Confluencia (3+ top) · plan | 2651 | 15.3 % | 12 % | +2216.16 $ | +1940.51 $ | +0.732 $ | +0.3 |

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
| plan actual (−30 %, mitad a 2x) | -3.24 $ · 7 % (nec. 67 %) · t -46.0 · 1172 | -1.73 $ · 18 % (nec. 58 %) · t -13.3 · 345 | -2.62 $ · 9 % (nec. 57 %) · t -19.4 · 392 | -0.98 $ · 17 % (nec. 36 %) · t -14.0 · 1548 | -1.05 $ · 20 % (nec. 47 %) · t -5.9 · 110 | -2.97 $ · 12 % (nec. 71 %) · t -16.4 · 173 | -2.54 $ · 9 % (nec. 65 %) · t -26.0 · 651 | -0.43 $ · 8 % (nec. 35 %) · t -3.6 · 53 |
| todo a +20 %, stop −30 % | -1.20 $ · 60 % (nec. 87 %) · t -16.7 · 1172 | -0.81 $ · 56 % (nec. 82 %) · t -8.5 · 345 | -0.96 $ · 62 % (nec. 85 %) · t -8.4 · 392 | -0.78 $ · 45 % (nec. 77 %) · t -21.6 · 1548 | -0.83 $ · 43 % (nec. 77 %) · t -6.9 · 110 | -0.95 $ · 65 % (nec. 87 %) · t -5.5 · 173 | -1.57 $ · 44 % (nec. 84 %) · t -16.3 · 651 | -0.41 $ · 11 % (nec. 52 %) · t -3.9 · 53 |
| todo a +30 %, stop −20 % | -1.44 $ · 47 % (nec. 77 %) · t -18.1 · 1172 | -0.87 $ · 39 % (nec. 67 %) · t -8.5 · 345 | -1.03 $ · 50 % (nec. 74 %) · t -8.1 · 392 | -0.77 $ · 29 % (nec. 59 %) · t -22.1 · 1548 | -0.75 $ · 27 % (nec. 58 %) · t -6.8 · 110 | -1.08 $ · 51 % (nec. 77 %) · t -5.7 · 173 | -1.54 $ · 37 % (nec. 75 %) · t -15.2 · 651 | -0.43 $ · 9 % (nec. 45 %) · t -3.9 · 53 |
| todo a +50 %, stop −30 % | -1.95 $ · 35 % (nec. 67 %) · t -20.9 · 1172 | -0.91 $ · 37 % (nec. 57 %) · t -6.9 · 345 | -1.31 $ · 41 % (nec. 64 %) · t -8.3 · 392 | -0.86 $ · 27 % (nec. 49 %) · t -18.3 · 1548 | -0.80 $ · 29 % (nec. 51 %) · t -4.9 · 110 | -1.45 $ · 41 % (nec. 68 %) · t -6.4 · 173 | -1.71 $ · 32 % (nec. 65 %) · t -14.7 · 651 | -0.38 $ · 9 % (nec. 31 %) · t -3.0 · 53 |
| mitad a +30 %, resto a 2x o a 0 % | -1.98 $ · 30 % (nec. 69 %) · t -24.8 · 1172 | -1.04 $ · 42 % (nec. 71 %) · t -8.9 · 345 | -1.34 $ · 38 % (nec. 65 %) · t -9.5 · 392 | -0.84 $ · 36 % (nec. 65 %) · t -19.4 · 1548 | -0.83 $ · 36 % (nec. 66 %) · t -5.6 · 110 | -1.82 $ · 31 % (nec. 74 %) · t -9.8 · 173 | -1.62 $ · 30 % (nec. 62 %) · t -14.3 · 651 | -0.39 $ · 9 % (nec. 32 %) · t -3.0 · 53 |
| salir a los 30 min (stop −30 %) | -3.73 $ · 6 % (nec. 56 %) · t -49.7 · 1172 | -1.65 $ · 15 % (nec. 42 %) · t -9.5 · 345 | -3.35 $ · 7 % (nec. 51 %) · t -21.8 · 392 | -0.74 $ · 17 % (nec. 30 %) · t -8.4 · 1548 | -0.44 $ · 26 % (nec. 39 %) · t -2.2 · 110 | -3.16 $ · 10 % (nec. 82 %) · t -17.4 · 173 | -3.37 $ · 7 % (nec. 74 %) · t -37.3 · 651 | -0.45 $ · 0 % · t -4.8 · 53 |
| mitad a 2x, resto trailing 40 % | -2.99 $ · 10 % (nec. 50 %) · t -34.5 · 1172 | -1.33 $ · 19 % (nec. 41 %) · t -8.4 · 345 | -2.31 $ · 13 % (nec. 45 %) · t -14.7 · 392 | -0.89 $ · 17 % (nec. 33 %) · t -13.3 · 1548 | -0.86 $ · 21 % (nec. 39 %) · t -4.2 · 110 | -2.92 $ · 12 % (nec. 66 %) · t -15.5 · 173 | -2.39 $ · 10 % (nec. 51 %) · t -21.5 · 651 | -0.40 $ · 8 % (nec. 28 %) · t -3.1 · 53 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
