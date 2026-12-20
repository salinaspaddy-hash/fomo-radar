# Prueba en papel del radar

Actualizado: 2026-12-20 03:32 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **596** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 596 | 8.7 % | 72 % | 9.2 % | -2235.77 $ | -2254.44 $ | -3.783 $ | -41.0 |
| Alertas de explosión | 395 | 7.6 % | 74 % | 8.9 % | -1582.33 $ | -1592.54 $ | -4.032 $ | -38.0 |
| Momentum | 191 | 10.5 % | 68 % | 10.5 % | -641.09 $ | -649.34 $ | -3.400 $ | -19.1 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 43 | 7.0 % | 74 % | 7.0 % | -135.63 $ | -138.91 $ | -3.231 $ | -11.0 |
| Sin filtro ENTRAR YA | 553 | 8.9 % | 72 % | 9.4 % | -2100.13 $ | -2115.53 $ | -3.826 $ | -39.5 |
| Anti-scam (todas) | 269 | 12.3 % | 65 % | 11.5 % | -788.64 $ | -804.77 $ | -2.992 $ | -19.6 |
| **Anti-scam desde 17/12 17:00** | 250 | 11.2 % | 67 % | 11.2 % | -766.44 $ | -781.70 $ | -3.127 $ | -20.9 |
| Rechazadas por anti-scam | 327 | 5.8 % | 81 % | 7.3 % | -1447.13 $ | -1449.67 $ | -4.433 $ | -44.7 |
| **Anti-scam v2 desde 17/12 18:50** | 167 | 12.0 % | 70 % | 10.8 % | -517.14 $ | -527.86 $ | -3.161 $ | -17.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 369 | 6.5 % | 76 % | 8.7 % | -1554.95 $ | -1560.83 $ | -4.230 $ | -40.9 |

