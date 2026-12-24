# Prueba en papel del radar

Actualizado: 2026-12-24 13:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1506** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1506 | 12.1 % | 71 % | 13.7 % | -5335.05 $ | -5380.41 $ | -3.573 $ | -54.7 |
| Alertas de explosión | 977 | 9.4 % | 74 % | 12.3 % | -3754.79 $ | -3782.24 $ | -3.871 $ | -53.4 |
| Momentum | 511 | 16.2 % | 67 % | 16.8 % | -1562.03 $ | -1579.58 $ | -3.091 $ | -24.1 |
| Smart money | 18 | 38.9 % | 76 % | 0.0 % | -18.24 $ | -18.58 $ | -1.032 $ | -2.6 |
| Filtro ENTRAR YA | 95 | 17.9 % | 50 % | 18.9 % | -203.20 $ | -211.53 $ | -2.227 $ | -5.8 |
| Sin filtro ENTRAR YA | 1411 | 11.7 % | 74 % | 13.3 % | -5131.85 $ | -5168.87 $ | -3.663 $ | -57.1 |
| Anti-scam (todas) | 565 | 15.6 % | 60 % | 14.7 % | -1462.30 $ | -1499.28 $ | -2.654 $ | -22.1 |
| **Anti-scam desde 17/12 17:00** | 546 | 15.2 % | 61 % | 14.7 % | -1440.10 $ | -1476.21 $ | -2.704 $ | -22.4 |
| Rechazadas por anti-scam | 941 | 10.0 % | 80 % | 13.1 % | -3872.75 $ | -3881.13 $ | -4.124 $ | -58.9 |
| **Anti-scam v2 desde 17/12 18:50** | 383 | 15.4 % | 60 % | 13.8 % | -974.75 $ | -999.92 $ | -2.611 $ | -17.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 1063 | 10.8 % | 77 % | 13.9 % | -4196.62 $ | -4214.74 $ | -3.965 $ | -56.6 |

