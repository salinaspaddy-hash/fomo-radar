# Prueba en papel del radar

Actualizado: 2026-12-30 16:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2533** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2533 | 14.1 % | 69 % | 16.5 % | -8498.96 $ | -8574.67 $ | -3.385 $ | -59.4 |
| Alertas de explosión | 1659 | 11.4 % | 70 % | 15.0 % | -6049.63 $ | -6097.38 $ | -3.675 $ | -55.1 |
| Momentum | 836 | 18.5 % | 67 % | 20.0 % | -2427.77 $ | -2455.14 $ | -2.937 $ | -27.6 |
| Smart money | 38 | 34.2 % | 57 % | 7.9 % | -21.56 $ | -22.15 $ | -0.583 $ | -2.1 |
| Filtro ENTRAR YA | 160 | 17.5 % | 52 % | 20.6 % | -332.08 $ | -346.25 $ | -2.164 $ | -8.2 |
| Sin filtro ENTRAR YA | 2373 | 13.9 % | 70 % | 16.3 % | -8166.88 $ | -8228.43 $ | -3.468 $ | -59.9 |
| Anti-scam (todas) | 842 | 17.2 % | 54 % | 16.6 % | -1898.32 $ | -1957.82 $ | -2.325 $ | -19.8 |
| **Anti-scam desde 17/12 17:00** | 823 | 17.0 % | 54 % | 16.6 % | -1876.13 $ | -1934.75 $ | -2.351 $ | -19.8 |
| Rechazadas por anti-scam | 1691 | 12.5 % | 79 % | 16.5 % | -6600.64 $ | -6616.85 $ | -3.913 $ | -67.3 |
| **Anti-scam v2 desde 17/12 18:50** | 577 | 16.6 % | 50 % | 15.3 % | -1247.81 $ | -1287.77 $ | -2.232 $ | -14.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 1896 | 13.3 % | 77 % | 17.2 % | -7087.47 $ | -7121.15 $ | -3.756 $ | -65.8 |

