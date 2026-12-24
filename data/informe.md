# Prueba en papel del radar

Actualizado: 2026-12-24 19:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1569** · abiertas: **16**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1569 | 12.2 % | 71 % | 14.0 % | -5525.27 $ | -5572.22 $ | -3.551 $ | -55.0 |
| Alertas de explosión | 1015 | 9.5 % | 73 % | 12.5 % | -3892.51 $ | -3921.16 $ | -3.863 $ | -54.0 |
| Momentum | 532 | 16.4 % | 66 % | 17.1 % | -1612.84 $ | -1630.80 $ | -3.065 $ | -24.1 |
| Smart money | 22 | 40.9 % | 73 % | 4.5 % | -19.92 $ | -20.26 $ | -0.921 $ | -2.6 |
| Filtro ENTRAR YA | 102 | 18.6 % | 52 % | 20.6 % | -212.01 $ | -220.92 $ | -2.166 $ | -6.0 |
| Sin filtro ENTRAR YA | 1467 | 11.8 % | 73 % | 13.5 % | -5313.26 $ | -5351.30 $ | -3.648 $ | -57.3 |
| Anti-scam (todas) | 586 | 15.9 % | 60 % | 15.2 % | -1501.97 $ | -1540.16 $ | -2.628 $ | -22.2 |
| **Anti-scam desde 17/12 17:00** | 567 | 15.5 % | 61 % | 15.2 % | -1479.77 $ | -1517.09 $ | -2.676 $ | -22.5 |
| Rechazadas por anti-scam | 983 | 10.1 % | 79 % | 13.2 % | -4023.29 $ | -4032.06 $ | -4.102 $ | -58.8 |
| **Anti-scam v2 desde 17/12 18:50** | 401 | 15.7 % | 60 % | 14.5 % | -1010.47 $ | -1036.52 $ | -2.585 $ | -18.2 |
| Rechazadas por v2 (desde 17/12 18:50) | 1108 | 10.9 % | 76 % | 14.1 % | -4351.12 $ | -4369.95 $ | -3.944 $ | -56.5 |

