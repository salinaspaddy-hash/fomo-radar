# Prueba en papel del radar

Actualizado: 2026-12-29 00:47 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2339** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2339 | 13.5 % | 70 % | 15.9 % | -8007.27 $ | -8076.68 $ | -3.453 $ | -62.2 |
| Alertas de explosión | 1545 | 10.9 % | 73 % | 14.5 % | -5751.79 $ | -5795.42 $ | -3.751 $ | -61.5 |
| Momentum | 761 | 17.7 % | 66 % | 18.9 % | -2237.07 $ | -2262.38 $ | -2.973 $ | -26.4 |
| Smart money | 33 | 36.4 % | 57 % | 9.1 % | -18.41 $ | -18.88 $ | -0.572 $ | -1.8 |
| Filtro ENTRAR YA | 148 | 18.2 % | 52 % | 20.9 % | -304.31 $ | -317.40 $ | -2.145 $ | -7.6 |
| Sin filtro ENTRAR YA | 2191 | 13.2 % | 72 % | 15.5 % | -7702.96 $ | -7759.28 $ | -3.541 $ | -63.6 |
| Anti-scam (todas) | 797 | 16.6 % | 57 % | 16.4 % | -1899.76 $ | -1955.10 $ | -2.453 $ | -23.1 |
| **Anti-scam desde 17/12 17:00** | 778 | 16.3 % | 57 % | 16.5 % | -1877.57 $ | -1932.03 $ | -2.483 $ | -23.2 |
| Rechazadas por anti-scam | 1542 | 11.9 % | 79 % | 15.6 % | -6107.50 $ | -6121.58 $ | -3.970 $ | -66.3 |
| **Anti-scam v2 desde 17/12 18:50** | 545 | 15.8 % | 54 % | 15.0 % | -1267.80 $ | -1304.81 $ | -2.394 $ | -18.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 1734 | 12.8 % | 76 % | 16.4 % | -6575.80 $ | -6606.11 $ | -3.810 $ | -64.6 |