Cierres: liquidez desaparecida (rug): 1763, stop -30 %: 544, TP hecho; resto al stop: 118, cierre a las 24h: 108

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
| 20 holders · plan | 1177 | 20.0 % | 58 % | -2811.34 $ | -2855.53 $ | -2.426 $ | -19.1 |
| 20 holders + anti-scam v2 · plan | 507 | 16.2 % | 46 % | -968.84 $ | -1001.86 $ | -1.976 $ | -12.8 |
| Control sin filtro · plan | 1005 | 0.8 % | 30 % | -4136.21 $ | -4188.12 $ | -4.167 $ | -56.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 13 · confluencia 111

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 267 | 22.5 % | 40 % | -242.52 $ | -261.13 $ | -0.978 $ | -5.2 |
| Copia top semanal · espejo | 264 | 23.1 % | 41 % | -247.79 $ | -266.08 $ | -1.008 $ | -4.7 |
| Copia backtest+ · plan | 27 | 22.2 % | 25 % | -3.77 $ | -5.92 $ | -0.219 $ | -0.3 |
| Copia backtest+ · espejo | 27 | 18.5 % | 17 % | +6.10 $ | +3.77 $ | +0.140 $ | +0.1 |
| Copia resto del top · espejo | 237 | 23.6 % | 46 % | -253.89 $ | -269.85 $ | -1.139 $ | -5.7 |
| Copia con 2+ traders vigilados · plan | 17 | 29.4 % | 38 % | -7.01 $ | -7.83 $ | -0.460 $ | -0.6 |
| Copia anti-scam v2 · plan | 238 | 22.7 % | 40 % | -212.77 $ | -228.83 $ | -0.961 $ | -5.2 |
| Copia anti-scam v2 · espejo | 235 | 23.8 % | 43 % | -212.90 $ | -228.75 $ | -0.973 $ | -4.5 |
| Confluencia anti-scam v2 · plan | 3385 | 14.9 % | 33 % | -4674.34 $ | -4935.96 $ | -1.458 $ | -21.2 |
| Confluencia (3+ top) · plan | 4061 | 14.7 % | 34 % | -5911.68 $ | -6222.29 $ | -1.532 $ | -24.9 |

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
| plan actual (−30 %, mitad a 2x) | +3.88 $ · 11 % (nec. 5 %) · t +0.6 · 1979 | -1.42 $ · 18 % (nec. 47 %) · t -10.8 · 559 | -2.13 $ · 11 % (nec. 42 %) · t -10.7 · 621 | -1.03 $ · 16 % (nec. 37 %) · t -20.0 · 2576 | -0.89 $ · 23 % (nec. 45 %) · t -6.2 · 221 | -2.89 $ · 11 % (nec. 70 %) · t -22.0 · 310 | -2.16 $ · 11 % (nec. 56 %) · t -26.1 · 1031 | -0.54 $ · 6 % (nec. 34 %) · t -4.9 · 90 |
| todo a +20 %, stop −30 % | -0.93 $ · 65 % (nec. 86 %) · t -17.8 · 1979 | -0.66 $ · 58 % (nec. 81 %) · t -9.5 · 559 | -0.74 $ · 66 % (nec. 84 %) · t -8.7 · 621 | -0.79 $ · 44 % (nec. 77 %) · t -28.8 · 2576 | -0.70 $ · 47 % (nec. 76 %) · t -7.9 · 221 | -1.09 $ · 59 % (nec. 87 %) · t -8.5 · 310 | -1.21 $ · 50 % (nec. 83 %) · t -16.8 · 1031 | -0.54 $ · 9 % (nec. 56 %) · t -5.3 · 90 |
| todo a +30 %, stop −20 % | -1.15 $ · 50 % (nec. 76 %) · t -19.6 · 1979 | -0.69 $ · 41 % (nec. 65 %) · t -9.4 · 559 | -0.76 $ · 53 % (nec. 72 %) · t -8.1 · 621 | -0.75 $ · 29 % (nec. 59 %) · t -28.2 · 2576 | -0.71 $ · 28 % (nec. 58 %) · t -9.1 · 221 | -1.27 $ · 45 % (nec. 76 %) · t -9.0 · 310 | -1.19 $ · 42 % (nec. 73 %) · t -15.4 · 1031 | -0.54 $ · 7 % (nec. 47 %) · t -5.3 · 90 |
| todo a +50 %, stop −30 % | -1.62 $ · 39 % (nec. 67 %) · t -22.7 · 1979 | -0.73 $ · 38 % (nec. 55 %) · t -7.4 · 559 | -1.06 $ · 44 % (nec. 63 %) · t -8.8 · 621 | -0.85 $ · 27 % (nec. 49 %) · t -23.5 · 2576 | -0.63 $ · 33 % (nec. 50 %) · t -5.1 · 221 | -1.60 $ · 35 % (nec. 66 %) · t -9.8 · 310 | -1.26 $ · 38 % (nec. 62 %) · t -13.8 · 1031 | -0.52 $ · 7 % (nec. 32 %) · t -4.6 · 90 |
| mitad a +30 %, resto a 2x o a 0 % | -1.64 $ · 34 % (nec. 68 %) · t -26.7 · 1979 | -0.85 $ · 45 % (nec. 71 %) · t -9.9 · 559 | -1.03 $ · 42 % (nec. 64 %) · t -9.4 · 621 | -0.85 $ · 36 % (nec. 67 %) · t -26.2 · 2576 | -0.75 $ · 38 % (nec. 64 %) · t -6.8 · 221 | -1.88 $ · 29 % (nec. 74 %) · t -13.7 · 310 | -1.23 $ · 36 % (nec. 62 %) · t -14.0 · 1031 | -0.51 $ · 7 % (nec. 32 %) · t -4.4 · 90 |
| salir a los 30 min (stop −30 %) | +92.74 $ · 10 % (nec. 0 %) · t +1.9 · 1979 | -1.42 $ · 16 % (nec. 42 %) · t -11.0 · 559 | +51.71 $ · 9 % (nec. 1 %) · t +0.9 · 621 | -0.81 $ · 16 % (nec. 31 %) · t -12.6 · 2576 | -0.59 $ · 24 % (nec. 45 %) · t -5.0 · 221 | -2.91 $ · 10 % (nec. 77 %) · t -21.1 · 310 | -2.92 $ · 9 % (nec. 59 %) · t -33.6 · 1031 | -0.53 $ · 1 % (nec. 75 %) · t -5.6 · 90 |
| mitad a 2x, resto trailing 40 % | +33.10 $ · 14 % (nec. 1 %) · t +2.0 · 1979 | -1.19 $ · 19 % (nec. 39 %) · t -10.1 · 559 | +14.03 $ · 15 % (nec. 3 %) · t +0.9 · 621 | -0.92 $ · 16 % (nec. 32 %) · t -18.3 · 2576 | -0.78 $ · 23 % (nec. 41 %) · t -5.5 · 221 | -2.80 $ · 11 % (nec. 60 %) · t -19.7 · 310 | +57.38 $ · 13 % (nec. 1 %) · t +1.4 · 1031 | -0.51 $ · 6 % (nec. 25 %) · t -4.2 · 90 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
