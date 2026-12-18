# Prueba en papel del radar

Actualizado: 2026-12-18 20:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **282** · abiertas: **24**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 282 | 8.5 % | 70 % | 9.6 % | -1028.37 $ | -1037.09 $ | -3.678 $ | -26.7 |
| Alertas de explosión | 199 | 8.0 % | 76 % | 9.5 % | -764.88 $ | -770.02 $ | -3.869 $ | -25.9 |
| Momentum | 76 | 7.9 % | 54 % | 10.5 % | -255.32 $ | -258.91 $ | -3.407 $ | -10.9 |
| Smart money | 7 | 28.6 % | 74 % | 0.0 % | -8.16 $ | -8.16 $ | -1.166 $ | -2.2 |
| Filtro ENTRAR YA | 27 | 11.1 % | 73 % | 11.1 % | -77.82 $ | -79.79 $ | -2.955 $ | -7.4 |
| Sin filtro ENTRAR YA | 255 | 8.2 % | 69 % | 9.4 % | -950.55 $ | -957.31 $ | -3.754 $ | -25.7 |
| Anti-scam (todas) | 165 | 12.1 % | 64 % | 12.1 % | -494.69 $ | -502.83 $ | -3.047 $ | -15.2 |
| **Anti-scam desde 17/12 17:00** | 146 | 10.3 % | 68 % | 11.6 % | -472.49 $ | -479.76 $ | -3.286 $ | -16.9 |
| Rechazadas por anti-scam | 117 | 3.4 % | 89 % | 6.0 % | -533.67 $ | -534.27 $ | -4.566 $ | -32.6 |
| **Anti-scam v2 desde 17/12 18:50** | 87 | 10.3 % | 72 % | 11.5 % | -291.63 $ | -296.35 $ | -3.406 $ | -14.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 135 | 5.2 % | 73 % | 8.9 % | -573.06 $ | -574.99 $ | -4.259 $ | -25.2 |

Cierres: liquidez desaparecida (rug): 167, stop -30 %: 92, cierre a las 24h: 14, TP hecho; resto al stop: 9

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts)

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

Abiertas: copia 4 · confluencia 109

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
| Confluencia anti-scam v2 · plan | 249 | 5.6 % | 37 % | -605.32 $ | -623.05 $ | -2.502 $ | -15.5 |
| Confluencia (3+ top) · plan | 296 | 5.4 % | 39 % | -739.14 $ | -759.68 $ | -2.567 $ | -18.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.28 $ · 6 % (nec. 68 %) · t -17.1 · 154 | -2.59 $ · 10 % (nec. 61 %) · t -9.2 · 79 | -3.03 $ · 8 % (nec. 57 %) · t -6.9 · 37 | -1.79 $ · 8 % (nec. 48 %) · t -8.3 · 61 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.27 $ · 60 % (nec. 87 %) · t -6.2 · 154 | -0.96 $ · 61 % (nec. 85 %) · t -3.8 · 79 | -1.23 $ · 57 % (nec. 86 %) · t -3.1 · 37 | -1.23 $ · 38 % (nec. 81 %) · t -5.6 · 61 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.56 $ · 46 % (nec. 78 %) · t -6.9 · 154 | -1.09 $ · 46 % (nec. 73 %) · t -4.0 · 79 | -1.55 $ · 38 % (nec. 75 %) · t -3.7 · 37 | -1.14 $ · 25 % (nec. 64 %) · t -5.3 · 61 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.13 $ · 33 % (nec. 67 %) · t -8.3 · 154 | -1.52 $ · 34 % (nec. 62 %) · t -4.6 · 79 | -2.29 $ · 27 % (nec. 67 %) · t -4.7 · 37 | -1.18 $ · 25 % (nec. 53 %) · t -4.4 · 61 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.06 $ · 30 % (nec. 69 %) · t -8.9 · 154 | -1.49 $ · 38 % (nec. 72 %) · t -5.1 · 79 | -1.99 $ · 27 % (nec. 66 %) · t -4.3 · 37 | -1.41 $ · 26 % (nec. 73 %) · t -6.2 · 61 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -3.99 $ · 4 % (nec. 71 %) · t -24.1 · 154 | -3.10 $ · 8 % (nec. 67 %) · t -11.3 · 79 | -3.52 $ · 5 % (nec. 50 %) · t -8.3 · 37 | -1.53 $ · 13 % (nec. 47 %) · t -5.9 · 61 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | +172.11 $ · 15 % (nec. 0 %) · t +1.0 · 81 | -1.28 $ · 20 % (nec. 43 %) · t -3.2 · 50 | -1.13 $ · 18 % (nec. 41 %) · t -1.9 · 17 | -1.52 $ · 8 % (nec. 33 %) · t -5.9 · 59 | -0.36 $ · 0 % · t – · 1 | – | – | – |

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
