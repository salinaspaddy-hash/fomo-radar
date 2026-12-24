# Prueba en papel del radar

Actualizado: 2026-12-24 04:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1446** · abiertas: **18**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1446 | 12.2 % | 71 % | 13.8 % | -5084.77 $ | -5128.93 $ | -3.547 $ | -52.8 |
| Alertas de explosión | 923 | 9.3 % | 73 % | 12.2 % | -3531.76 $ | -3558.13 $ | -3.855 $ | -51.4 |
| Momentum | 505 | 16.4 % | 67 % | 17.0 % | -1534.77 $ | -1552.22 $ | -3.074 $ | -23.7 |
| Smart money | 18 | 38.9 % | 76 % | 0.0 % | -18.24 $ | -18.58 $ | -1.032 $ | -2.6 |
| Filtro ENTRAR YA | 93 | 17.2 % | 50 % | 18.3 % | -201.91 $ | -210.00 $ | -2.258 $ | -5.9 |
| Sin filtro ENTRAR YA | 1353 | 11.8 % | 73 % | 13.5 % | -4882.85 $ | -4918.93 $ | -3.636 $ | -55.0 |
| Anti-scam (todas) | 553 | 15.6 % | 60 % | 14.6 % | -1430.23 $ | -1466.20 $ | -2.651 $ | -21.8 |
| **Anti-scam desde 17/12 17:00** | 534 | 15.2 % | 61 % | 14.6 % | -1408.03 $ | -1443.13 $ | -2.702 $ | -22.1 |
| Rechazadas por anti-scam | 893 | 10.1 % | 80 % | 13.2 % | -3654.53 $ | -3662.73 $ | -4.102 $ | -56.5 |
| **Anti-scam v2 desde 17/12 18:50** | 378 | 15.3 % | 60 % | 13.8 % | -962.39 $ | -987.07 $ | -2.611 $ | -17.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 1008 | 10.9 % | 77 % | 14.1 % | -3958.70 $ | -3976.10 $ | -3.945 $ | -54.5 |

