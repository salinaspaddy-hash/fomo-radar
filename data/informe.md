# Prueba en papel del radar

Actualizado: 2026-12-21 14:17 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **911** · abiertas: **14**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 911 | 10.4 % | 71 % | 12.1 % | -3331.07 $ | -3357.56 $ | -3.686 $ | -44.7 |
| Alertas de explosión | 599 | 8.0 % | 75 % | 10.5 % | -2385.80 $ | -2400.22 $ | -4.007 $ | -46.2 |
| Momentum | 302 | 14.9 % | 66 % | 15.6 % | -932.91 $ | -944.78 $ | -3.128 $ | -18.1 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 51 | 13.7 % | 42 % | 15.7 % | -115.10 $ | -119.13 $ | -2.336 $ | -3.8 |
| Sin filtro ENTRAR YA | 860 | 10.2 % | 74 % | 11.9 % | -3215.96 $ | -3238.43 $ | -3.766 $ | -47.7 |
| Anti-scam (todas) | 350 | 14.3 % | 60 % | 13.4 % | -958.84 $ | -980.73 $ | -2.802 $ | -17.9 |
| **Anti-scam desde 17/12 17:00** | 331 | 13.6 % | 61 % | 13.3 % | -936.64 $ | -957.66 $ | -2.893 $ | -18.4 |
| Rechazadas por anti-scam | 561 | 8.0 % | 82 % | 11.2 % | -2372.22 $ | -2376.83 $ | -4.237 $ | -50.4 |
| **Anti-scam v2 desde 17/12 18:50** | 232 | 14.2 % | 60 % | 12.9 % | -642.37 $ | -657.58 $ | -2.834 $ | -14.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 619 | 8.7 % | 78 % | 12.1 % | -2525.02 $ | -2534.22 $ | -4.094 $ | -48.2 |

