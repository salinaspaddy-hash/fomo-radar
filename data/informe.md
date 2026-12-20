# Prueba en papel del radar

Actualizado: 2026-12-20 02:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **583** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 583 | 8.6 % | 72 % | 9.1 % | -2194.89 $ | -2213.05 $ | -3.796 $ | -40.7 |
| Alertas de explosión | 387 | 7.2 % | 73 % | 8.5 % | -1562.24 $ | -1572.01 $ | -4.062 $ | -38.3 |
| Momentum | 187 | 10.7 % | 68 % | 10.7 % | -620.69 $ | -628.87 $ | -3.363 $ | -18.6 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 41 | 7.3 % | 74 % | 7.3 % | -131.76 $ | -134.83 $ | -3.288 $ | -10.8 |
| Sin filtro ENTRAR YA | 542 | 8.7 % | 72 % | 9.2 % | -2063.13 $ | -2078.22 $ | -3.834 $ | -39.3 |
| Anti-scam (todas) | 263 | 12.2 % | 65 % | 11.4 % | -773.34 $ | -788.96 $ | -3.000 $ | -19.4 |
| **Anti-scam desde 17/12 17:00** | 244 | 11.1 % | 67 % | 11.1 % | -751.14 $ | -765.89 $ | -3.139 $ | -20.7 |
| Rechazadas por anti-scam | 320 | 5.6 % | 80 % | 7.2 % | -1421.55 $ | -1424.09 $ | -4.450 $ | -44.8 |
| **Anti-scam v2 desde 17/12 18:50** | 162 | 11.7 % | 70 % | 10.5 % | -504.86 $ | -515.15 $ | -3.180 $ | -17.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 361 | 6.4 % | 75 % | 8.6 % | -1526.35 $ | -1532.14 $ | -4.244 $ | -40.7 |

