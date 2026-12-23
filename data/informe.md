# Prueba en papel del radar

Actualizado: 2026-12-23 12:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1290** · abiertas: **23**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1290 | 11.0 % | 70 % | 13.0 % | -4638.91 $ | -4677.23 $ | -3.626 $ | -51.9 |
| Alertas de explosión | 847 | 9.0 % | 72 % | 11.9 % | -3279.86 $ | -3302.81 $ | -3.899 $ | -50.0 |
| Momentum | 431 | 14.6 % | 67 % | 15.5 % | -1342.81 $ | -1357.97 $ | -3.151 $ | -22.9 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 81 | 18.5 % | 49 % | 19.8 % | -163.89 $ | -171.03 $ | -2.112 $ | -4.9 |
| Sin filtro ENTRAR YA | 1209 | 10.5 % | 73 % | 12.6 % | -4475.02 $ | -4506.20 $ | -3.727 $ | -55.0 |
| Anti-scam (todas) | 486 | 14.2 % | 60 % | 13.8 % | -1297.53 $ | -1328.94 $ | -2.734 $ | -21.3 |
| **Anti-scam desde 17/12 17:00** | 467 | 13.7 % | 60 % | 13.7 % | -1275.33 $ | -1305.87 $ | -2.796 $ | -21.6 |
| Rechazadas por anti-scam | 804 | 9.1 % | 79 % | 12.6 % | -3341.38 $ | -3348.29 $ | -4.165 $ | -55.8 |
| **Anti-scam v2 desde 17/12 18:50** | 327 | 14.1 % | 59 % | 13.1 % | -857.22 $ | -878.88 $ | -2.688 $ | -16.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 903 | 9.7 % | 76 % | 13.3 % | -3618.01 $ | -3632.60 $ | -4.023 $ | -54.3 |

