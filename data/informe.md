# Prueba en papel del radar

Actualizado: 2026-12-30 15:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2531** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2531 | 14.0 % | 69 % | 16.5 % | -8499.76 $ | -8575.21 $ | -3.388 $ | -59.4 |
| Alertas de explosión | 1658 | 11.3 % | 70 % | 15.0 % | -6049.81 $ | -6097.43 $ | -3.678 $ | -55.1 |
| Momentum | 835 | 18.4 % | 67 % | 19.9 % | -2428.39 $ | -2455.62 $ | -2.941 $ | -27.6 |
| Smart money | 38 | 34.2 % | 57 % | 7.9 % | -21.56 $ | -22.15 $ | -0.583 $ | -2.1 |
| Filtro ENTRAR YA | 160 | 17.5 % | 52 % | 20.6 % | -332.08 $ | -346.25 $ | -2.164 $ | -8.2 |
| Sin filtro ENTRAR YA | 2371 | 13.8 % | 70 % | 16.2 % | -8167.68 $ | -8228.96 $ | -3.471 $ | -60.0 |
| Anti-scam (todas) | 842 | 17.2 % | 54 % | 16.6 % | -1898.32 $ | -1957.82 $ | -2.325 $ | -19.8 |
| **Anti-scam desde 17/12 17:00** | 823 | 17.0 % | 54 % | 16.6 % | -1876.13 $ | -1934.75 $ | -2.351 $ | -19.8 |
| Rechazadas por anti-scam | 1689 | 12.4 % | 79 % | 16.4 % | -6601.44 $ | -6617.39 $ | -3.918 $ | -67.4 |
| **Anti-scam v2 desde 17/12 18:50** | 577 | 16.6 % | 50 % | 15.3 % | -1247.81 $ | -1287.77 $ | -2.232 $ | -14.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 1894 | 13.3 % | 77 % | 17.1 % | -7088.28 $ | -7121.68 $ | -3.760 $ | -65.9 |

