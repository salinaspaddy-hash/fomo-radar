# Prueba en papel del radar

Actualizado: 2026-12-24 01:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1423** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1423 | 11.9 % | 71 % | 13.6 % | -5026.91 $ | -5070.40 $ | -3.563 $ | -52.7 |
| Alertas de explosión | 912 | 9.2 % | 73 % | 12.2 % | -3496.58 $ | -3522.61 $ | -3.863 $ | -51.2 |
| Momentum | 495 | 16.0 % | 67 % | 16.6 % | -1516.22 $ | -1533.34 $ | -3.098 $ | -23.7 |
| Smart money | 16 | 43.8 % | 76 % | 0.0 % | -14.11 $ | -14.46 $ | -0.903 $ | -2.1 |
| Filtro ENTRAR YA | 89 | 16.9 % | 50 % | 18.0 % | -197.01 $ | -204.76 $ | -2.301 $ | -5.8 |
| Sin filtro ENTRAR YA | 1334 | 11.6 % | 73 % | 13.3 % | -4829.90 $ | -4865.64 $ | -3.647 $ | -55.0 |
| Anti-scam (todas) | 542 | 15.5 % | 60 % | 14.6 % | -1405.37 $ | -1440.66 $ | -2.658 $ | -21.6 |
| **Anti-scam desde 17/12 17:00** | 523 | 15.1 % | 60 % | 14.5 % | -1383.17 $ | -1417.59 $ | -2.711 $ | -21.9 |
| Rechazadas por anti-scam | 881 | 9.8 % | 80 % | 12.9 % | -3621.54 $ | -3629.74 $ | -4.120 $ | -56.9 |
| **Anti-scam v2 desde 17/12 18:50** | 368 | 15.5 % | 60 % | 13.9 % | -936.10 $ | -960.25 $ | -2.609 $ | -17.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 995 | 10.6 % | 76 % | 13.8 % | -3927.14 $ | -3944.40 $ | -3.964 $ | -54.8 |

