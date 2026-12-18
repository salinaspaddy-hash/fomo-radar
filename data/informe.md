# Prueba en papel del radar

Actualizado: 2026-12-18 17:19 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **239** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 239 | 9.6 % | 73 % | 10.5 % | -868.62 $ | -875.83 $ | -3.665 $ | -24.8 |
| Alertas de explosión | 167 | 9.6 % | 76 % | 10.8 % | -628.08 $ | -632.52 $ | -3.788 $ | -22.3 |
| Momentum | 66 | 7.6 % | 62 % | 10.6 % | -233.17 $ | -235.94 $ | -3.575 $ | -11.8 |
| Smart money | 6 | 33.3 % | 77 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ | -2.0 |
| Filtro ENTRAR YA | 24 | 12.5 % | 74 % | 12.5 % | -70.83 $ | -72.69 $ | -3.029 $ | -6.8 |
| Sin filtro ENTRAR YA | 215 | 9.3 % | 73 % | 10.2 % | -797.80 $ | -803.14 $ | -3.736 $ | -23.9 |
| Anti-scam (todas) | 145 | 13.1 % | 68 % | 12.4 % | -445.65 $ | -452.39 $ | -3.120 $ | -15.1 |
| **Anti-scam desde 17/12 17:00** | 126 | 11.1 % | 74 % | 11.9 % | -423.45 $ | -429.33 $ | -3.407 $ | -17.5 |
| Rechazadas por anti-scam | 94 | 4.3 % | 89 % | 7.4 % | -422.97 $ | -423.44 $ | -4.505 $ | -26.9 |
| **Anti-scam v2 desde 17/12 18:50** | 73 | 12.3 % | 72 % | 12.3 % | -243.04 $ | -247.01 $ | -3.384 $ | -12.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 109 | 5.5 % | 87 % | 10.1 % | -463.45 $ | -464.86 $ | -4.265 $ | -25.2 |

Cierres: liquidez desaparecida (rug): 137, stop -30 %: 84, cierre a las 24h: 9, TP hecho; resto al stop: 9

**Mejores:** CLANKER (+8.74 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 2 | 0.0 % | – | -7.04 $ | -7.20 $ | -3.601 $ | – |
| Azar + anti-scam v1 · plan | 2 | 0.0 % | – | -7.04 $ | -7.20 $ | -3.601 $ | – |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 0 | – | – | – | – | – | – |
| 20 holders + anti-scam v2 · plan | 0 | – | – | – | – | – | – |
| Control sin filtro · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 5 · confluencia 102

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia top semanal · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Copia backtest+ · plan | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia backtest+ · espejo | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia resto del top · espejo | 1 | 0.0 % | – | -0.61 $ | -0.61 $ | -0.611 $ | – |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia anti-scam v2 · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Confluencia anti-scam v2 · plan | 214 | 3.3 % | 54 % | -586.86 $ | -602.14 $ | -2.814 $ | -29.2 |
| Confluencia (3+ top) · plan | 253 | 3.2 % | 56 % | -699.26 $ | -717.03 $ | -2.834 $ | -32.7 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.65 $ · 5 % (nec. 65 %) · t -17.3 · 130 | -3.12 $ · 9 % (nec. 59 %) · t -8.4 · 55 | -3.72 $ · 4 % (nec. 39 %) · t -7.0 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| todo a +20 %, stop −30 % | -1.40 $ · 63 % (nec. 88 %) · t -5.8 · 130 | -1.06 $ · 67 % (nec. 88 %) · t -3.1 · 55 | -1.45 $ · 59 % (nec. 87 %) · t -2.8 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| todo a +30 %, stop −20 % | -1.75 $ · 49 % (nec. 80 %) · t -6.7 · 130 | -1.27 $ · 53 % (nec. 78 %) · t -3.3 · 55 | -1.87 $ · 41 % (nec. 78 %) · t -3.4 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| todo a +50 %, stop −30 % | -2.34 $ · 36 % (nec. 70 %) · t -7.8 · 130 | -1.68 $ · 42 % (nec. 68 %) · t -3.7 · 55 | -2.74 $ · 30 % (nec. 70 %) · t -4.3 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.29 $ · 29 % (nec. 68 %) · t -8.5 · 130 | -1.76 $ · 40 % (nec. 73 %) · t -4.4 · 55 | -2.44 $ · 26 % (nec. 66 %) · t -4.2 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| salir a los 30 min (stop −30 %) | -4.67 $ · 2 % (nec. 86 %) · t -39.1 · 130 | -4.16 $ · 5 % (nec. 85 %) · t -16.4 · 55 | -4.63 $ · 4 % (nec. 80 %) · t -16.4 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| mitad a 2x, resto trailing 40 % | +782.70 $ · 28 % (nec. 0 %) · t +1.0 · 18 | -0.25 $ · 33 % (nec. 39 %) · t -0.3 · 9 | +1.30 $ · 50 % (nec. 29 %) · t – · 2 | – | – | – | – | – |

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
