# Prueba en papel del radar

Actualizado: 2026-12-22 13:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1110** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1110 | 10.9 % | 70 % | 12.8 % | -4018.61 $ | -4050.96 $ | -3.650 $ | -48.3 |
| Alertas de explosión | 734 | 8.3 % | 73 % | 11.2 % | -2898.41 $ | -2916.88 $ | -3.974 $ | -48.8 |
| Momentum | 364 | 15.7 % | 66 % | 16.5 % | -1103.96 $ | -1117.64 $ | -3.070 $ | -19.8 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 66 | 16.7 % | 47 % | 18.2 % | -145.29 $ | -150.86 $ | -2.286 $ | -4.5 |
| Sin filtro ENTRAR YA | 1044 | 10.5 % | 73 % | 12.5 % | -3873.32 $ | -3900.11 $ | -3.736 $ | -51.2 |
| Anti-scam (todas) | 417 | 14.1 % | 60 % | 13.4 % | -1139.13 $ | -1165.52 $ | -2.795 $ | -19.9 |
| **Anti-scam desde 17/12 17:00** | 398 | 13.6 % | 61 % | 13.3 % | -1116.93 $ | -1142.46 $ | -2.870 $ | -20.3 |
| Rechazadas por anti-scam | 693 | 8.9 % | 78 % | 12.4 % | -2879.48 $ | -2885.44 $ | -4.164 $ | -51.6 |
| **Anti-scam v2 desde 17/12 18:50** | 280 | 13.6 % | 60 % | 12.5 % | -772.95 $ | -791.07 $ | -2.825 $ | -16.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 770 | 9.7 % | 76 % | 13.2 % | -3081.98 $ | -3094.14 $ | -4.018 $ | -49.6 |

