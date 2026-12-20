# Prueba en papel del radar

Actualizado: 2026-12-20 13:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **696** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 696 | 9.6 % | 73 % | 10.6 % | -2594.49 $ | -2615.46 $ | -3.758 $ | -43.1 |
| Alertas de explosión | 452 | 7.3 % | 74 % | 9.3 % | -1824.92 $ | -1835.97 $ | -4.062 $ | -41.4 |
| Momentum | 234 | 13.7 % | 70 % | 13.7 % | -757.21 $ | -766.93 $ | -3.277 $ | -19.6 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 46 | 10.9 % | 68 % | 13.0 % | -131.05 $ | -134.77 $ | -2.930 $ | -9.0 |
| Sin filtro ENTRAR YA | 650 | 9.5 % | 73 % | 10.5 % | -2463.44 $ | -2480.69 $ | -3.816 $ | -42.4 |
| Anti-scam (todas) | 289 | 13.1 % | 65 % | 12.5 % | -831.90 $ | -849.75 $ | -2.940 $ | -19.6 |
| **Anti-scam desde 17/12 17:00** | 270 | 12.2 % | 66 % | 12.2 % | -809.70 $ | -826.69 $ | -3.062 $ | -20.7 |
| Rechazadas por anti-scam | 407 | 7.1 % | 81 % | 9.3 % | -1762.59 $ | -1765.70 $ | -4.338 $ | -46.0 |
| **Anti-scam v2 desde 17/12 18:50** | 180 | 12.8 % | 68 % | 11.7 % | -541.60 $ | -553.54 $ | -3.075 $ | -17.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 456 | 7.9 % | 77 % | 10.5 % | -1889.21 $ | -1896.16 $ | -4.158 $ | -42.9 |

