# Prueba en papel del radar

Actualizado: 2026-12-18 20:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **278** · abiertas: **26**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 278 | 8.3 % | 73 % | 9.4 % | -1024.49 $ | -1032.92 $ | -3.716 $ | -27.9 |
| Alertas de explosión | 196 | 8.2 % | 76 % | 9.7 % | -752.91 $ | -757.98 $ | -3.867 $ | -25.6 |
| Momentum | 75 | 6.7 % | 61 % | 9.3 % | -263.42 $ | -266.78 $ | -3.557 $ | -12.8 |
| Smart money | 7 | 28.6 % | 74 % | 0.0 % | -8.16 $ | -8.16 $ | -1.166 $ | -2.2 |
| Filtro ENTRAR YA | 26 | 11.5 % | 74 % | 11.5 % | -76.04 $ | -78.01 $ | -3.000 $ | -7.3 |
| Sin filtro ENTRAR YA | 252 | 7.9 % | 72 % | 9.1 % | -948.45 $ | -954.91 $ | -3.789 $ | -27.1 |
| Anti-scam (todas) | 162 | 11.7 % | 68 % | 11.7 % | -495.92 $ | -503.76 $ | -3.110 $ | -16.2 |
| **Anti-scam desde 17/12 17:00** | 143 | 9.8 % | 74 % | 11.2 % | -473.72 $ | -480.69 $ | -3.361 $ | -18.6 |
| Rechazadas por anti-scam | 116 | 3.4 % | 89 % | 6.0 % | -528.57 $ | -529.17 $ | -4.562 $ | -32.3 |
| **Anti-scam v2 desde 17/12 18:50** | 85 | 10.6 % | 72 % | 11.8 % | -284.75 $ | -289.41 $ | -3.405 $ | -14.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 133 | 4.5 % | 87 % | 8.3 % | -576.06 $ | -577.76 $ | -4.344 $ | -30.0 |

Cierres: liquidez desaparecida (rug): 165, stop -30 %: 91, cierre a las 24h: 13, TP hecho; resto al stop: 9

**Mejores:** CLANKER (+8.74 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 6 | 0.0 % | – | -20.95 $ | -21.45 $ | -3.575 $ | -4.9 |
| Azar + anti-scam v1 · plan | 6 | 0.0 % | – | -20.95 $ | -21.45 $ | -3.575 $ | -4.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 9 | 11.1 % | 96 % | -34.77 $ | -35.10 $ | -3.900 $ | -5.9 |
| 20 holders + anti-scam v2 · plan | 5 | 0.0 % | – | -19.67 $ | -20.00 $ | -4.000 $ | -5.7 |
| Control sin filtro · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 108

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 2 | 0.0 % | – | -0.77 $ | -0.89 $ | -0.446 $ | – |
| Copia top semanal · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Copia backtest+ · plan | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia backtest+ · espejo | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia resto del top · espejo | 1 | 0.0 % | – | -0.61 $ | -0.61 $ | -0.611 $ | – |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 2 | 0.0 % | – | -0.77 $ | -0.89 $ | -0.446 $ | – |
| Copia anti-scam v2 · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Confluencia anti-scam v2 · plan | 247 | 5.7 % | 37 % | -599.64 $ | -617.28 $ | -2.499 $ | -15.4 |
| Confluencia (3+ top) · plan | 294 | 5.4 % | 39 % | -733.46 $ | -753.92 $ | -2.564 $ | -18.2 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.30 $ · 7 % (nec. 68 %) · t -17.1 · 153 | -2.62 $ · 10 % (nec. 62 %) · t -9.3 · 78 | -3.03 $ · 8 % (nec. 57 %) · t -6.9 · 37 | -1.79 $ · 9 % (nec. 48 %) · t -7.9 · 58 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.28 $ · 60 % (nec. 87 %) · t -6.2 · 153 | -0.98 $ · 60 % (nec. 85 %) · t -3.9 · 78 | -1.23 $ · 57 % (nec. 86 %) · t -3.1 · 37 | -1.20 $ · 40 % (nec. 81 %) · t -5.2 · 58 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.58 $ · 46 % (nec. 78 %) · t -7.0 · 153 | -1.12 $ · 45 % (nec. 73 %) · t -4.1 · 78 | -1.55 $ · 38 % (nec. 75 %) · t -3.7 · 37 | -1.13 $ · 26 % (nec. 64 %) · t -5.0 · 58 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.14 $ · 33 % (nec. 68 %) · t -8.3 · 153 | -1.53 $ · 35 % (nec. 63 %) · t -4.6 · 78 | -2.29 $ · 27 % (nec. 67 %) · t -4.7 · 37 | -1.15 $ · 26 % (nec. 53 %) · t -4.1 · 58 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.07 $ · 29 % (nec. 68 %) · t -8.9 · 153 | -1.51 $ · 37 % (nec. 71 %) · t -5.1 · 78 | -1.99 $ · 27 % (nec. 66 %) · t -4.3 · 37 | -1.38 $ · 28 % (nec. 74 %) · t -5.8 · 58 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -4.02 $ · 4 % (nec. 71 %) · t -24.2 · 153 | -3.13 $ · 8 % (nec. 67 %) · t -11.3 · 78 | -3.52 $ · 5 % (nec. 50 %) · t -8.3 · 37 | -1.52 $ · 14 % (nec. 47 %) · t -5.6 · 58 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | +181.26 $ · 16 % (nec. 0 %) · t +1.0 · 77 | -1.22 $ · 21 % (nec. 43 %) · t -3.0 · 48 | -1.13 $ · 18 % (nec. 41 %) · t -1.9 · 17 | -1.51 $ · 9 % (nec. 33 %) · t -5.6 · 56 | -0.36 $ · 0 % · t – · 1 | – | – | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | – | – | – | – | – | – | – | – |
| todo a +20 %, stop −30 % | – | – | – | – | – | – | – | – |
| todo a +30 %, stop −20 % | – | – | – | – | – | – | – | – |
| todo a +50 %, stop −30 % | – | – | – | – | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | – | – | – | – | – | – | – | – |
| salir a los 30 min (stop −30 %) | – | – | – | – | – | – | – | – |
| mitad a 2x, resto trailing 40 % | – | – | – | – | – | – | – | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
