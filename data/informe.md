# Prueba en papel del radar

Actualizado: 2026-12-24 19:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1563** · abiertas: **18**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1563 | 12.2 % | 71 % | 13.9 % | -5519.37 $ | -5566.01 $ | -3.561 $ | -55.2 |
| Alertas de explosión | 1013 | 9.4 % | 73 % | 12.4 % | -3891.87 $ | -3920.27 $ | -3.870 $ | -54.1 |
| Momentum | 529 | 16.3 % | 67 % | 17.0 % | -1609.41 $ | -1627.30 $ | -3.076 $ | -24.2 |
| Smart money | 21 | 42.9 % | 74 % | 4.8 % | -18.09 $ | -18.43 $ | -0.878 $ | -2.4 |
| Filtro ENTRAR YA | 99 | 18.2 % | 52 % | 20.2 % | -209.55 $ | -218.20 $ | -2.204 $ | -6.0 |
| Sin filtro ENTRAR YA | 1464 | 11.7 % | 73 % | 13.5 % | -5309.82 $ | -5347.81 $ | -3.653 $ | -57.5 |
| Anti-scam (todas) | 582 | 15.8 % | 60 % | 15.1 % | -1497.30 $ | -1535.33 $ | -2.638 $ | -22.3 |
| **Anti-scam desde 17/12 17:00** | 563 | 15.5 % | 61 % | 15.1 % | -1475.10 $ | -1512.26 $ | -2.686 $ | -22.6 |
| Rechazadas por anti-scam | 981 | 10.0 % | 79 % | 13.1 % | -4022.07 $ | -4030.68 $ | -4.109 $ | -59.0 |
| **Anti-scam v2 desde 17/12 18:50** | 398 | 15.6 % | 61 % | 14.3 % | -1010.89 $ | -1036.84 $ | -2.605 $ | -18.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 1105 | 10.9 % | 76 % | 14.0 % | -4344.80 $ | -4363.41 $ | -3.949 $ | -56.5 |

