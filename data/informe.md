# Prueba en papel del radar

Actualizado: 2026-12-23 16:20 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1317** · abiertas: **26**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1317 | 11.2 % | 71 % | 13.2 % | -4711.69 $ | -4750.81 $ | -3.607 $ | -52.0 |
| Alertas de explosión | 860 | 9.0 % | 73 % | 12.0 % | -3326.20 $ | -3349.65 $ | -3.895 $ | -50.4 |
| Momentum | 444 | 15.1 % | 67 % | 16.0 % | -1370.08 $ | -1385.54 $ | -3.121 $ | -22.9 |
| Smart money | 13 | 30.8 % | 72 % | 0.0 % | -15.41 $ | -15.62 $ | -1.201 $ | -2.4 |
| Filtro ENTRAR YA | 83 | 18.1 % | 49 % | 19.3 % | -169.11 $ | -176.44 $ | -2.126 $ | -5.0 |
| Sin filtro ENTRAR YA | 1234 | 10.8 % | 73 % | 12.8 % | -4542.58 $ | -4574.36 $ | -3.707 $ | -54.9 |
| Anti-scam (todas) | 497 | 14.5 % | 60 % | 13.9 % | -1309.99 $ | -1342.13 $ | -2.700 $ | -21.2 |
| **Anti-scam desde 17/12 17:00** | 478 | 14.0 % | 60 % | 13.8 % | -1287.79 $ | -1319.06 $ | -2.760 $ | -21.5 |
| Rechazadas por anti-scam | 820 | 9.3 % | 80 % | 12.8 % | -3401.70 $ | -3408.68 $ | -4.157 $ | -56.1 |
| **Anti-scam v2 desde 17/12 18:50** | 337 | 14.5 % | 59 % | 13.4 % | -867.99 $ | -890.26 $ | -2.642 $ | -16.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 920 | 9.9 % | 77 % | 13.5 % | -3680.03 $ | -3694.79 $ | -4.016 $ | -54.7 |

