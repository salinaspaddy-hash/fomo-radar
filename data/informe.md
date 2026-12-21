# Prueba en papel del radar

Actualizado: 2026-12-21 21:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **974** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 974 | 10.7 % | 71 % | 12.3 % | -3560.81 $ | -3588.91 $ | -3.685 $ | -46.2 |
| Alertas de explosión | 644 | 8.4 % | 75 % | 10.9 % | -2559.84 $ | -2575.31 $ | -3.999 $ | -47.4 |
| Momentum | 320 | 15.0 % | 66 % | 15.6 % | -988.63 $ | -1001.04 $ | -3.128 $ | -18.8 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 53 | 15.1 % | 45 % | 17.0 % | -118.98 $ | -123.21 $ | -2.325 $ | -3.9 |
| Sin filtro ENTRAR YA | 921 | 10.4 % | 74 % | 12.1 % | -3441.83 $ | -3465.70 $ | -3.763 $ | -49.2 |
| Anti-scam (todas) | 366 | 14.8 % | 61 % | 13.9 % | -993.67 $ | -1016.75 $ | -2.778 $ | -18.3 |
| **Anti-scam desde 17/12 17:00** | 347 | 14.1 % | 62 % | 13.8 % | -971.47 $ | -993.68 $ | -2.864 $ | -18.7 |
| Rechazadas por anti-scam | 608 | 8.2 % | 81 % | 11.3 % | -2567.14 $ | -2572.16 $ | -4.231 $ | -51.8 |
| **Anti-scam v2 desde 17/12 18:50** | 246 | 14.6 % | 61 % | 13.4 % | -672.27 $ | -688.49 $ | -2.799 $ | -14.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 668 | 9.0 % | 78 % | 12.3 % | -2724.86 $ | -2734.67 $ | -4.094 $ | -49.7 |