Cierres: liquidez desaparecida (rug): 972, stop -30 %: 333, cierre a las 24h: 59, TP hecho; resto al stop: 59

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 164 | 14.6 % | 68 % | -500.79 $ | -512.84 $ | -3.127 $ | -15.1 |
| Azar + anti-scam v1 · plan | 147 | 16.3 % | 68 % | -419.12 $ | -430.67 $ | -2.930 $ | -13.1 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 653 | 19.3 % | 64 % | -1771.53 $ | -1791.83 $ | -2.744 $ | -20.9 |
| 20 holders + anti-scam v2 · plan | 264 | 17.4 % | 51 % | -549.18 $ | -564.72 $ | -2.139 $ | -10.2 |
| Control sin filtro · plan | 394 | 0.5 % | 75 % | -1585.66 $ | -1607.92 $ | -4.081 $ | -40.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 152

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
| Confluencia anti-scam v2 · plan | 1755 | 15.6 % | 33 % | -2384.58 $ | -2518.19 $ | -1.435 $ | -14.2 |
| Confluencia (3+ top) · plan | 2065 | 15.1 % | 34 % | -2966.38 $ | -3121.98 $ | -1.512 $ | -16.4 |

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
| plan actual (−30 %, mitad a 2x) | -3.30 $ · 7 % (nec. 68 %) · t -39.9 · 853 | -1.80 $ · 18 % (nec. 58 %) · t -11.0 · 247 | -2.66 $ · 8 % (nec. 56 %) · t -16.6 · 295 | -0.96 $ · 18 % (nec. 36 %) · t -10.7 · 1002 | -1.00 $ · 20 % (nec. 44 %) · t -4.7 · 87 | -2.97 $ · 13 % (nec. 70 %) · t -13.3 · 125 | -2.57 $ · 9 % (nec. 64 %) · t -23.4 · 511 | -0.45 $ · 9 % (nec. 37 %) · t -3.2 · 45 |
| todo a +20 %, stop −30 % | -1.29 $ · 60 % (nec. 87 %) · t -15.0 · 853 | -0.83 $ · 56 % (nec. 83 %) · t -7.1 · 247 | -0.85 $ · 65 % (nec. 85 %) · t -6.5 · 295 | -0.77 $ · 47 % (nec. 78 %) · t -16.7 · 1002 | -0.72 $ · 47 % (nec. 77 %) · t -5.2 · 87 | -0.95 $ · 66 % (nec. 88 %) · t -4.7 · 125 | -1.56 $ · 46 % (nec. 85 %) · t -14.3 · 511 | -0.43 $ · 13 % (nec. 54 %) · t -3.4 · 45 |
| todo a +30 %, stop −20 % | -1.54 $ · 46 % (nec. 78 %) · t -16.2 · 853 | -0.90 $ · 40 % (nec. 68 %) · t -7.1 · 247 | -0.95 $ · 52 % (nec. 74 %) · t -6.5 · 295 | -0.78 $ · 30 % (nec. 60 %) · t -17.5 · 1002 | -0.68 $ · 30 % (nec. 58 %) · t -5.3 · 87 | -1.03 $ · 54 % (nec. 78 %) · t -4.5 · 125 | -1.51 $ · 39 % (nec. 75 %) · t -13.1 · 511 | -0.44 $ · 11 % (nec. 47 %) · t -3.4 · 45 |
| todo a +50 %, stop −30 % | -2.01 $ · 35 % (nec. 67 %) · t -18.3 · 853 | -1.03 $ · 35 % (nec. 58 %) · t -6.5 · 247 | -1.26 $ · 42 % (nec. 64 %) · t -6.9 · 295 | -0.85 $ · 28 % (nec. 50 %) · t -14.1 · 1002 | -0.78 $ · 30 % (nec. 52 %) · t -4.2 · 87 | -1.43 $ · 43 % (nec. 69 %) · t -5.2 · 125 | -1.68 $ · 34 % (nec. 65 %) · t -12.6 · 511 | -0.39 $ · 11 % (nec. 33 %) · t -2.6 · 45 |
| mitad a +30 %, resto a 2x o a 0 % | -2.06 $ · 30 % (nec. 70 %) · t -21.7 · 853 | -1.11 $ · 41 % (nec. 72 %) · t -7.9 · 247 | -1.31 $ · 38 % (nec. 65 %) · t -8.1 · 295 | -0.82 $ · 38 % (nec. 65 %) · t -14.9 · 1002 | -0.79 $ · 39 % (nec. 68 %) · t -4.7 · 87 | -1.79 $ · 32 % (nec. 72 %) · t -7.9 · 125 | -1.59 $ · 32 % (nec. 63 %) · t -12.4 · 511 | -0.40 $ · 11 % (nec. 34 %) · t -2.6 · 45 |
| salir a los 30 min (stop −30 %) | -3.81 $ · 6 % (nec. 56 %) · t -42.8 · 853 | -1.70 $ · 14 % (nec. 42 %) · t -7.8 · 247 | -3.37 $ · 6 % (nec. 48 %) · t -18.0 · 295 | -0.72 $ · 17 % (nec. 30 %) · t -6.0 · 1002 | -0.62 $ · 26 % (nec. 50 %) · t -3.5 · 87 | -3.33 $ · 9 % (nec. 82 %) · t -15.9 · 125 | -3.45 $ · 6 % (nec. 73 %) · t -34.1 · 511 | -0.48 $ · 0 % · t -4.3 · 45 |
| mitad a 2x, resto trailing 40 % | -3.05 $ · 9 % (nec. 50 %) · t -29.8 · 853 | -1.40 $ · 19 % (nec. 42 %) · t -7.3 · 247 | -2.38 $ · 12 % (nec. 44 %) · t -13.0 · 295 | -0.86 $ · 18 % (nec. 33 %) · t -9.6 · 1002 | -0.93 $ · 21 % (nec. 42 %) · t -4.4 · 87 | -2.93 $ · 13 % (nec. 67 %) · t -12.9 · 125 | -2.40 $ · 10 % (nec. 50 %) · t -19.0 · 511 | -0.42 $ · 9 % (nec. 30 %) · t -2.7 · 45 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