Cierres: liquidez desaparecida (rug): 914, stop -30 %: 301, TP hecho; resto al stop: 52, cierre a las 24h: 50

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 157 | 14.6 % | 68 % | -483.91 $ | -495.39 $ | -3.155 $ | -14.8 |
| Azar + anti-scam v1 · plan | 140 | 16.4 % | 68 % | -402.25 $ | -413.22 $ | -2.952 $ | -12.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 610 | 18.7 % | 64 % | -1690.05 $ | -1708.23 $ | -2.800 $ | -20.5 |
| 20 holders + anti-scam v2 · plan | 246 | 16.7 % | 50 % | -526.65 $ | -540.51 $ | -2.197 $ | -10.1 |
| Control sin filtro · plan | 359 | 0.3 % | 97 % | -1476.54 $ | -1496.76 $ | -4.169 $ | -41.4 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 135

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 105 | 24.8 % | 36 % | -58.37 $ | -67.03 $ | -0.638 $ | -1.9 |
| Copia top semanal · espejo | 103 | 21.4 % | 37 % | -77.15 $ | -85.44 $ | -0.830 $ | -2.5 |
| Copia backtest+ · plan | 3 | 0.0 % | – | -3.20 $ | -3.54 $ | -1.179 $ | -2.1 |
| Copia backtest+ · espejo | 3 | 0.0 % | – | -1.18 $ | -1.55 $ | -0.515 $ | -2.4 |
| Copia resto del top · espejo | 100 | 22.0 % | 38 % | -75.97 $ | -83.90 $ | -0.839 $ | -2.5 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 92 | 23.9 % | 37 % | -59.67 $ | -66.78 $ | -0.726 $ | -2.3 |
| Copia anti-scam v2 · espejo | 91 | 19.8 % | 39 % | -81.47 $ | -88.30 $ | -0.970 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 1577 | 15.7 % | 33 % | -2137.67 $ | -2258.12 $ | -1.432 $ | -13.5 |
| Confluencia (3+ top) · plan | 1853 | 15.2 % | 34 % | -2647.11 $ | -2787.59 $ | -1.504 $ | -15.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 6. Con backtest positivo (copia a 60 s, 7 días): TermiApes (+36 %)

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
| plan actual (−30 %, mitad a 2x) | -3.38 $ · 6 % (nec. 67 %) · t -38.9 · 777 | -1.76 $ · 19 % (nec. 58 %) · t -9.5 · 212 | -2.69 $ · 8 % (nec. 56 %) · t -15.8 · 265 | -0.98 $ · 18 % (nec. 36 %) · t -10.2 · 858 | -0.99 $ · 20 % (nec. 44 %) · t -4.5 · 84 | -3.01 $ · 12 % (nec. 69 %) · t -13.2 · 119 | -2.67 $ · 8 % (nec. 66 %) · t -23.5 · 472 | -0.53 $ · 6 % (nec. 37 %) · t -3.3 · 36 |
| todo a +20 %, stop −30 % | -1.35 $ · 59 % (nec. 87 %) · t -14.8 · 777 | -0.86 $ · 55 % (nec. 82 %) · t -6.8 · 212 | -0.92 $ · 63 % (nec. 85 %) · t -6.7 · 265 | -0.76 $ · 48 % (nec. 78 %) · t -15.2 · 858 | -0.74 $ · 46 % (nec. 77 %) · t -5.2 · 84 | -0.96 $ · 66 % (nec. 88 %) · t -4.6 · 119 | -1.62 $ · 45 % (nec. 85 %) · t -14.2 · 472 | -0.50 $ · 8 % (nec. 59 %) · t -3.4 · 36 |
| todo a +30 %, stop −20 % | -1.58 $ · 46 % (nec. 78 %) · t -15.7 · 777 | -0.88 $ · 41 % (nec. 68 %) · t -6.4 · 212 | -0.97 $ · 51 % (nec. 74 %) · t -6.3 · 265 | -0.80 $ · 29 % (nec. 60 %) · t -16.6 · 858 | -0.69 $ · 30 % (nec. 58 %) · t -5.3 · 84 | -1.04 $ · 55 % (nec. 78 %) · t -4.4 · 119 | -1.59 $ · 38 % (nec. 75 %) · t -13.2 · 472 | -0.53 $ · 6 % (nec. 50 %) · t -3.6 · 36 |
| todo a +50 %, stop −30 % | -2.06 $ · 35 % (nec. 67 %) · t -17.8 · 777 | -0.96 $ · 37 % (nec. 58 %) · t -5.5 · 212 | -1.25 $ · 43 % (nec. 64 %) · t -6.5 · 265 | -0.87 $ · 28 % (nec. 50 %) · t -13.4 · 858 | -0.78 $ · 30 % (nec. 52 %) · t -4.2 · 84 | -1.44 $ · 43 % (nec. 68 %) · t -5.1 · 119 | -1.77 $ · 33 % (nec. 65 %) · t -12.8 · 472 | -0.52 $ · 6 % (nec. 37 %) · t -3.2 · 36 |
| mitad a +30 %, resto a 2x o a 0 % | -2.12 $ · 29 % (nec. 70 %) · t -21.3 · 777 | -1.09 $ · 42 % (nec. 72 %) · t -7.1 · 212 | -1.34 $ · 37 % (nec. 65 %) · t -7.9 · 265 | -0.83 $ · 38 % (nec. 66 %) · t -13.8 · 858 | -0.80 $ · 39 % (nec. 70 %) · t -4.8 · 84 | -1.80 $ · 31 % (nec. 71 %) · t -7.8 · 119 | -1.69 $ · 30 % (nec. 63 %) · t -12.7 · 472 | -0.50 $ · 6 % (nec. 30 %) · t -2.9 · 36 |
| salir a los 30 min (stop −30 %) | -3.87 $ · 5 % (nec. 54 %) · t -41.2 · 777 | -1.63 $ · 15 % (nec. 40 %) · t -6.6 · 212 | -3.38 $ · 6 % (nec. 44 %) · t -16.6 · 265 | -0.74 $ · 17 % (nec. 30 %) · t -5.6 · 858 | -0.56 $ · 27 % (nec. 49 %) · t -3.2 · 84 | -3.41 $ · 8 % (nec. 82 %) · t -16.3 · 119 | -3.48 $ · 6 % (nec. 72 %) · t -33.1 · 472 | -0.49 $ · 0 % · t -3.5 · 36 |
| mitad a 2x, resto trailing 40 % | -3.11 $ · 9 % (nec. 48 %) · t -28.7 · 777 | -1.34 $ · 20 % (nec. 41 %) · t -6.2 · 212 | -2.38 $ · 12 % (nec. 43 %) · t -12.1 · 265 | -0.88 $ · 18 % (nec. 33 %) · t -9.1 · 858 | -0.95 $ · 20 % (nec. 42 %) · t -4.4 · 84 | -2.99 $ · 12 % (nec. 67 %) · t -13.1 · 119 | -2.50 $ · 9 % (nec. 50 %) · t -19.0 · 472 | -0.51 $ · 6 % (nec. 32 %) · t -3.0 · 36 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