Cierres: liquidez desaparecida (rug): 1081, stop -30 %: 360, TP hecho; resto al stop: 66, cierre a las 24h: 62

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
| 20 holders · plan | 725 | 18.8 % | 64 % | -1956.86 $ | -1980.48 $ | -2.732 $ | -22.3 |
| 20 holders + anti-scam v2 · plan | 297 | 16.8 % | 50 % | -603.61 $ | -621.79 $ | -2.094 $ | -10.7 |
| Control sin filtro · plan | 459 | 0.7 % | 31 % | -1834.07 $ | -1859.79 $ | -4.052 $ | -36.3 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 137

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 127 | 24.4 % | 38 % | -86.93 $ | -97.47 $ | -0.767 $ | -2.6 |
| Copia top semanal · espejo | 122 | 21.3 % | 37 % | -96.30 $ | -106.15 $ | -0.870 $ | -2.8 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 5 | 0.0 % | – | -4.64 $ | -5.22 $ | -1.044 $ | -1.8 |
| Copia resto del top · espejo | 117 | 22.2 % | 38 % | -91.66 $ | -100.93 $ | -0.863 $ | -2.7 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 111 | 23.4 % | 38 % | -83.83 $ | -92.49 $ | -0.833 $ | -3.1 |
| Copia anti-scam v2 · espejo | 106 | 19.8 % | 41 % | -102.68 $ | -110.79 $ | -1.045 $ | -3.9 |
| Confluencia anti-scam v2 · plan | 1973 | 15.4 % | 33 % | -2689.57 $ | -2838.74 $ | -1.439 $ | -15.3 |
| Confluencia (3+ top) · plan | 2328 | 14.9 % | 34 % | -3351.53 $ | -3525.88 $ | -1.515 $ | -17.8 |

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
| plan actual (−30 %, mitad a 2x) | -3.28 $ · 7 % (nec. 67 %) · t -42.6 · 983 | -1.78 $ · 18 % (nec. 58 %) · t -12.0 · 284 | -2.57 $ · 9 % (nec. 55 %) · t -17.1 · 335 | -0.99 $ · 17 % (nec. 36 %) · t -12.7 · 1211 | -1.04 $ · 19 % (nec. 44 %) · t -5.1 · 91 | -2.96 $ · 12 % (nec. 70 %) · t -14.4 · 142 | -2.52 $ · 9 % (nec. 63 %) · t -23.8 · 569 | -0.44 $ · 8 % (nec. 36 %) · t -3.4 · 49 |
| todo a +20 %, stop −30 % | -1.23 $ · 60 % (nec. 87 %) · t -15.5 · 983 | -0.81 $ · 56 % (nec. 82 %) · t -7.6 · 284 | -0.87 $ · 64 % (nec. 85 %) · t -7.2 · 335 | -0.76 $ · 47 % (nec. 77 %) · t -18.5 · 1211 | -0.75 $ · 46 % (nec. 77 %) · t -5.5 · 91 | -0.95 $ · 66 % (nec. 88 %) · t -4.9 · 142 | -1.57 $ · 44 % (nec. 84 %) · t -15.2 · 569 | -0.42 $ · 12 % (nec. 53 %) · t -3.7 · 49 |
| todo a +30 %, stop −20 % | -1.50 $ · 46 % (nec. 77 %) · t -17.1 · 983 | -0.86 $ · 40 % (nec. 68 %) · t -7.4 · 284 | -0.95 $ · 51 % (nec. 74 %) · t -7.0 · 335 | -0.76 $ · 30 % (nec. 60 %) · t -19.0 · 1211 | -0.72 $ · 29 % (nec. 58 %) · t -5.8 · 91 | -1.04 $ · 54 % (nec. 77 %) · t -4.9 · 142 | -1.51 $ · 38 % (nec. 75 %) · t -13.8 · 569 | -0.43 $ · 10 % (nec. 46 %) · t -3.6 · 49 |
| todo a +50 %, stop −30 % | -1.92 $ · 36 % (nec. 67 %) · t -18.7 · 983 | -0.92 $ · 37 % (nec. 57 %) · t -6.2 · 284 | -1.17 $ · 43 % (nec. 64 %) · t -6.9 · 335 | -0.84 $ · 28 % (nec. 50 %) · t -15.6 · 1211 | -0.79 $ · 30 % (nec. 52 %) · t -4.4 · 91 | -1.48 $ · 42 % (nec. 68 %) · t -5.8 · 142 | -1.66 $ · 33 % (nec. 64 %) · t -13.3 · 569 | -0.39 $ · 10 % (nec. 32 %) · t -2.8 · 49 |
| mitad a +30 %, resto a 2x o a 0 % | -2.02 $ · 30 % (nec. 70 %) · t -22.9 · 983 | -1.07 $ · 42 % (nec. 72 %) · t -8.3 · 284 | -1.27 $ · 39 % (nec. 65 %) · t -8.4 · 335 | -0.82 $ · 37 % (nec. 66 %) · t -16.6 · 1211 | -0.81 $ · 38 % (nec. 69 %) · t -5.1 · 91 | -1.78 $ · 32 % (nec. 73 %) · t -8.4 · 142 | -1.58 $ · 31 % (nec. 62 %) · t -12.9 · 569 | -0.40 $ · 10 % (nec. 33 %) · t -2.8 · 49 |
| salir a los 30 min (stop −30 %) | -3.80 $ · 6 % (nec. 57 %) · t -46.6 · 983 | -1.70 $ · 15 % (nec. 44 %) · t -8.6 · 284 | -3.31 $ · 7 % (nec. 50 %) · t -19.2 · 335 | -0.75 $ · 17 % (nec. 31 %) · t -7.3 · 1211 | -0.64 $ · 26 % (nec. 51 %) · t -3.7 · 91 | -3.23 $ · 11 % (nec. 83 %) · t -16.2 · 142 | -3.39 $ · 7 % (nec. 74 %) · t -35.0 · 569 | -0.46 $ · 0 % · t -4.5 · 49 |
| mitad a 2x, resto trailing 40 % | -3.03 $ · 10 % (nec. 50 %) · t -32.0 · 983 | -1.38 $ · 19 % (nec. 41 %) · t -7.8 · 284 | -2.24 $ · 13 % (nec. 44 %) · t -12.9 · 335 | -0.88 $ · 17 % (nec. 33 %) · t -11.3 · 1211 | -0.98 $ · 20 % (nec. 42 %) · t -4.8 · 91 | -2.93 $ · 12 % (nec. 66 %) · t -14.0 · 142 | -2.37 $ · 10 % (nec. 51 %) · t -19.9 · 569 | -0.41 $ · 8 % (nec. 29 %) · t -2.9 · 49 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