Cierres: liquidez desaparecida (rug): 383, stop -30 %: 156, cierre a las 24h: 25, TP hecho; resto al stop: 19

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts), MISANTHROPIC (+4.52 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 50 | 22.0 % | 70 % | -127.59 $ | -131.58 $ | -2.632 $ | -6.5 |
| Azar + anti-scam v1 · plan | 42 | 26.2 % | 68 % | -86.79 $ | -90.53 $ | -2.155 $ | -4.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 159 | 20.1 % | 67 % | -465.76 $ | -469.98 $ | -2.956 $ | -9.8 |
| 20 holders + anti-scam v2 · plan | 61 | 16.4 % | 58 % | -161.67 $ | -165.27 $ | -2.709 $ | -6.2 |
| Control sin filtro · plan | 32 | 0.0 % | – | -115.11 $ | -117.17 $ | -3.661 $ | -9.2 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 11 · confluencia 107

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 18 | 11.1 % | 84 % | -28.69 $ | -29.85 $ | -1.658 $ | -4.6 |
| Copia top semanal · espejo | 16 | 31.2 % | 66 % | -13.48 $ | -14.34 $ | -0.897 $ | -1.8 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 14 | 35.7 % | 69 % | -12.43 $ | -13.06 $ | -0.933 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 15 | 6.7 % | 86 % | -28.37 $ | -29.27 $ | -1.952 $ | -5.1 |
| Copia anti-scam v2 · espejo | 13 | 30.8 % | 66 % | -13.15 $ | -13.77 $ | -1.059 $ | -1.8 |
| Confluencia anti-scam v2 · plan | 605 | 11.9 % | 33 % | -1002.27 $ | -1049.80 $ | -1.735 $ | -10.6 |
| Confluencia (3+ top) · plan | 705 | 11.9 % | 32 % | -1184.24 $ | -1239.29 $ | -1.758 $ | -11.1 |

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
| plan actual (−30 %, mitad a 2x) | -4.19 $ · 2 % (nec. 79 %) · t -30.1 · 168 | -3.00 $ · 8 % (nec. 74 %) · t -7.4 · 26 | -3.63 $ · 2 % (nec. 76 %) · t -12.4 · 51 | -2.29 $ · 6 % (nec. 51 %) · t -6.6 · 31 | +0.27 $ · 100 % · t – · 1 | -4.13 $ · 10 % (nec. 82 %) · t -8.6 · 20 | -3.45 $ · 1 % (nec. 73 %) · t -13.7 · 85 | – |
| todo a +20 %, stop −30 % | -1.55 $ · 58 % (nec. 88 %) · t -7.4 · 168 | -2.07 $ · 35 % (nec. 87 %) · t -4.5 · 26 | -1.35 $ · 59 % (nec. 87 %) · t -3.7 · 51 | -1.60 $ · 42 % (nec. 85 %) · t -4.0 · 31 | +0.53 $ · 100 % · t – · 1 | -1.15 $ · 70 % (nec. 90 %) · t -1.9 · 20 | -2.29 $ · 47 % (nec. 88 %) · t -7.3 · 85 | – |
| todo a +30 %, stop −20 % | -2.20 $ · 39 % (nec. 79 %) · t -9.8 · 168 | -2.56 $ · 8 % (nec. 74 %) · t -6.4 · 26 | -1.69 $ · 43 % (nec. 77 %) · t -4.3 · 51 | -1.54 $ · 29 % (nec. 72 %) · t -3.9 · 31 | +1.00 $ · 100 % · t – · 1 | -1.56 $ · 55 % (nec. 82 %) · t -2.3 · 20 | -2.30 $ · 41 % (nec. 80 %) · t -6.9 · 85 | – |
| todo a +50 %, stop −30 % | -2.77 $ · 29 % (nec. 69 %) · t -11.2 · 168 | -2.57 $ · 15 % (nec. 64 %) · t -5.3 · 26 | -1.99 $ · 37 % (nec. 68 %) · t -4.3 · 51 | -1.95 $ · 16 % (nec. 58 %) · t -4.9 · 31 | +0.27 $ · 100 % · t – · 1 | -2.94 $ · 30 % (nec. 75 %) · t -4.1 · 20 | -2.12 $ · 40 % (nec. 70 %) · t -5.5 · 85 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.90 $ · 18 % (nec. 69 %) · t -14.3 · 168 | -2.57 $ · 19 % (nec. 75 %) · t -5.4 · 26 | -2.20 $ · 25 % (nec. 63 %) · t -5.3 · 51 | -1.88 $ · 29 % (nec. 82 %) · t -4.9 · 31 | +0.56 $ · 100 % · t – · 1 | -2.75 $ · 15 % (nec. 69 %) · t -5.2 · 20 | -2.13 $ · 34 % (nec. 65 %) · t -5.6 · 85 | – |
| salir a los 30 min (stop −30 %) | -4.77 $ · 0 % · t -60.4 · 168 | -3.64 $ · 0 % · t -11.1 · 26 | -4.67 $ · 0 % · t -29.5 · 51 | -2.06 $ · 10 % (nec. 54 %) · t -5.4 · 31 | -0.26 $ · 0 % · t – · 1 | -4.40 $ · 0 % · t -10.9 · 20 | -4.96 $ · 0 % · t -57.3 · 85 | – |
| mitad a 2x, resto trailing 40 % | -4.02 $ · 5 % (nec. 57 %) · t -22.8 · 168 | -2.73 $ · 12 % (nec. 54 %) · t -5.4 · 26 | -3.37 $ · 8 % (nec. 54 %) · t -9.0 · 51 | -2.27 $ · 6 % (nec. 49 %) · t -6.4 · 31 | +0.27 $ · 100 % · t – · 1 | -4.13 $ · 10 % (nec. 82 %) · t -8.6 · 20 | -3.33 $ · 4 % (nec. 49 %) · t -11.8 · 85 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
