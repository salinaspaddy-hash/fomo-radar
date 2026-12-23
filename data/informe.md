# Prueba en papel del radar

Actualizado: 2026-12-23 22:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1382** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1382 | 11.8 % | 71 % | 13.5 % | -4902.95 $ | -4944.60 $ | -3.578 $ | -52.3 |
| Alertas de explosión | 892 | 9.2 % | 73 % | 12.2 % | -3434.07 $ | -3459.10 $ | -3.878 $ | -51.0 |
| Momentum | 475 | 15.8 % | 67 % | 16.4 % | -1454.07 $ | -1470.49 $ | -3.096 $ | -23.2 |
| Smart money | 15 | 40.0 % | 76 % | 0.0 % | -14.80 $ | -15.01 $ | -1.001 $ | -2.2 |
| Filtro ENTRAR YA | 87 | 17.2 % | 50 % | 18.4 % | -189.52 $ | -197.10 $ | -2.266 $ | -5.5 |
| Sin filtro ENTRAR YA | 1295 | 11.4 % | 73 % | 13.2 % | -4713.43 $ | -4747.50 $ | -3.666 $ | -54.7 |
| Anti-scam (todas) | 524 | 15.5 % | 60 % | 14.7 % | -1355.29 $ | -1389.47 $ | -2.652 $ | -21.1 |
| **Anti-scam desde 17/12 17:00** | 505 | 15.0 % | 60 % | 14.7 % | -1333.10 $ | -1366.41 $ | -2.706 $ | -21.4 |
| Rechazadas por anti-scam | 858 | 9.6 % | 80 % | 12.8 % | -3547.65 $ | -3555.13 $ | -4.144 $ | -57.0 |
| **Anti-scam v2 desde 17/12 18:50** | 355 | 15.2 % | 60 % | 13.8 % | -911.24 $ | -934.59 $ | -2.633 $ | -17.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 967 | 10.4 % | 77 % | 13.8 % | -3828.03 $ | -3844.25 $ | -3.975 $ | -54.4 |