Cierres: liquidez desaparecida (rug): 897, stop -30 %: 293, TP hecho; resto al stop: 51, cierre a las 24h: 49

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 156 | 14.7 % | 68 % | -479.88 $ | -491.28 $ | -3.149 $ | -14.7 |
| Azar + anti-scam v1 · plan | 139 | 16.5 % | 68 % | -398.21 $ | -409.11 $ | -2.943 $ | -12.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 596 | 18.1 % | 64 % | -1669.43 $ | -1687.44 $ | -2.831 $ | -20.6 |
| 20 holders + anti-scam v2 · plan | 241 | 16.6 % | 50 % | -518.19 $ | -531.88 $ | -2.207 $ | -10.0 |
| Control sin filtro · plan | 343 | 0.3 % | 97 % | -1413.64 $ | -1432.87 $ | -4.177 $ | -40.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 113

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 104 | 25.0 % | 36 % | -56.58 $ | -65.14 $ | -0.626 $ | -1.8 |
| Copia top semanal · espejo | 103 | 21.4 % | 37 % | -77.15 $ | -85.44 $ | -0.830 $ | -2.5 |
| Copia backtest+ · plan | 3 | 0.0 % | – | -3.20 $ | -3.54 $ | -1.179 $ | -2.1 |
| Copia backtest+ · espejo | 3 | 0.0 % | – | -1.18 $ | -1.55 $ | -0.515 $ | -2.4 |
| Copia resto del top · espejo | 100 | 22.0 % | 38 % | -75.97 $ | -83.90 $ | -0.839 $ | -2.5 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 91 | 24.2 % | 37 % | -57.89 $ | -64.89 $ | -0.713 $ | -2.3 |
| Copia anti-scam v2 · espejo | 91 | 19.8 % | 39 % | -81.47 $ | -88.30 $ | -0.970 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 1552 | 15.5 % | 33 % | -2127.09 $ | -2246.38 $ | -1.447 $ | -13.5 |
| Confluencia (3+ top) · plan | 1821 | 14.8 % | 33 % | -2650.55 $ | -2789.37 $ | -1.532 $ | -15.6 |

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
| plan actual (−30 %, mitad a 2x) | -3.42 $ · 6 % (nec. 66 %) · t -39.2 · 755 | -1.81 $ · 18 % (nec. 57 %) · t -9.6 · 205 | -2.73 $ · 8 % (nec. 56 %) · t -15.7 · 255 | -1.00 $ · 17 % (nec. 36 %) · t -10.1 · 831 | -0.99 $ · 20 % (nec. 44 %) · t -4.5 · 84 | -3.07 $ · 11 % (nec. 69 %) · t -13.3 · 116 | -2.70 $ · 8 % (nec. 66 %) · t -23.3 · 458 | -0.53 $ · 6 % (nec. 38 %) · t -3.1 · 34 |
| todo a +20 %, stop −30 % | -1.37 $ · 58 % (nec. 87 %) · t -14.8 · 755 | -0.88 $ · 55 % (nec. 83 %) · t -6.8 · 205 | -0.96 $ · 62 % (nec. 85 %) · t -6.8 · 255 | -0.77 $ · 48 % (nec. 78 %) · t -15.1 · 831 | -0.74 $ · 46 % (nec. 77 %) · t -5.2 · 84 | -0.97 $ · 66 % (nec. 88 %) · t -4.6 · 116 | -1.65 $ · 44 % (nec. 85 %) · t -14.2 · 458 | -0.51 $ · 9 % (nec. 60 %) · t -3.3 · 34 |
| todo a +30 %, stop −20 % | -1.62 $ · 45 % (nec. 78 %) · t -15.8 · 755 | -0.92 $ · 40 % (nec. 68 %) · t -6.6 · 205 | -1.01 $ · 50 % (nec. 74 %) · t -6.4 · 255 | -0.80 $ · 29 % (nec. 60 %) · t -16.4 · 831 | -0.69 $ · 30 % (nec. 58 %) · t -5.3 · 84 | -1.07 $ · 54 % (nec. 78 %) · t -4.5 · 116 | -1.63 $ · 37 % (nec. 75 %) · t -13.3 · 458 | -0.54 $ · 6 % (nec. 51 %) · t -3.4 · 34 |
| todo a +50 %, stop −30 % | -2.10 $ · 34 % (nec. 68 %) · t -17.9 · 755 | -0.99 $ · 36 % (nec. 58 %) · t -5.6 · 205 | -1.27 $ · 42 % (nec. 64 %) · t -6.5 · 255 | -0.88 $ · 27 % (nec. 50 %) · t -13.4 · 831 | -0.78 $ · 30 % (nec. 52 %) · t -4.2 · 84 | -1.49 $ · 42 % (nec. 69 %) · t -5.2 · 116 | -1.81 $ · 32 % (nec. 65 %) · t -12.9 · 458 | -0.53 $ · 6 % (nec. 37 %) · t -3.1 · 34 |
| mitad a +30 %, resto a 2x o a 0 % | -2.18 $ · 28 % (nec. 70 %) · t -21.7 · 755 | -1.16 $ · 40 % (nec. 73 %) · t -7.5 · 205 | -1.39 $ · 36 % (nec. 65 %) · t -8.1 · 255 | -0.85 $ · 37 % (nec. 66 %) · t -13.9 · 831 | -0.80 $ · 39 % (nec. 70 %) · t -4.8 · 84 | -1.86 $ · 30 % (nec. 72 %) · t -8.0 · 116 | -1.74 $ · 29 % (nec. 63 %) · t -12.8 · 458 | -0.51 $ · 6 % (nec. 31 %) · t -2.8 · 34 |
| salir a los 30 min (stop −30 %) | -3.89 $ · 5 % (nec. 54 %) · t -40.9 · 755 | -1.64 $ · 15 % (nec. 40 %) · t -6.5 · 205 | -3.36 $ · 6 % (nec. 44 %) · t -16.0 · 255 | -0.74 $ · 17 % (nec. 30 %) · t -5.5 · 831 | -0.56 $ · 27 % (nec. 49 %) · t -3.2 · 84 | -3.48 $ · 8 % (nec. 83 %) · t -16.4 · 116 | -3.48 $ · 6 % (nec. 71 %) · t -32.6 · 458 | -0.50 $ · 0 % · t -3.4 · 34 |
| mitad a 2x, resto trailing 40 % | -3.18 $ · 8 % (nec. 49 %) · t -29.6 · 755 | -1.41 $ · 19 % (nec. 40 %) · t -6.5 · 205 | -2.47 $ · 11 % (nec. 44 %) · t -12.7 · 255 | -0.90 $ · 17 % (nec. 32 %) · t -9.1 · 831 | -0.95 $ · 20 % (nec. 42 %) · t -4.4 · 84 | -3.08 $ · 11 % (nec. 70 %) · t -13.7 · 116 | -2.53 $ · 9 % (nec. 50 %) · t -18.9 · 458 | -0.52 $ · 6 % (nec. 32 %) · t -2.9 · 34 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