Cierres: liquidez desaparecida (rug): 682, stop -30 %: 221, cierre a las 24h: 37, TP hecho; resto al stop: 34

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), e/opt (+5.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 107 | 15.0 % | 72 % | -334.76 $ | -342.67 $ | -3.202 $ | -12.8 |
| Azar + anti-scam v1 · plan | 93 | 17.2 % | 71 % | -268.40 $ | -275.80 $ | -2.966 $ | -10.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 391 | 18.9 % | 68 % | -1166.42 $ | -1177.33 $ | -3.011 $ | -17.8 |
| 20 holders + anti-scam v2 · plan | 149 | 19.5 % | 57 % | -354.01 $ | -362.47 $ | -2.433 $ | -8.7 |
| Control sin filtro · plan | 192 | 0.0 % | – | -786.76 $ | -797.20 $ | -4.152 $ | -29.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 16 · confluencia 100

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 46 | 19.6 % | 48 % | -49.71 $ | -52.82 $ | -1.148 $ | -3.1 |
| Copia top semanal · espejo | 46 | 23.9 % | 38 % | -29.67 $ | -32.81 $ | -0.713 $ | -1.3 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 44 | 25.0 % | 39 % | -28.63 $ | -31.52 $ | -0.716 $ | -1.2 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 40 | 15.0 % | 39 % | -47.95 $ | -50.43 $ | -1.261 $ | -3.0 |
| Copia anti-scam v2 · espejo | 40 | 17.5 % | 48 % | -49.26 $ | -51.50 $ | -1.288 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 1059 | 14.9 % | 30 % | -1361.90 $ | -1446.70 $ | -1.366 $ | -9.5 |
| Confluencia (3+ top) · plan | 1222 | 14.2 % | 30 % | -1695.32 $ | -1792.21 $ | -1.467 $ | -11.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.49 $ · 6 % (nec. 66 %) · t -31.6 · 509 | -1.66 $ · 23 % (nec. 57 %) · t -5.5 · 113 | -2.72 $ · 9 % (nec. 54 %) · t -11.9 · 175 | -0.95 $ · 17 % (nec. 33 %) · t -5.9 · 444 | -0.81 $ · 24 % (nec. 44 %) · t -1.9 · 25 | -3.36 $ · 9 % (nec. 79 %) · t -12.7 · 70 | -3.00 $ · 6 % (nec. 69 %) · t -20.9 · 280 | -0.58 $ · 10 % (nec. 42 %) · t -2.1 · 21 |
| todo a +20 %, stop −30 % | -1.37 $ · 59 % (nec. 87 %) · t -12.0 · 509 | -0.93 $ · 57 % (nec. 84 %) · t -5.0 · 113 | -0.87 $ · 65 % (nec. 86 %) · t -5.1 · 175 | -0.84 $ · 47 % (nec. 79 %) · t -11.4 · 444 | -0.53 $ · 52 % (nec. 75 %) · t -2.2 · 25 | -0.93 $ · 69 % (nec. 89 %) · t -3.3 · 70 | -1.75 $ · 47 % (nec. 86 %) · t -11.3 · 280 | -0.65 $ · 10 % (nec. 68 %) · t -2.6 · 21 |
| todo a +30 %, stop −20 % | -1.66 $ · 46 % (nec. 78 %) · t -13.1 · 509 | -1.06 $ · 39 % (nec. 70 %) · t -5.3 · 113 | -0.96 $ · 53 % (nec. 75 %) · t -5.0 · 175 | -0.85 $ · 30 % (nec. 62 %) · t -11.7 · 444 | -0.36 $ · 40 % (nec. 55 %) · t -1.5 · 25 | -1.18 $ · 54 % (nec. 79 %) · t -3.7 · 70 | -1.72 $ · 40 % (nec. 77 %) · t -10.5 · 280 | -0.60 $ · 10 % (nec. 55 %) · t -2.4 · 21 |
| todo a +50 %, stop −30 % | -2.12 $ · 35 % (nec. 68 %) · t -14.6 · 509 | -1.02 $ · 38 % (nec. 59 %) · t -4.1 · 113 | -1.26 $ · 43 % (nec. 65 %) · t -5.3 · 175 | -0.97 $ · 27 % (nec. 51 %) · t -10.4 · 444 | -0.46 $ · 40 % (nec. 54 %) · t -1.3 · 25 | -1.79 $ · 39 % (nec. 70 %) · t -4.9 · 70 | -1.93 $ · 34 % (nec. 67 %) · t -10.3 · 280 | -0.58 $ · 10 % (nec. 41 %) · t -2.1 · 21 |
| mitad a +30 %, resto a 2x o a 0 % | -2.21 $ · 27 % (nec. 69 %) · t -17.8 · 509 | -1.14 $ · 42 % (nec. 71 %) · t -5.1 · 113 | -1.34 $ · 38 % (nec. 65 %) · t -6.3 · 175 | -0.94 $ · 37 % (nec. 68 %) · t -11.0 · 444 | -0.59 $ · 52 % (nec. 79 %) · t -2.4 · 25 | -2.03 $ · 29 % (nec. 73 %) · t -6.7 · 70 | -1.87 $ · 30 % (nec. 64 %) · t -10.4 · 280 | -0.54 $ · 10 % (nec. 35 %) · t -1.9 · 21 |
| salir a los 30 min (stop −30 %) | -4.02 $ · 5 % (nec. 49 %) · t -33.2 · 509 | -1.56 $ · 16 % (nec. 36 %) · t -3.8 · 113 | -3.41 $ · 7 % (nec. 40 %) · t -12.0 · 175 | -0.74 $ · 17 % (nec. 29 %) · t -3.3 · 444 | -0.48 $ · 28 % (nec. 59 %) · t -2.4 · 25 | -3.77 $ · 4 % (nec. 86 %) · t -14.9 · 70 | -3.91 $ · 4 % (nec. 82 %) · t -32.9 · 280 | -0.58 $ · 0 % · t -2.5 · 21 |
| mitad a 2x, resto trailing 40 % | -3.21 $ · 9 % (nec. 47 %) · t -23.1 · 509 | -1.16 $ · 24 % (nec. 41 %) · t -3.5 · 113 | -2.42 $ · 12 % (nec. 42 %) · t -9.6 · 175 | -0.92 $ · 17 % (nec. 32 %) · t -6.1 · 444 | -0.94 $ · 24 % (nec. 51 %) · t -2.8 · 25 | -3.36 $ · 9 % (nec. 79 %) · t -12.7 · 70 | -2.85 $ · 8 % (nec. 52 %) · t -17.2 · 280 | -0.55 $ · 10 % (nec. 36 %) · t -1.9 · 21 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