Cierres: liquidez desaparecida (rug): 391, stop -30 %: 159, cierre a las 24h: 26, TP hecho; resto al stop: 20

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts), MISANTHROPIC (+4.52 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 50 | 22.0 % | 70 % | -127.59 $ | -131.58 $ | -2.632 $ | -6.5 |
| Azar + anti-scam v1 · plan | 42 | 26.2 % | 68 % | -86.79 $ | -90.53 $ | -2.155 $ | -4.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 164 | 20.1 % | 67 % | -476.50 $ | -480.81 $ | -2.932 $ | -10.0 |
| 20 holders + anti-scam v2 · plan | 64 | 15.6 % | 57 % | -169.89 $ | -173.57 $ | -2.712 $ | -6.5 |
| Control sin filtro · plan | 36 | 0.0 % | – | -125.71 $ | -128.14 $ | -3.560 $ | -9.3 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 106

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 19 | 15.8 % | 62 % | -25.84 $ | -27.00 $ | -1.421 $ | -3.4 |
| Copia top semanal · espejo | 18 | 27.8 % | 68 % | -19.06 $ | -20.04 $ | -1.113 $ | -2.4 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 16 | 31.2 % | 70 % | -18.01 $ | -18.75 $ | -1.172 $ | -2.2 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 16 | 12.5 % | 57 % | -25.52 $ | -26.42 $ | -1.652 $ | -3.5 |
| Copia anti-scam v2 · espejo | 15 | 26.7 % | 68 % | -18.73 $ | -19.46 $ | -1.297 $ | -2.3 |
| Confluencia anti-scam v2 · plan | 621 | 12.1 % | 31 % | -985.02 $ | -1032.91 $ | -1.663 $ | -9.3 |
| Confluencia (3+ top) · plan | 725 | 12.0 % | 31 % | -1178.53 $ | -1234.31 $ | -1.702 $ | -10.1 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -4.14 $ · 2 % (nec. 79 %) · t -29.9 · 174 | -3.03 $ · 7 % (nec. 74 %) · t -7.9 · 28 | -3.63 $ · 2 % (nec. 76 %) · t -12.6 · 54 | -1.92 $ · 11 % (nec. 58 %) · t -6.9 · 44 | +0.69 $ · 67 % (nec. 48 %) · t +0.4 · 3 | -4.13 $ · 10 % (nec. 82 %) · t -8.6 · 20 | -3.38 $ · 1 % (nec. 73 %) · t -13.7 · 88 | – |
| todo a +20 %, stop −30 % | -1.52 $ · 59 % (nec. 88 %) · t -7.5 · 174 | -1.97 $ · 36 % (nec. 86 %) · t -4.5 · 28 | -1.24 $ · 61 % (nec. 87 %) · t -3.6 · 54 | -1.35 $ · 43 % (nec. 84 %) · t -4.4 · 44 | +0.62 $ · 100 % · t +13.6 · 3 | -1.15 $ · 70 % (nec. 90 %) · t -1.9 · 20 | -2.24 $ · 47 % (nec. 88 %) · t -7.4 · 88 | – |
| todo a +30 %, stop −20 % | -2.14 $ · 40 % (nec. 79 %) · t -9.6 · 174 | -2.39 $ · 11 % (nec. 74 %) · t -6.1 · 28 | -1.54 $ · 46 % (nec. 77 %) · t -4.0 · 54 | -1.33 $ · 27 % (nec. 69 %) · t -4.5 · 44 | +0.27 $ · 67 % (nec. 55 %) · t +0.3 · 3 | -1.56 $ · 55 % (nec. 82 %) · t -2.3 · 20 | -2.24 $ · 41 % (nec. 80 %) · t -6.9 · 88 | – |
| todo a +50 %, stop −30 % | -2.71 $ · 29 % (nec. 69 %) · t -11.1 · 174 | -2.38 $ · 18 % (nec. 63 %) · t -5.0 · 28 | -1.90 $ · 39 % (nec. 68 %) · t -4.1 · 54 | -1.56 $ · 20 % (nec. 56 %) · t -4.8 · 44 | +0.19 $ · 67 % (nec. 60 %) · t +0.2 · 3 | -2.94 $ · 30 % (nec. 75 %) · t -4.1 · 20 | -2.06 $ · 40 % (nec. 70 %) · t -5.5 · 88 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.82 $ · 19 % (nec. 69 %) · t -13.9 · 174 | -2.53 $ · 18 % (nec. 74 %) · t -5.7 · 28 | -2.06 $ · 28 % (nec. 64 %) · t -5.1 · 54 | -1.56 $ · 32 % (nec. 78 %) · t -5.1 · 44 | +1.22 $ · 100 % · t +1.5 · 3 | -2.75 $ · 15 % (nec. 69 %) · t -5.2 · 20 | -2.07 $ · 34 % (nec. 64 %) · t -5.5 · 88 | – |
| salir a los 30 min (stop −30 %) | -4.75 $ · 0 % · t -59.0 · 174 | -3.57 $ · 0 % · t -10.8 · 28 | -4.69 $ · 0 % · t -31.3 · 54 | -1.75 $ · 14 % (nec. 60 %) · t -6.0 · 44 | -0.08 $ · 33 % (nec. 55 %) · t -0.6 · 3 | -4.40 $ · 0 % · t -10.9 · 20 | -4.89 $ · 0 % · t -50.6 · 88 | – |
| mitad a 2x, resto trailing 40 % | -3.96 $ · 6 % (nec. 57 %) · t -22.2 · 174 | -2.78 $ · 11 % (nec. 54 %) · t -5.8 · 28 | -3.30 $ · 9 % (nec. 53 %) · t -8.6 · 54 | -1.84 $ · 11 % (nec. 49 %) · t -6.0 · 44 | +0.69 $ · 67 % (nec. 48 %) · t +0.4 · 3 | -4.13 $ · 10 % (nec. 82 %) · t -8.6 · 20 | -3.26 $ · 3 % (nec. 48 %) · t -11.9 · 88 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