Cierres: liquidez desaparecida (rug): 1763, stop -30 %: 544, TP hecho; resto al stop: 116, cierre a las 24h: 108

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), Max (+17.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 364 | 11.0 % | 69 % | -1178.95 $ | -1205.71 $ | -3.312 $ | -26.5 |
| Azar + anti-scam v1 · plan | 336 | 11.9 % | 69 % | -1046.14 $ | -1072.03 $ | -3.191 $ | -24.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1174 | 19.9 % | 58 % | -2801.75 $ | -2845.81 $ | -2.424 $ | -19.1 |
| 20 holders + anti-scam v2 · plan | 506 | 16.0 % | 46 % | -969.45 $ | -1002.34 $ | -1.981 $ | -12.8 |
| Control sin filtro · plan | 1005 | 0.8 % | 30 % | -4136.21 $ | -4188.12 $ | -4.167 $ | -56.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 13 · confluencia 110

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 267 | 22.5 % | 40 % | -242.52 $ | -261.13 $ | -0.978 $ | -5.2 |
| Copia top semanal · espejo | 263 | 23.2 % | 42 % | -247.18 $ | -265.34 $ | -1.009 $ | -4.7 |
| Copia backtest+ · plan | 27 | 22.2 % | 25 % | -3.77 $ | -5.92 $ | -0.219 $ | -0.3 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 237 | 23.6 % | 46 % | -253.89 $ | -269.85 $ | -1.139 $ | -5.7 |
| Copia con 2+ traders vigilados · plan | 17 | 29.4 % | 38 % | -7.01 $ | -7.83 $ | -0.460 $ | -0.6 |
| Copia anti-scam v2 · plan | 238 | 22.7 % | 40 % | -212.77 $ | -228.83 $ | -0.961 $ | -5.2 |
| Copia anti-scam v2 · espejo | 234 | 23.9 % | 43 % | -212.29 $ | -228.02 $ | -0.974 $ | -4.5 |
| Confluencia anti-scam v2 · plan | 3383 | 14.9 % | 33 % | -4670.04 $ | -4931.57 $ | -1.458 $ | -21.2 |
| Confluencia (3+ top) · plan | 4059 | 14.7 % | 34 % | -5907.38 $ | -6217.91 $ | -1.532 $ | -24.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 19. Con backtest positivo (copia a 60 s, 7 días): CryptoHood55 (+14 %), Flipper_Ethh (+19 %), mistxyz (+15 %)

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
| plan actual (−30 %, mitad a 2x) | +3.88 $ · 11 % (nec. 5 %) · t +0.6 · 1978 | -1.42 $ · 18 % (nec. 47 %) · t -10.8 · 558 | -2.13 $ · 11 % (nec. 42 %) · t -10.7 · 620 | -1.03 $ · 16 % (nec. 37 %) · t -20.3 · 2572 | -0.90 $ · 22 % (nec. 45 %) · t -6.3 · 219 | -2.89 $ · 11 % (nec. 70 %) · t -22.0 · 310 | -2.16 $ · 11 % (nec. 56 %) · t -26.0 · 1030 | -0.54 $ · 6 % (nec. 34 %) · t -4.9 · 89 |
| todo a +20 %, stop −30 % | -0.93 $ · 65 % (nec. 86 %) · t -17.8 · 1978 | -0.66 $ · 58 % (nec. 81 %) · t -9.5 · 558 | -0.74 $ · 66 % (nec. 84 %) · t -8.7 · 620 | -0.79 $ · 44 % (nec. 77 %) · t -28.9 · 2572 | -0.71 $ · 47 % (nec. 76 %) · t -7.9 · 219 | -1.09 $ · 59 % (nec. 87 %) · t -8.5 · 310 | -1.21 $ · 50 % (nec. 83 %) · t -16.8 · 1030 | -0.54 $ · 9 % (nec. 56 %) · t -5.3 · 89 |
| todo a +30 %, stop −20 % | -1.15 $ · 50 % (nec. 76 %) · t -19.5 · 1978 | -0.69 $ · 41 % (nec. 65 %) · t -9.4 · 558 | -0.76 $ · 53 % (nec. 72 %) · t -8.1 · 620 | -0.75 $ · 29 % (nec. 59 %) · t -28.3 · 2572 | -0.71 $ · 28 % (nec. 58 %) · t -9.1 · 219 | -1.27 $ · 45 % (nec. 76 %) · t -9.0 · 310 | -1.19 $ · 42 % (nec. 73 %) · t -15.4 · 1030 | -0.54 $ · 7 % (nec. 47 %) · t -5.3 · 89 |
| todo a +50 %, stop −30 % | -1.62 $ · 39 % (nec. 67 %) · t -22.7 · 1978 | -0.74 $ · 38 % (nec. 55 %) · t -7.5 · 558 | -1.07 $ · 44 % (nec. 63 %) · t -8.8 · 620 | -0.85 $ · 27 % (nec. 49 %) · t -23.7 · 2572 | -0.64 $ · 33 % (nec. 51 %) · t -5.2 · 219 | -1.60 $ · 35 % (nec. 66 %) · t -9.8 · 310 | -1.26 $ · 38 % (nec. 63 %) · t -13.8 · 1030 | -0.52 $ · 7 % (nec. 33 %) · t -4.6 · 89 |
| mitad a +30 %, resto a 2x o a 0 % | -1.64 $ · 34 % (nec. 68 %) · t -26.7 · 1978 | -0.85 $ · 45 % (nec. 71 %) · t -9.9 · 558 | -1.03 $ · 42 % (nec. 64 %) · t -9.4 · 620 | -0.85 $ · 36 % (nec. 67 %) · t -26.2 · 2572 | -0.76 $ · 38 % (nec. 65 %) · t -7.0 · 219 | -1.88 $ · 29 % (nec. 74 %) · t -13.7 · 310 | -1.23 $ · 36 % (nec. 62 %) · t -14.0 · 1030 | -0.52 $ · 7 % (nec. 32 %) · t -4.4 · 89 |
| salir a los 30 min (stop −30 %) | +92.79 $ · 10 % (nec. 0 %) · t +1.9 · 1978 | -1.42 $ · 16 % (nec. 42 %) · t -11.0 · 558 | +51.79 $ · 9 % (nec. 1 %) · t +0.9 · 620 | -0.81 $ · 16 % (nec. 31 %) · t -12.6 · 2572 | -0.59 $ · 23 % (nec. 45 %) · t -4.9 · 219 | -2.91 $ · 10 % (nec. 77 %) · t -21.1 · 310 | -2.92 $ · 9 % (nec. 59 %) · t -33.6 · 1030 | -0.54 $ · 1 % (nec. 76 %) · t -5.6 · 89 |
| mitad a 2x, resto trailing 40 % | +33.12 $ · 14 % (nec. 1 %) · t +2.0 · 1978 | -1.19 $ · 19 % (nec. 39 %) · t -10.0 · 558 | +14.05 $ · 15 % (nec. 3 %) · t +0.9 · 620 | -0.92 $ · 16 % (nec. 33 %) · t -18.4 · 2572 | -0.80 $ · 23 % (nec. 41 %) · t -5.6 · 219 | -2.80 $ · 11 % (nec. 60 %) · t -19.7 · 310 | +57.44 $ · 13 % (nec. 1 %) · t +1.4 · 1030 | -0.51 $ · 6 % (nec. 25 %) · t -4.1 · 89 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