Cierres: liquidez desaparecida (rug): 633, stop -30 %: 212, cierre a las 24h: 36, TP hecho; resto al stop: 30

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), e/opt (+5.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 93 | 17.2 % | 71 % | -272.81 $ | -279.88 $ | -3.010 $ | -10.8 |
| Azar + anti-scam v1 · plan | 80 | 20.0 % | 70 % | -211.55 $ | -218.12 $ | -2.726 $ | -8.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 356 | 18.5 % | 66 % | -1075.81 $ | -1085.36 $ | -3.049 $ | -16.9 |
| 20 holders + anti-scam v2 · plan | 134 | 19.4 % | 56 % | -325.67 $ | -333.15 $ | -2.486 $ | -8.2 |
| Control sin filtro · plan | 169 | 0.0 % | – | -693.41 $ | -702.80 $ | -4.159 $ | -28.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 89

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 35 | 22.9 % | 47 % | -32.39 $ | -34.41 $ | -0.983 $ | -2.1 |
| Copia top semanal · espejo | 37 | 27.0 % | 57 % | -38.70 $ | -40.92 $ | -1.106 $ | -2.6 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 35 | 28.6 % | 58 % | -37.66 $ | -39.63 $ | -1.132 $ | -2.5 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 30 | 16.7 % | 38 % | -32.42 $ | -33.94 $ | -1.131 $ | -2.1 |
| Copia anti-scam v2 · espejo | 32 | 21.9 % | 51 % | -38.74 $ | -40.44 $ | -1.264 $ | -2.6 |
| Confluencia anti-scam v2 · plan | 990 | 15.2 % | 30 % | -1259.56 $ | -1338.76 $ | -1.352 $ | -9.0 |
| Confluencia (3+ top) · plan | 1143 | 14.4 % | 30 % | -1571.37 $ | -1662.12 $ | -1.454 $ | -10.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 8. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.55 $ · 6 % (nec. 64 %) · t -30.0 · 452 | -1.73 $ · 22 % (nec. 55 %) · t -5.1 · 97 | -2.73 $ · 10 % (nec. 53 %) · t -10.9 · 157 | -0.88 $ · 17 % (nec. 31 %) · t -4.9 · 386 | -0.72 $ · 26 % (nec. 44 %) · t -1.5 · 23 | -3.14 $ · 10 % (nec. 79 %) · t -10.8 · 60 | -3.02 $ · 6 % (nec. 68 %) · t -19.4 · 248 | -0.69 $ · 6 % (nec. 95 %) · t -2.4 · 17 |
| todo a +20 %, stop −30 % | -1.33 $ · 61 % (nec. 87 %) · t -10.9 · 452 | -1.03 $ · 56 % (nec. 85 %) · t -4.9 · 97 | -0.75 $ · 69 % (nec. 86 %) · t -4.2 · 157 | -0.88 $ · 46 % (nec. 79 %) · t -11.2 · 386 | -0.42 $ · 57 % (nec. 75 %) · t -1.7 · 23 | -0.79 $ · 70 % (nec. 88 %) · t -2.8 · 60 | -1.75 $ · 48 % (nec. 86 %) · t -10.5 · 248 | -0.69 $ · 6 % (nec. 95 %) · t -2.4 · 17 |
| todo a +30 %, stop −20 % | -1.65 $ · 47 % (nec. 79 %) · t -12.2 · 452 | -1.20 $ · 37 % (nec. 71 %) · t -5.4 · 97 | -0.83 $ · 57 % (nec. 75 %) · t -4.1 · 157 | -0.86 $ · 29 % (nec. 61 %) · t -11.3 · 386 | -0.28 $ · 43 % (nec. 55 %) · t -1.1 · 23 | -1.03 $ · 55 % (nec. 78 %) · t -3.1 · 60 | -1.71 $ · 41 % (nec. 77 %) · t -9.7 · 248 | -0.69 $ · 6 % (nec. 95 %) · t -2.4 · 17 |
| todo a +50 %, stop −30 % | -2.18 $ · 35 % (nec. 68 %) · t -14.1 · 452 | -1.25 $ · 35 % (nec. 60 %) · t -4.6 · 97 | -1.17 $ · 46 % (nec. 66 %) · t -4.6 · 157 | -0.93 $ · 27 % (nec. 51 %) · t -9.4 · 386 | -0.34 $ · 43 % (nec. 54 %) · t -0.9 · 23 | -1.83 $ · 37 % (nec. 70 %) · t -4.7 · 60 | -1.89 $ · 36 % (nec. 67 %) · t -9.3 · 248 | -0.69 $ · 6 % (nec. 95 %) · t -2.4 · 17 |
| mitad a +30 %, resto a 2x o a 0 % | -2.23 $ · 27 % (nec. 68 %) · t -16.8 · 452 | -1.24 $ · 39 % (nec. 69 %) · t -4.9 · 97 | -1.24 $ · 39 % (nec. 65 %) · t -5.5 · 157 | -0.95 $ · 35 % (nec. 66 %) · t -10.4 · 386 | -0.49 $ · 57 % (nec. 79 %) · t -1.9 · 23 | -1.84 $ · 32 % (nec. 73 %) · t -5.7 · 60 | -1.84 $ · 32 % (nec. 65 %) · t -9.5 · 248 | -0.69 $ · 6 % (nec. 95 %) · t -2.4 · 17 |
| salir a los 30 min (stop −30 %) | -4.08 $ · 4 % (nec. 47 %) · t -31.4 · 452 | -1.71 $ · 14 % (nec. 35 %) · t -3.7 · 97 | -3.43 $ · 8 % (nec. 41 %) · t -11.0 · 157 | -0.67 $ · 17 % (nec. 27 %) · t -2.6 · 386 | -0.43 $ · 30 % (nec. 58 %) · t -2.1 · 23 | -3.54 $ · 5 % (nec. 86 %) · t -12.4 · 60 | -4.00 $ · 4 % (nec. 81 %) · t -32.0 · 248 | -0.65 $ · 0 % · t -2.3 · 17 |
| mitad a 2x, resto trailing 40 % | -3.29 $ · 8 % (nec. 46 %) · t -22.2 · 452 | -1.26 $ · 23 % (nec. 40 %) · t -3.4 · 97 | -2.41 $ · 13 % (nec. 43 %) · t -8.8 · 157 | -0.87 $ · 17 % (nec. 31 %) · t -5.2 · 386 | -0.87 $ · 26 % (nec. 51 %) · t -2.4 · 23 | -3.14 $ · 10 % (nec. 79 %) · t -10.8 · 60 | -2.85 $ · 8 % (nec. 51 %) · t -15.7 · 248 | -0.69 $ · 6 % (nec. 95 %) · t -2.4 · 17 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