Cierres: liquidez desaparecida (rug): 1038, stop -30 %: 347, TP hecho; resto al stop: 62, cierre a las 24h: 59

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 175 | 13.7 % | 68 % | -541.53 $ | -554.41 $ | -3.168 $ | -16.2 |
| Azar + anti-scam v1 · plan | 158 | 15.2 % | 68 % | -459.86 $ | -472.24 $ | -2.989 $ | -14.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 703 | 18.8 % | 64 % | -1903.96 $ | -1926.46 $ | -2.740 $ | -21.9 |
| 20 holders + anti-scam v2 · plan | 288 | 16.7 % | 50 % | -596.40 $ | -613.77 $ | -2.131 $ | -10.8 |
| Control sin filtro · plan | 435 | 0.7 % | 31 % | -1737.19 $ | -1761.90 $ | -4.050 $ | -35.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 165

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 122 | 23.8 % | 37 % | -86.02 $ | -96.30 $ | -0.789 $ | -2.6 |
| Copia top semanal · espejo | 118 | 21.2 % | 39 % | -101.10 $ | -110.86 $ | -0.940 $ | -3.1 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 4 | 0.0 % | – | -1.45 $ | -1.94 $ | -0.485 $ | -3.1 |
| Copia resto del top · espejo | 114 | 21.9 % | 40 % | -99.65 $ | -108.92 $ | -0.955 $ | -3.1 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 106 | 22.6 % | 38 % | -82.92 $ | -91.32 $ | -0.862 $ | -3.1 |
| Copia anti-scam v2 · espejo | 104 | 20.2 % | 41 % | -100.40 $ | -108.51 $ | -1.043 $ | -3.8 |
| Confluencia anti-scam v2 · plan | 1900 | 15.2 % | 33 % | -2603.63 $ | -2747.46 $ | -1.446 $ | -15.1 |
| Confluencia (3+ top) · plan | 2233 | 14.8 % | 33 % | -3226.76 $ | -3394.17 $ | -1.520 $ | -17.4 |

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
| plan actual (−30 %, mitad a 2x) | -3.31 $ · 7 % (nec. 68 %) · t -42.0 · 927 | -1.79 $ · 18 % (nec. 59 %) · t -11.6 · 266 | -2.62 $ · 8 % (nec. 56 %) · t -17.2 · 314 | -0.98 $ · 18 % (nec. 36 %) · t -11.9 · 1129 | -1.03 $ · 19 % (nec. 44 %) · t -5.0 · 90 | -2.99 $ · 12 % (nec. 70 %) · t -14.1 · 134 | -2.54 $ · 9 % (nec. 64 %) · t -23.8 · 547 | -0.45 $ · 9 % (nec. 37 %) · t -3.3 · 47 |
| todo a +20 %, stop −30 % | -1.26 $ · 60 % (nec. 87 %) · t -15.3 · 927 | -0.83 $ · 56 % (nec. 83 %) · t -7.4 · 266 | -0.84 $ · 65 % (nec. 85 %) · t -6.7 · 314 | -0.76 $ · 47 % (nec. 77 %) · t -17.7 · 1129 | -0.73 $ · 47 % (nec. 77 %) · t -5.4 · 90 | -0.99 $ · 65 % (nec. 88 %) · t -5.0 · 134 | -1.56 $ · 45 % (nec. 85 %) · t -14.9 · 547 | -0.43 $ · 13 % (nec. 53 %) · t -3.6 · 47 |
| todo a +30 %, stop −20 % | -1.51 $ · 47 % (nec. 78 %) · t -16.5 · 927 | -0.89 $ · 41 % (nec. 68 %) · t -7.3 · 266 | -0.93 $ · 52 % (nec. 74 %) · t -6.6 · 314 | -0.75 $ · 30 % (nec. 60 %) · t -18.2 · 1129 | -0.71 $ · 29 % (nec. 58 %) · t -5.7 · 90 | -1.10 $ · 52 % (nec. 77 %) · t -5.0 · 134 | -1.50 $ · 39 % (nec. 75 %) · t -13.5 · 547 | -0.44 $ · 11 % (nec. 46 %) · t -3.5 · 47 |
| todo a +50 %, stop −30 % | -1.96 $ · 36 % (nec. 67 %) · t -18.6 · 927 | -0.98 $ · 36 % (nec. 57 %) · t -6.4 · 266 | -1.19 $ · 43 % (nec. 64 %) · t -6.8 · 314 | -0.83 $ · 28 % (nec. 50 %) · t -14.8 · 1129 | -0.77 $ · 30 % (nec. 52 %) · t -4.3 · 90 | -1.47 $ · 42 % (nec. 68 %) · t -5.6 · 134 | -1.67 $ · 33 % (nec. 65 %) · t -13.0 · 547 | -0.39 $ · 11 % (nec. 32 %) · t -2.7 · 47 |
| mitad a +30 %, resto a 2x o a 0 % | -2.04 $ · 30 % (nec. 70 %) · t -22.4 · 927 | -1.09 $ · 42 % (nec. 72 %) · t -8.0 · 266 | -1.27 $ · 39 % (nec. 66 %) · t -8.1 · 314 | -0.81 $ · 38 % (nec. 66 %) · t -15.8 · 1129 | -0.80 $ · 39 % (nec. 69 %) · t -5.0 · 90 | -1.84 $ · 31 % (nec. 73 %) · t -8.5 · 134 | -1.59 $ · 31 % (nec. 62 %) · t -12.8 · 547 | -0.40 $ · 11 % (nec. 34 %) · t -2.7 · 47 |
| salir a los 30 min (stop −30 %) | -3.82 $ · 6 % (nec. 57 %) · t -45.4 · 927 | -1.70 $ · 15 % (nec. 43 %) · t -8.2 · 266 | -3.34 $ · 7 % (nec. 48 %) · t -18.5 · 314 | -0.74 $ · 17 % (nec. 31 %) · t -6.9 · 1129 | -0.63 $ · 27 % (nec. 51 %) · t -3.6 · 90 | -3.27 $ · 10 % (nec. 82 %) · t -16.1 · 134 | -3.40 $ · 6 % (nec. 74 %) · t -34.7 · 547 | -0.47 $ · 0 % · t -4.4 · 47 |
| mitad a 2x, resto trailing 40 % | -3.05 $ · 9 % (nec. 50 %) · t -31.3 · 927 | -1.39 $ · 20 % (nec. 42 %) · t -7.6 · 266 | -2.30 $ · 12 % (nec. 43 %) · t -13.0 · 314 | -0.87 $ · 18 % (nec. 33 %) · t -10.6 · 1129 | -0.97 $ · 20 % (nec. 42 %) · t -4.7 · 90 | -2.96 $ · 12 % (nec. 67 %) · t -13.8 · 134 | -2.38 $ · 10 % (nec. 51 %) · t -19.6 · 547 | -0.41 $ · 9 % (nec. 30 %) · t -2.8 · 47 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
