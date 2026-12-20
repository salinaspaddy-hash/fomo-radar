# Prueba en papel del radar

Actualizado: 2026-12-20 02:05 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **577** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 577 | 8.3 % | 72 % | 8.8 % | -2183.86 $ | -2201.63 $ | -3.816 $ | -41.2 |
| Alertas de explosión | 382 | 6.8 % | 74 % | 8.1 % | -1556.31 $ | -1565.69 $ | -4.099 $ | -39.4 |
| Momentum | 186 | 10.8 % | 68 % | 10.8 % | -615.59 $ | -623.77 $ | -3.354 $ | -18.5 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 41 | 7.3 % | 74 % | 7.3 % | -131.76 $ | -134.83 $ | -3.288 $ | -10.8 |
| Sin filtro ENTRAR YA | 536 | 8.4 % | 72 % | 9.0 % | -2052.11 $ | -2066.80 $ | -3.856 $ | -39.9 |
| Anti-scam (todas) | 260 | 11.5 % | 66 % | 10.8 % | -777.62 $ | -792.90 $ | -3.050 $ | -20.0 |
| **Anti-scam desde 17/12 17:00** | 241 | 10.4 % | 68 % | 10.4 % | -755.42 $ | -769.84 $ | -3.194 $ | -21.4 |
| Rechazadas por anti-scam | 317 | 5.7 % | 80 % | 7.3 % | -1406.25 $ | -1408.73 $ | -4.444 $ | -44.4 |
| **Anti-scam v2 desde 17/12 18:50** | 159 | 10.7 % | 71 % | 9.4 % | -509.13 $ | -519.10 $ | -3.265 $ | -18.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 358 | 6.4 % | 75 % | 8.7 % | -1511.05 $ | -1516.78 $ | -4.237 $ | -40.3 |

Cierres: liquidez desaparecida (rug): 379, stop -30 %: 156, cierre a las 24h: 24, TP hecho; resto al stop: 18

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), MISANTHROPIC (+4.52 $, momentum), LAURA (+4.44 $, new_alerts)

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
| 20 holders · plan | 155 | 20.0 % | 68 % | -462.17 $ | -466.02 $ | -3.007 $ | -9.8 |
| 20 holders + anti-scam v2 · plan | 59 | 15.3 % | 59 % | -164.15 $ | -167.46 $ | -2.838 $ | -6.5 |
| Control sin filtro · plan | 31 | 0.0 % | – | -110.01 $ | -112.00 $ | -3.613 $ | -8.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 11 · confluencia 108

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 18 | 11.1 % | 84 % | -28.69 $ | -29.85 $ | -1.658 $ | -4.6 |
| Copia top semanal · espejo | 16 | 31.2 % | 66 % | -13.48 $ | -14.34 $ | -0.897 $ | -1.8 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 14 | 35.7 % | 69 % | -12.43 $ | -13.06 $ | -0.933 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 15 | 6.7 % | 86 % | -28.37 $ | -29.27 $ | -1.952 $ | -5.1 |
| Copia anti-scam v2 · espejo | 13 | 30.8 % | 66 % | -13.15 $ | -13.77 $ | -1.059 $ | -1.8 |
| Confluencia anti-scam v2 · plan | 598 | 11.7 % | 33 % | -1004.57 $ | -1051.30 $ | -1.758 $ | -10.7 |
| Confluencia (3+ top) · plan | 696 | 11.8 % | 33 % | -1177.63 $ | -1231.73 $ | -1.770 $ | -11.1 |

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
| plan actual (−30 %, mitad a 2x) | -4.18 $ · 2 % (nec. 79 %) · t -29.6 · 164 | -3.04 $ · 8 % (nec. 75 %) · t -7.3 · 25 | -3.60 $ · 2 % (nec. 76 %) · t -12.1 · 50 | -2.28 $ · 7 % (nec. 52 %) · t -6.1 · 27 | – | -4.13 $ · 10 % (nec. 82 %) · t -8.6 · 20 | -3.45 $ · 1 % (nec. 73 %) · t -13.7 · 85 | – |
| todo a +20 %, stop −30 % | -1.58 $ · 58 % (nec. 88 %) · t -7.5 · 164 | -2.08 $ · 36 % (nec. 87 %) · t -4.4 · 25 | -1.39 $ · 58 % (nec. 87 %) · t -3.8 · 50 | -1.70 $ · 37 % (nec. 85 %) · t -4.1 · 27 | – | -1.15 $ · 70 % (nec. 90 %) · t -1.9 · 20 | -2.29 $ · 47 % (nec. 88 %) · t -7.3 · 85 | – |
| todo a +30 %, stop −20 % | -2.19 $ · 40 % (nec. 79 %) · t -9.6 · 164 | -2.60 $ · 8 % (nec. 74 %) · t -6.3 · 25 | -1.75 $ · 42 % (nec. 77 %) · t -4.4 · 50 | -1.69 $ · 22 % (nec. 71 %) · t -4.2 · 27 | – | -1.56 $ · 55 % (nec. 82 %) · t -2.3 · 20 | -2.30 $ · 41 % (nec. 80 %) · t -6.9 · 85 | – |
| todo a +50 %, stop −30 % | -2.73 $ · 29 % (nec. 69 %) · t -10.8 · 164 | -2.60 $ · 16 % (nec. 64 %) · t -5.2 · 25 | -1.93 $ · 38 % (nec. 68 %) · t -4.1 · 50 | -1.89 $ · 19 % (nec. 59 %) · t -4.3 · 27 | – | -2.94 $ · 30 % (nec. 75 %) · t -4.1 · 20 | -2.12 $ · 40 % (nec. 70 %) · t -5.5 · 85 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.89 $ · 18 % (nec. 69 %) · t -14.0 · 164 | -2.60 $ · 20 % (nec. 75 %) · t -5.3 · 25 | -2.21 $ · 26 % (nec. 63 %) · t -5.2 · 50 | -1.99 $ · 22 % (nec. 76 %) · t -4.9 · 27 | – | -2.75 $ · 15 % (nec. 69 %) · t -5.2 · 20 | -2.13 $ · 34 % (nec. 65 %) · t -5.6 · 85 | – |
| salir a los 30 min (stop −30 %) | -4.78 $ · 0 % · t -60.6 · 164 | -3.70 $ · 0 % · t -11.1 · 25 | -4.66 $ · 0 % · t -28.9 · 50 | -2.02 $ · 11 % (nec. 54 %) · t -4.8 · 27 | – | -4.40 $ · 0 % · t -10.9 · 20 | -4.96 $ · 0 % · t -57.3 · 85 | – |
| mitad a 2x, resto trailing 40 % | -4.01 $ · 5 % (nec. 57 %) · t -22.3 · 164 | -2.76 $ · 12 % (nec. 55 %) · t -5.2 · 25 | -3.34 $ · 8 % (nec. 54 %) · t -8.8 · 50 | -2.26 $ · 7 % (nec. 49 %) · t -5.9 · 27 | – | -4.13 $ · 10 % (nec. 82 %) · t -8.6 · 20 | -3.33 $ · 4 % (nec. 49 %) · t -11.8 · 85 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