Cierres: liquidez desaparecida (rug): 953, stop -30 %: 316, TP hecho; resto al stop: 58, cierre a las 24h: 55

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 163 | 14.7 % | 68 % | -495.69 $ | -507.68 $ | -3.115 $ | -15.0 |
| Azar + anti-scam v1 · plan | 146 | 16.4 % | 68 % | -414.02 $ | -425.51 $ | -2.914 $ | -13.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 644 | 19.3 % | 64 % | -1757.21 $ | -1776.60 $ | -2.759 $ | -20.8 |
| 20 holders + anti-scam v2 · plan | 257 | 17.5 % | 51 % | -539.53 $ | -554.30 $ | -2.157 $ | -10.0 |
| Control sin filtro · plan | 381 | 0.3 % | 97 % | -1540.85 $ | -1562.45 $ | -4.101 $ | -40.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 142

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 112 | 24.1 % | 36 % | -71.69 $ | -81.08 $ | -0.724 $ | -2.3 |
| Copia top semanal · espejo | 108 | 21.3 % | 38 % | -85.93 $ | -94.75 $ | -0.877 $ | -2.8 |
| Copia backtest+ · plan | 4 | 0.0 % | – | -6.04 $ | -6.47 $ | -1.618 $ | -2.7 |
| Copia backtest+ · espejo | 3 | 0.0 % | – | -1.18 $ | -1.55 $ | -0.515 $ | -2.4 |
| Copia resto del top · espejo | 105 | 21.9 % | 39 % | -84.76 $ | -93.21 $ | -0.888 $ | -2.7 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 98 | 23.5 % | 38 % | -70.15 $ | -77.90 $ | -0.795 $ | -2.7 |
| Copia anti-scam v2 · espejo | 95 | 20.0 % | 41 % | -88.53 $ | -95.78 $ | -1.008 $ | -3.5 |
| Confluencia anti-scam v2 · plan | 1691 | 15.8 % | 33 % | -2228.03 $ | -2357.06 $ | -1.394 $ | -13.3 |
| Confluencia (3+ top) · plan | 1991 | 15.4 % | 33 % | -2793.18 $ | -2943.70 $ | -1.479 $ | -15.5 |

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
| plan actual (−30 %, mitad a 2x) | -3.33 $ · 7 % (nec. 68 %) · t -39.8 · 826 | -1.78 $ · 18 % (nec. 58 %) · t -10.5 · 235 | -2.67 $ · 8 % (nec. 57 %) · t -16.4 · 284 | -0.95 $ · 18 % (nec. 36 %) · t -10.1 · 952 | -1.01 $ · 20 % (nec. 44 %) · t -4.7 · 86 | -2.95 $ · 13 % (nec. 70 %) · t -13.1 · 124 | -2.61 $ · 8 % (nec. 64 %) · t -23.4 · 501 | -0.50 $ · 8 % (nec. 46 %) · t -3.5 · 40 |
| todo a +20 %, stop −30 % | -1.33 $ · 59 % (nec. 87 %) · t -15.1 · 826 | -0.86 $ · 55 % (nec. 82 %) · t -7.2 · 235 | -0.88 $ · 64 % (nec. 85 %) · t -6.7 · 284 | -0.77 $ · 48 % (nec. 78 %) · t -16.1 · 952 | -0.73 $ · 47 % (nec. 77 %) · t -5.3 · 86 | -0.96 $ · 65 % (nec. 88 %) · t -4.7 · 124 | -1.58 $ · 46 % (nec. 85 %) · t -14.3 · 501 | -0.47 $ · 10 % (nec. 57 %) · t -3.5 · 40 |
| todo a +30 %, stop −20 % | -1.57 $ · 46 % (nec. 78 %) · t -16.2 · 826 | -0.91 $ · 40 % (nec. 68 %) · t -7.0 · 235 | -0.97 $ · 51 % (nec. 74 %) · t -6.6 · 284 | -0.78 $ · 30 % (nec. 60 %) · t -17.0 · 952 | -0.70 $ · 29 % (nec. 58 %) · t -5.5 · 86 | -1.03 $ · 55 % (nec. 78 %) · t -4.5 · 124 | -1.53 $ · 39 % (nec. 75 %) · t -13.1 · 501 | -0.51 $ · 8 % (nec. 60 %) · t -3.8 · 40 |
| todo a +50 %, stop −30 % | -2.03 $ · 35 % (nec. 67 %) · t -18.2 · 826 | -0.99 $ · 36 % (nec. 57 %) · t -6.1 · 235 | -1.24 $ · 43 % (nec. 64 %) · t -6.7 · 284 | -0.85 $ · 28 % (nec. 50 %) · t -13.7 · 952 | -0.81 $ · 29 % (nec. 52 %) · t -4.4 · 86 | -1.40 $ · 44 % (nec. 68 %) · t -5.1 · 124 | -1.71 $ · 34 % (nec. 65 %) · t -12.7 · 501 | -0.50 $ · 8 % (nec. 46 %) · t -3.4 · 40 |
| mitad a +30 %, resto a 2x o a 0 % | -2.09 $ · 29 % (nec. 70 %) · t -21.6 · 826 | -1.11 $ · 41 % (nec. 72 %) · t -7.7 · 235 | -1.32 $ · 38 % (nec. 65 %) · t -8.0 · 284 | -0.82 $ · 38 % (nec. 65 %) · t -14.2 · 952 | -0.83 $ · 38 % (nec. 70 %) · t -5.1 · 86 | -1.76 $ · 32 % (nec. 71 %) · t -7.7 · 124 | -1.63 $ · 31 % (nec. 63 %) · t -12.5 · 501 | -0.49 $ · 8 % (nec. 39 %) · t -3.1 · 40 |
| salir a los 30 min (stop −30 %) | -3.83 $ · 5 % (nec. 54 %) · t -42.5 · 826 | -1.68 $ · 14 % (nec. 40 %) · t -7.5 · 235 | -3.37 $ · 6 % (nec. 45 %) · t -17.5 · 284 | -0.69 $ · 17 % (nec. 29 %) · t -5.5 · 952 | -0.57 $ · 27 % (nec. 49 %) · t -3.3 · 86 | -3.31 $ · 9 % (nec. 82 %) · t -15.7 · 124 | -3.48 $ · 6 % (nec. 72 %) · t -34.2 · 501 | -0.48 $ · 0 % · t -3.8 · 40 |
| mitad a 2x, resto trailing 40 % | -3.08 $ · 9 % (nec. 49 %) · t -29.7 · 826 | -1.39 $ · 19 % (nec. 41 %) · t -7.1 · 235 | -2.37 $ · 12 % (nec. 44 %) · t -12.7 · 284 | -0.85 $ · 18 % (nec. 32 %) · t -9.1 · 952 | -0.97 $ · 20 % (nec. 42 %) · t -4.6 · 86 | -2.91 $ · 13 % (nec. 67 %) · t -12.8 · 124 | -2.44 $ · 10 % (nec. 50 %) · t -19.1 · 501 | -0.49 $ · 8 % (nec. 41 %) · t -3.2 · 40 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