Cierres: liquidez desaparecida (rug): 475, stop -30 %: 170, cierre a las 24h: 28, TP hecho; resto al stop: 23

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts), MISANTHROPIC (+4.52 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 65 | 16.9 % | 70 % | -189.68 $ | -194.61 $ | -2.994 $ | -8.9 |
| Azar + anti-scam v1 · plan | 55 | 20.0 % | 69 % | -138.68 $ | -143.23 $ | -2.604 $ | -7.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 222 | 19.8 % | 67 % | -648.82 $ | -654.69 $ | -2.949 $ | -12.1 |
| 20 holders + anti-scam v2 · plan | 81 | 19.8 % | 56 % | -195.28 $ | -199.97 $ | -2.469 $ | -6.1 |
| Control sin filtro · plan | 72 | 0.0 % | – | -281.22 $ | -285.58 $ | -3.966 $ | -16.3 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 98

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 25 | 20.0 % | 73 % | -34.81 $ | -36.41 $ | -1.457 $ | -4.3 |
| Copia top semanal · espejo | 23 | 34.8 % | 73 % | -22.13 $ | -23.71 $ | -1.031 $ | -2.4 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 21 | 38.1 % | 75 % | -21.08 $ | -22.42 $ | -1.068 $ | -2.3 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 20 | 10.0 % | 58 % | -34.84 $ | -35.94 $ | -1.797 $ | -4.7 |
| Copia anti-scam v2 · espejo | 18 | 27.8 % | 67 % | -22.16 $ | -23.23 $ | -1.290 $ | -2.4 |
| Confluencia anti-scam v2 · plan | 725 | 12.4 % | 30 % | -1106.61 $ | -1162.93 $ | -1.604 $ | -9.8 |
| Confluencia (3+ top) · plan | 840 | 12.4 % | 31 % | -1313.10 $ | -1378.05 $ | -1.641 $ | -10.6 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 10. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.92 $ · 3 % (nec. 75 %) · t -31.8 · 268 | -2.46 $ · 14 % (nec. 69 %) · t -7.7 · 50 | -3.26 $ · 5 % (nec. 70 %) · t -14.1 · 98 | -0.86 $ · 17 % (nec. 29 %) · t -2.4 · 137 | -0.98 $ · 27 % (nec. 58 %) · t -1.9 · 11 | -3.61 $ · 6 % (nec. 79 %) · t -9.5 · 33 | -3.19 $ · 4 % (nec. 63 %) · t -15.3 · 142 | -0.61 $ · 0 % · t – · 2 |
| todo a +20 %, stop −30 % | -1.41 $ · 60 % (nec. 88 %) · t -8.7 · 268 | -1.72 $ · 42 % (nec. 86 %) · t -5.3 · 50 | -1.04 $ · 65 % (nec. 87 %) · t -4.2 · 98 | -1.07 $ · 39 % (nec. 79 %) · t -7.8 · 137 | -0.30 $ · 64 % (nec. 76 %) · t -0.8 · 11 | -0.63 $ · 76 % (nec. 89 %) · t -1.6 · 33 | -2.03 $ · 44 % (nec. 86 %) · t -8.9 · 142 | -0.61 $ · 0 % · t – · 2 |
| todo a +30 %, stop −20 % | -1.82 $ · 45 % (nec. 79 %) · t -10.2 · 268 | -1.89 $ · 24 % (nec. 73 %) · t -5.9 · 50 | -1.17 $ · 53 % (nec. 77 %) · t -4.2 · 98 | -1.02 $ · 25 % (nec. 62 %) · t -7.7 · 137 | -0.05 $ · 55 % (nec. 56 %) · t -0.1 · 11 | -1.03 $ · 58 % (nec. 79 %) · t -2.2 · 33 | -2.01 $ · 38 % (nec. 78 %) · t -8.3 · 142 | -0.61 $ · 0 % · t – · 2 |
| todo a +50 %, stop −30 % | -2.43 $ · 33 % (nec. 69 %) · t -12.1 · 268 | -1.70 $ · 30 % (nec. 62 %) · t -4.3 · 50 | -1.42 $ · 46 % (nec. 68 %) · t -4.1 · 98 | -1.02 $ · 26 % (nec. 52 %) · t -6.0 · 137 | -0.41 $ · 45 % (nec. 58 %) · t -0.8 · 11 | -2.02 $ · 36 % (nec. 70 %) · t -3.7 · 33 | -2.04 $ · 35 % (nec. 68 %) · t -7.4 · 142 | -0.61 $ · 0 % · t – · 2 |
| mitad a +30 %, resto a 2x o a 0 % | -2.51 $ · 23 % (nec. 69 %) · t -14.9 · 268 | -1.94 $ · 30 % (nec. 74 %) · t -5.4 · 50 | -1.61 $ · 37 % (nec. 67 %) · t -5.4 · 98 | -1.09 $ · 32 % (nec. 67 %) · t -6.9 · 137 | -0.26 $ · 64 % (nec. 74 %) · t -0.6 · 11 | -2.09 $ · 24 % (nec. 67 %) · t -4.7 · 33 | -2.03 $ · 30 % (nec. 65 %) · t -7.7 · 142 | -0.61 $ · 0 % · t – · 2 |
| salir a los 30 min (stop −30 %) | -4.54 $ · 1 % (nec. 66 %) · t -50.2 · 268 | -2.80 $ · 8 % (nec. 57 %) · t -8.4 · 50 | -4.28 $ · 3 % (nec. 67 %) · t -24.0 · 98 | -0.95 $ · 16 % (nec. 33 %) · t -3.2 · 137 | -0.39 $ · 36 % (nec. 62 %) · t -1.3 · 11 | -4.01 $ · 6 % (nec. 88 %) · t -11.0 · 33 | -4.28 $ · 3 % (nec. 71 %) · t -27.7 · 142 | -0.60 $ · 0 % · t – · 2 |
| mitad a 2x, resto trailing 40 % | -3.73 $ · 6 % (nec. 55 %) · t -24.4 · 268 | -2.18 $ · 16 % (nec. 52 %) · t -5.6 · 50 | -3.01 $ · 9 % (nec. 52 %) · t -10.7 · 98 | -1.07 $ · 17 % (nec. 36 %) · t -5.1 · 137 | -0.98 $ · 27 % (nec. 58 %) · t -1.9 · 11 | -3.61 $ · 6 % (nec. 79 %) · t -9.5 · 33 | -3.11 $ · 6 % (nec. 54 %) · t -14.0 · 142 | -0.61 $ · 0 % · t – · 2 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