Cierres: liquidez desaparecida (rug): 779, stop -30 %: 249, cierre a las 24h: 43, TP hecho; resto al stop: 39

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 123 | 15.4 % | 69 % | -380.26 $ | -389.28 $ | -3.165 $ | -12.9 |
| Azar + anti-scam v1 · plan | 107 | 17.8 % | 68 % | -303.69 $ | -312.22 $ | -2.918 $ | -10.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 470 | 18.5 % | 66 % | -1353.57 $ | -1367.45 $ | -2.909 $ | -18.8 |
| 20 holders + anti-scam v2 · plan | 185 | 17.8 % | 54 % | -418.48 $ | -429.22 $ | -2.320 $ | -9.2 |
| Control sin filtro · plan | 252 | 0.0 % | – | -1019.93 $ | -1034.00 $ | -4.103 $ | -33.3 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 33 · confluencia 105

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 78 | 14.1 % | 51 % | -119.23 $ | -124.84 $ | -1.601 $ | -6.5 |
| Copia top semanal · espejo | 90 | 24.4 % | 36 % | -50.39 $ | -57.67 $ | -0.641 $ | -1.7 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 88 | 25.0 % | 37 % | -49.34 $ | -56.38 $ | -0.641 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 1 | 100.0 % | – | +1.56 $ | +1.41 $ | +1.410 $ | – |
| Copia anti-scam v2 · plan | 68 | 11.8 % | 44 % | -105.84 $ | -110.47 $ | -1.624 $ | -5.9 |
| Copia anti-scam v2 · espejo | 80 | 22.5 % | 38 % | -57.04 $ | -63.08 $ | -0.788 $ | -2.4 |
| Confluencia anti-scam v2 · plan | 1242 | 14.9 % | 32 % | -1687.75 $ | -1785.46 $ | -1.438 $ | -11.4 |
| Confluencia (3+ top) · plan | 1448 | 14.3 % | 32 % | -2086.45 $ | -2199.71 $ | -1.519 $ | -13.1 |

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
| plan actual (−30 %, mitad a 2x) | -3.43 $ · 6 % (nec. 65 %) · t -34.5 · 616 | -1.71 $ · 20 % (nec. 56 %) · t -7.1 · 152 | -2.72 $ · 8 % (nec. 53 %) · t -13.3 · 204 | -1.00 $ · 17 % (nec. 34 %) · t -8.0 · 602 | -1.18 $ · 18 % (nec. 46 %) · t -3.4 · 34 | -3.18 $ · 9 % (nec. 69 %) · t -12.6 · 90 | -2.82 $ · 8 % (nec. 72 %) · t -21.4 · 336 | -0.55 $ · 7 % (nec. 39 %) · t -2.6 · 27 |
| todo a +20 %, stop −30 % | -1.36 $ · 59 % (nec. 87 %) · t -13.1 · 616 | -0.80 $ · 58 % (nec. 83 %) · t -5.3 · 152 | -0.88 $ · 65 % (nec. 86 %) · t -5.6 · 204 | -0.82 $ · 47 % (nec. 78 %) · t -13.2 · 602 | -0.84 $ · 44 % (nec. 77 %) · t -3.4 · 34 | -1.02 $ · 64 % (nec. 88 %) · t -4.2 · 90 | -1.63 $ · 47 % (nec. 86 %) · t -11.8 · 336 | -0.60 $ · 7 % (nec. 66 %) · t -3.1 · 27 |
| todo a +30 %, stop −20 % | -1.64 $ · 46 % (nec. 78 %) · t -14.4 · 616 | -0.92 $ · 41 % (nec. 69 %) · t -5.6 · 152 | -0.96 $ · 52 % (nec. 74 %) · t -5.5 · 204 | -0.84 $ · 29 % (nec. 61 %) · t -14.0 · 602 | -0.67 $ · 32 % (nec. 59 %) · t -2.8 · 34 | -1.15 $ · 52 % (nec. 78 %) · t -4.2 · 90 | -1.63 $ · 39 % (nec. 76 %) · t -11.2 · 336 | -0.56 $ · 7 % (nec. 53 %) · t -2.9 · 27 |
| todo a +50 %, stop −30 % | -2.06 $ · 36 % (nec. 68 %) · t -15.7 · 616 | -0.95 $ · 38 % (nec. 58 %) · t -4.6 · 152 | -1.17 $ · 45 % (nec. 65 %) · t -5.3 · 204 | -0.96 $ · 26 % (nec. 51 %) · t -12.3 · 602 | -0.70 $ · 35 % (nec. 55 %) · t -2.2 · 34 | -1.75 $ · 38 % (nec. 69 %) · t -5.5 · 90 | -1.88 $ · 33 % (nec. 67 %) · t -11.3 · 336 | -0.55 $ · 7 % (nec. 39 %) · t -2.6 · 27 |
| mitad a +30 %, resto a 2x o a 0 % | -2.19 $ · 28 % (nec. 70 %) · t -19.5 · 616 | -1.12 $ · 42 % (nec. 73 %) · t -6.1 · 152 | -1.34 $ · 38 % (nec. 66 %) · t -6.8 · 204 | -0.91 $ · 37 % (nec. 67 %) · t -12.4 · 602 | -0.91 $ · 44 % (nec. 83 %) · t -3.7 · 34 | -2.00 $ · 28 % (nec. 73 %) · t -7.8 · 90 | -1.76 $ · 31 % (nec. 65 %) · t -11.1 · 336 | -0.52 $ · 7 % (nec. 32 %) · t -2.3 · 27 |
| salir a los 30 min (stop −30 %) | -3.96 $ · 5 % (nec. 52 %) · t -36.5 · 616 | -1.57 $ · 16 % (nec. 38 %) · t -4.9 · 152 | -3.45 $ · 6 % (nec. 42 %) · t -13.9 · 204 | -0.72 $ · 18 % (nec. 29 %) · t -4.1 · 602 | -0.59 $ · 26 % (nec. 64 %) · t -2.9 · 34 | -3.53 $ · 6 % (nec. 83 %) · t -15.0 · 90 | -3.66 $ · 5 % (nec. 79 %) · t -31.4 · 336 | -0.52 $ · 0 % · t -2.9 · 27 |
| mitad a 2x, resto trailing 40 % | -3.17 $ · 9 % (nec. 48 %) · t -25.6 · 616 | -1.26 $ · 21 % (nec. 40 %) · t -4.7 · 152 | -2.42 $ · 11 % (nec. 42 %) · t -10.7 · 204 | -0.90 $ · 17 % (nec. 31 %) · t -7.2 · 602 | -1.29 $ · 18 % (nec. 53 %) · t -4.5 · 34 | -3.23 $ · 9 % (nec. 75 %) · t -13.6 · 90 | -2.67 $ · 10 % (nec. 55 %) · t -17.5 · 336 | -0.53 $ · 7 % (nec. 34 %) · t -2.4 · 27 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