Cierres: liquidez desaparecida (rug): 987, stop -30 %: 340, TP hecho; resto al stop: 60, cierre a las 24h: 59

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 166 | 14.5 % | 68 % | -506.70 $ | -518.93 $ | -3.126 $ | -15.3 |
| Azar + anti-scam v1 · plan | 149 | 16.1 % | 68 % | -425.03 $ | -436.76 $ | -2.931 $ | -13.3 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 662 | 19.2 % | 64 % | -1807.59 $ | -1828.26 $ | -2.762 $ | -21.3 |
| 20 holders + anti-scam v2 · plan | 271 | 17.3 % | 51 % | -575.04 $ | -590.95 $ | -2.181 $ | -10.6 |
| Control sin filtro · plan | 403 | 0.5 % | 75 % | -1614.23 $ | -1637.00 $ | -4.062 $ | -40.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 171

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 115 | 24.3 % | 37 % | -73.84 $ | -83.39 $ | -0.725 $ | -2.3 |
| Copia top semanal · espejo | 110 | 20.9 % | 39 % | -95.61 $ | -104.57 $ | -0.951 $ | -3.0 |
| Copia backtest+ · plan | 4 | 0.0 % | – | -6.04 $ | -6.47 $ | -1.618 $ | -2.7 |
| Copia backtest+ · espejo | 3 | 0.0 % | – | -1.18 $ | -1.55 $ | -0.515 $ | -2.4 |
| Copia resto del top · espejo | 107 | 21.5 % | 39 % | -94.44 $ | -103.02 $ | -0.963 $ | -3.0 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 101 | 23.8 % | 38 % | -72.31 $ | -80.21 $ | -0.794 $ | -2.7 |
| Copia anti-scam v2 · espejo | 97 | 19.6 % | 42 % | -98.21 $ | -105.59 $ | -1.089 $ | -3.8 |
| Confluencia anti-scam v2 · plan | 1790 | 15.4 % | 33 % | -2462.62 $ | -2598.53 $ | -1.452 $ | -14.6 |
| Confluencia (3+ top) · plan | 2105 | 14.9 % | 34 % | -3051.86 $ | -3210.07 $ | -1.525 $ | -16.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 13. Con backtest positivo (copia a 60 s, 7 días): Crypton_on_x (+5 %), TermiApes (+18 %), Js2112 (+7 %)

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
| plan actual (−30 %, mitad a 2x) | -3.29 $ · 7 % (nec. 68 %) · t -40.3 · 872 | -1.80 $ · 17 % (nec. 58 %) · t -11.3 · 255 | -2.63 $ · 8 % (nec. 56 %) · t -16.7 · 302 | -0.97 $ · 18 % (nec. 36 %) · t -11.1 · 1033 | -1.00 $ · 20 % (nec. 44 %) · t -4.7 · 87 | -2.95 $ · 13 % (nec. 70 %) · t -13.4 · 127 | -2.58 $ · 9 % (nec. 65 %) · t -23.5 · 515 | -0.45 $ · 9 % (nec. 37 %) · t -3.2 · 45 |
| todo a +20 %, stop −30 % | -1.26 $ · 60 % (nec. 87 %) · t -14.9 · 872 | -0.82 $ · 57 % (nec. 83 %) · t -7.1 · 255 | -0.83 $ · 65 % (nec. 85 %) · t -6.5 · 302 | -0.77 $ · 47 % (nec. 78 %) · t -17.1 · 1033 | -0.72 $ · 47 % (nec. 77 %) · t -5.2 · 87 | -0.93 $ · 66 % (nec. 88 %) · t -4.6 · 127 | -1.58 $ · 46 % (nec. 85 %) · t -14.5 · 515 | -0.43 $ · 13 % (nec. 54 %) · t -3.4 · 45 |
| todo a +30 %, stop −20 % | -1.53 $ · 46 % (nec. 78 %) · t -16.3 · 872 | -0.90 $ · 41 % (nec. 68 %) · t -7.1 · 255 | -0.93 $ · 52 % (nec. 74 %) · t -6.5 · 302 | -0.77 $ · 30 % (nec. 60 %) · t -17.6 · 1033 | -0.68 $ · 30 % (nec. 58 %) · t -5.3 · 87 | -1.04 $ · 54 % (nec. 77 %) · t -4.6 · 127 | -1.52 $ · 39 % (nec. 75 %) · t -13.2 · 515 | -0.44 $ · 11 % (nec. 47 %) · t -3.4 · 45 |
| todo a +50 %, stop −30 % | -1.98 $ · 35 % (nec. 67 %) · t -18.3 · 872 | -1.01 $ · 36 % (nec. 58 %) · t -6.4 · 255 | -1.21 $ · 43 % (nec. 64 %) · t -6.7 · 302 | -0.84 $ · 28 % (nec. 50 %) · t -14.2 · 1033 | -0.78 $ · 30 % (nec. 52 %) · t -4.2 · 87 | -1.43 $ · 43 % (nec. 68 %) · t -5.3 · 127 | -1.70 $ · 34 % (nec. 65 %) · t -12.8 · 515 | -0.39 $ · 11 % (nec. 33 %) · t -2.6 · 45 |
| mitad a +30 %, resto a 2x o a 0 % | -2.03 $ · 30 % (nec. 70 %) · t -21.5 · 872 | -1.10 $ · 42 % (nec. 72 %) · t -7.9 · 255 | -1.25 $ · 39 % (nec. 65 %) · t -7.8 · 302 | -0.82 $ · 38 % (nec. 66 %) · t -15.1 · 1033 | -0.79 $ · 39 % (nec. 68 %) · t -4.7 · 87 | -1.77 $ · 32 % (nec. 72 %) · t -7.9 · 127 | -1.61 $ · 32 % (nec. 63 %) · t -12.5 · 515 | -0.40 $ · 11 % (nec. 34 %) · t -2.6 · 45 |
| salir a los 30 min (stop −30 %) | -3.81 $ · 5 % (nec. 56 %) · t -43.6 · 872 | -1.74 $ · 14 % (nec. 42 %) · t -8.2 · 255 | -3.40 $ · 6 % (nec. 48 %) · t -18.5 · 302 | -0.73 $ · 17 % (nec. 30 %) · t -6.3 · 1033 | -0.62 $ · 26 % (nec. 50 %) · t -3.5 · 87 | -3.29 $ · 9 % (nec. 82 %) · t -15.8 · 127 | -3.45 $ · 6 % (nec. 73 %) · t -34.3 · 515 | -0.48 $ · 0 % · t -4.3 · 45 |
| mitad a 2x, resto trailing 40 % | -3.02 $ · 10 % (nec. 50 %) · t -29.8 · 872 | -1.41 $ · 19 % (nec. 42 %) · t -7.5 · 255 | -2.31 $ · 12 % (nec. 44 %) · t -12.8 · 302 | -0.87 $ · 18 % (nec. 33 %) · t -9.9 · 1033 | -0.93 $ · 21 % (nec. 42 %) · t -4.4 · 87 | -2.92 $ · 13 % (nec. 67 %) · t -13.0 · 127 | -2.41 $ · 10 % (nec. 51 %) · t -19.1 · 515 | -0.42 $ · 9 % (nec. 30 %) · t -2.7 · 45 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