Cierres: liquidez desaparecida (rug): 1631, stop -30 %: 507, TP hecho; resto al stop: 105, cierre a las 24h: 96

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), RUSHPAD (+11.57 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 312 | 12.2 % | 71 % | -1016.93 $ | -1039.60 $ | -3.332 $ | -24.2 |
| Azar + anti-scam v1 · plan | 286 | 13.3 % | 71 % | -894.32 $ | -916.11 $ | -3.203 $ | -22.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1057 | 19.5 % | 61 % | -2675.01 $ | -2712.41 $ | -2.566 $ | -23.9 |
| 20 holders + anti-scam v2 · plan | 451 | 15.7 % | 46 % | -903.94 $ | -932.62 $ | -2.068 $ | -12.5 |
| Control sin filtro · plan | 851 | 0.6 % | 34 % | -3537.49 $ | -3581.86 $ | -4.209 $ | -56.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 19 · confluencia 104

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 240 | 22.5 % | 38 % | -202.99 $ | -219.73 $ | -0.916 $ | -4.5 |
| Copia top semanal · espejo | 235 | 23.4 % | 39 % | -190.58 $ | -207.02 $ | -0.881 $ | -3.8 |
| Copia backtest+ · plan | 26 | 23.1 % | 25 % | -1.83 $ | -3.87 $ | -0.149 $ | -0.2 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 209 | 23.9 % | 44 % | -197.30 $ | -211.53 $ | -1.012 $ | -4.7 |
| Copia con 2+ traders vigilados · plan | 13 | 30.8 % | 39 % | -5.31 $ | -5.85 $ | -0.450 $ | -0.5 |
| Copia anti-scam v2 · plan | 212 | 22.6 % | 39 % | -173.77 $ | -188.08 $ | -0.887 $ | -4.5 |
| Copia anti-scam v2 · espejo | 207 | 24.2 % | 40 % | -156.22 $ | -170.35 $ | -0.823 $ | -3.5 |
| Confluencia anti-scam v2 · plan | 2992 | 15.0 % | 33 % | -4068.60 $ | -4299.96 $ | -1.437 $ | -19.5 |
| Confluencia (3+ top) · plan | 3570 | 14.9 % | 34 % | -5108.70 $ | -5381.58 $ | -1.507 $ | -22.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): nftimm (+11 %)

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
| plan actual (−30 %, mitad a 2x) | -3.01 $ · 9 % (nec. 64 %) · t -49.0 · 1723 | -1.54 $ · 19 % (nec. 53 %) · t -13.8 · 495 | -2.37 $ · 10 % (nec. 52 %) · t -19.5 · 533 | -1.04 $ · 16 % (nec. 37 %) · t -19.1 · 2252 | -0.89 $ · 23 % (nec. 45 %) · t -5.7 · 197 | -2.96 $ · 11 % (nec. 71 %) · t -20.7 · 260 | -2.30 $ · 10 % (nec. 56 %) · t -25.5 · 880 | -0.49 $ · 7 % (nec. 33 %) · t -3.9 · 68 |
| todo a +20 %, stop −30 % | -1.00 $ · 63 % (nec. 86 %) · t -17.7 · 1723 | -0.68 $ · 59 % (nec. 81 %) · t -8.9 · 495 | -0.81 $ · 65 % (nec. 85 %) · t -8.7 · 533 | -0.79 $ · 45 % (nec. 77 %) · t -26.5 · 2252 | -0.68 $ · 49 % (nec. 77 %) · t -7.1 · 197 | -1.09 $ · 60 % (nec. 87 %) · t -7.8 · 260 | -1.34 $ · 48 % (nec. 84 %) · t -16.8 · 880 | -0.50 $ · 10 % (nec. 56 %) · t -4.5 · 68 |
| todo a +30 %, stop −20 % | -1.24 $ · 49 % (nec. 76 %) · t -19.4 · 1723 | -0.71 $ · 41 % (nec. 65 %) · t -8.8 · 495 | -0.85 $ · 51 % (nec. 73 %) · t -8.2 · 533 | -0.76 $ · 30 % (nec. 59 %) · t -26.2 · 2252 | -0.70 $ · 28 % (nec. 58 %) · t -8.4 · 197 | -1.26 $ · 46 % (nec. 76 %) · t -8.2 · 260 | -1.31 $ · 41 % (nec. 74 %) · t -15.4 · 880 | -0.50 $ · 9 % (nec. 46 %) · t -4.4 · 68 |
| todo a +50 %, stop −30 % | -1.76 $ · 37 % (nec. 67 %) · t -23.0 · 1723 | -0.76 $ · 38 % (nec. 55 %) · t -7.1 · 495 | -1.18 $ · 42 % (nec. 63 %) · t -8.9 · 533 | -0.85 $ · 27 % (nec. 49 %) · t -21.9 · 2252 | -0.63 $ · 34 % (nec. 51 %) · t -4.8 · 197 | -1.60 $ · 36 % (nec. 66 %) · t -8.9 · 260 | -1.43 $ · 36 % (nec. 63 %) · t -14.4 · 880 | -0.46 $ · 9 % (nec. 32 %) · t -3.5 · 68 |
| mitad a +30 %, resto a 2x o a 0 % | -1.76 $ · 32 % (nec. 68 %) · t -26.8 · 1723 | -0.86 $ · 45 % (nec. 70 %) · t -9.1 · 495 | -1.12 $ · 41 % (nec. 65 %) · t -9.4 · 533 | -0.85 $ · 36 % (nec. 67 %) · t -24.3 · 2252 | -0.75 $ · 39 % (nec. 66 %) · t -6.5 · 197 | -1.92 $ · 29 % (nec. 74 %) · t -13.0 · 260 | -1.38 $ · 34 % (nec. 62 %) · t -14.4 · 880 | -0.45 $ · 9 % (nec. 31 %) · t -3.4 · 68 |
| salir a los 30 min (stop −30 %) | +17.12 $ · 8 % (nec. 2 %) · t +0.9 · 1723 | -1.49 $ · 16 % (nec. 42 %) · t -10.6 · 495 | +60.28 $ · 8 % (nec. 0 %) · t +1.0 · 533 | -0.82 $ · 16 % (nec. 32 %) · t -12.1 · 2252 | -0.58 $ · 25 % (nec. 46 %) · t -4.4 · 197 | -3.05 $ · 9 % (nec. 82 %) · t -20.9 · 260 | -3.10 $ · 8 % (nec. 61 %) · t -34.4 · 880 | -0.50 $ · 1 % (nec. 74 %) · t -4.9 · 68 |
| mitad a 2x, resto trailing 40 % | +3.47 $ · 12 % (nec. 6 %) · t +0.6 · 1723 | -1.20 $ · 20 % (nec. 39 %) · t -9.4 · 495 | +16.39 $ · 15 % (nec. 2 %) · t +0.9 · 533 | -0.93 $ · 16 % (nec. 33 %) · t -17.3 · 2252 | -0.79 $ · 23 % (nec. 41 %) · t -5.1 · 197 | -2.88 $ · 11 % (nec. 62 %) · t -18.7 · 260 | -2.08 $ · 11 % (nec. 43 %) · t -18.7 · 880 | -0.44 $ · 7 % (nec. 25 %) · t -3.1 · 68 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