Cierres: liquidez desaparecida (rug): 1080, stop -30 %: 357, TP hecho; resto al stop: 65, cierre a las 24h: 61

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 184 | 14.1 % | 69 % | -567.98 $ | -581.48 $ | -3.160 $ | -16.6 |
| Azar + anti-scam v1 · plan | 166 | 15.7 % | 69 % | -481.21 $ | -494.21 $ | -2.977 $ | -14.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 722 | 18.7 % | 64 % | -1951.61 $ | -1975.04 $ | -2.736 $ | -22.2 |
| 20 holders + anti-scam v2 · plan | 297 | 16.8 % | 50 % | -603.61 $ | -621.79 $ | -2.094 $ | -10.7 |
| Control sin filtro · plan | 457 | 0.7 % | 31 % | -1823.87 $ | -1849.52 $ | -4.047 $ | -36.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 146

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 127 | 24.4 % | 38 % | -86.93 $ | -97.47 $ | -0.767 $ | -2.6 |
| Copia top semanal · espejo | 121 | 20.7 % | 39 % | -106.57 $ | -116.42 $ | -0.962 $ | -3.3 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 5 | 0.0 % | – | -4.64 $ | -5.22 $ | -1.044 $ | -1.8 |
| Copia resto del top · espejo | 116 | 21.6 % | 40 % | -101.93 $ | -111.20 $ | -0.959 $ | -3.1 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 111 | 23.4 % | 38 % | -83.83 $ | -92.49 $ | -0.833 $ | -3.1 |
| Copia anti-scam v2 · espejo | 106 | 19.8 % | 41 % | -102.68 $ | -110.79 $ | -1.045 $ | -3.9 |
| Confluencia anti-scam v2 · plan | 1966 | 15.3 % | 33 % | -2684.54 $ | -2833.04 $ | -1.441 $ | -15.3 |
| Confluencia (3+ top) · plan | 2319 | 14.8 % | 33 % | -3343.54 $ | -3517.11 $ | -1.517 $ | -17.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 15. Con backtest positivo (copia a 60 s, 7 días): Crypton_on_x (+5 %), Js2112 (+11 %), TermiApes (+10 %)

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
| plan actual (−30 %, mitad a 2x) | -3.29 $ · 7 % (nec. 68 %) · t -42.9 · 980 | -1.79 $ · 17 % (nec. 59 %) · t -12.1 · 281 | -2.58 $ · 9 % (nec. 56 %) · t -17.3 · 332 | -0.98 $ · 17 % (nec. 36 %) · t -12.5 · 1200 | -1.03 $ · 19 % (nec. 44 %) · t -5.0 · 90 | -2.96 $ · 12 % (nec. 70 %) · t -14.4 · 142 | -2.52 $ · 9 % (nec. 63 %) · t -23.7 · 566 | -0.44 $ · 8 % (nec. 36 %) · t -3.4 · 49 |
| todo a +20 %, stop −30 % | -1.24 $ · 60 % (nec. 87 %) · t -15.6 · 980 | -0.82 $ · 56 % (nec. 82 %) · t -7.6 · 281 | -0.88 $ · 63 % (nec. 85 %) · t -7.3 · 332 | -0.76 $ · 47 % (nec. 77 %) · t -18.4 · 1200 | -0.73 $ · 47 % (nec. 77 %) · t -5.4 · 90 | -0.95 $ · 66 % (nec. 88 %) · t -4.9 · 142 | -1.57 $ · 44 % (nec. 84 %) · t -15.2 · 566 | -0.42 $ · 12 % (nec. 53 %) · t -3.7 · 49 |
| todo a +30 %, stop −20 % | -1.51 $ · 46 % (nec. 77 %) · t -17.1 · 980 | -0.88 $ · 40 % (nec. 68 %) · t -7.6 · 281 | -0.96 $ · 51 % (nec. 74 %) · t -7.1 · 332 | -0.75 $ · 30 % (nec. 60 %) · t -18.8 · 1200 | -0.71 $ · 29 % (nec. 58 %) · t -5.7 · 90 | -1.04 $ · 54 % (nec. 77 %) · t -4.9 · 142 | -1.51 $ · 38 % (nec. 75 %) · t -13.8 · 566 | -0.43 $ · 10 % (nec. 46 %) · t -3.6 · 49 |
| todo a +50 %, stop −30 % | -1.93 $ · 36 % (nec. 67 %) · t -18.8 · 980 | -0.95 $ · 36 % (nec. 57 %) · t -6.4 · 281 | -1.20 $ · 43 % (nec. 64 %) · t -7.1 · 332 | -0.83 $ · 28 % (nec. 50 %) · t -15.4 · 1200 | -0.77 $ · 30 % (nec. 52 %) · t -4.3 · 90 | -1.48 $ · 42 % (nec. 68 %) · t -5.8 · 142 | -1.66 $ · 33 % (nec. 65 %) · t -13.2 · 566 | -0.39 $ · 10 % (nec. 32 %) · t -2.8 · 49 |
| mitad a +30 %, resto a 2x o a 0 % | -2.03 $ · 30 % (nec. 70 %) · t -22.9 · 980 | -1.08 $ · 41 % (nec. 71 %) · t -8.3 · 281 | -1.28 $ · 39 % (nec. 65 %) · t -8.4 · 332 | -0.82 $ · 38 % (nec. 66 %) · t -16.4 · 1200 | -0.80 $ · 39 % (nec. 69 %) · t -5.0 · 90 | -1.78 $ · 32 % (nec. 73 %) · t -8.4 · 142 | -1.58 $ · 31 % (nec. 62 %) · t -13.0 · 566 | -0.40 $ · 10 % (nec. 33 %) · t -2.8 · 49 |
| salir a los 30 min (stop −30 %) | -3.81 $ · 6 % (nec. 57 %) · t -46.7 · 980 | -1.71 $ · 15 % (nec. 43 %) · t -8.6 · 281 | -3.32 $ · 7 % (nec. 49 %) · t -19.2 · 332 | -0.75 $ · 17 % (nec. 31 %) · t -7.2 · 1200 | -0.63 $ · 27 % (nec. 51 %) · t -3.6 · 90 | -3.23 $ · 11 % (nec. 83 %) · t -16.2 · 142 | -3.39 $ · 6 % (nec. 74 %) · t -35.0 · 566 | -0.46 $ · 0 % · t -4.5 · 49 |
| mitad a 2x, resto trailing 40 % | -3.04 $ · 10 % (nec. 50 %) · t -32.1 · 980 | -1.39 $ · 19 % (nec. 41 %) · t -7.9 · 281 | -2.25 $ · 13 % (nec. 44 %) · t -13.0 · 332 | -0.88 $ · 18 % (nec. 33 %) · t -11.2 · 1200 | -0.97 $ · 20 % (nec. 42 %) · t -4.7 · 90 | -2.93 $ · 12 % (nec. 66 %) · t -14.0 · 142 | -2.37 $ · 10 % (nec. 51 %) · t -19.8 · 566 | -0.41 $ · 8 % (nec. 29 %) · t -2.9 · 49 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
