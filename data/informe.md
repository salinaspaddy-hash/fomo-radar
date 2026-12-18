# Prueba en papel del radar

Actualizado: 2026-12-18 23:36 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **318** · abiertas: **24**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 318 | 8.8 % | 71 % | 9.1 % | -1165.34 $ | -1175.75 $ | -3.697 $ | -28.9 |
| Alertas de explosión | 220 | 8.2 % | 77 % | 9.5 % | -851.22 $ | -857.28 $ | -3.897 $ | -27.8 |
| Momentum | 91 | 8.8 % | 58 % | 8.8 % | -305.96 $ | -310.31 $ | -3.410 $ | -12.2 |
| Smart money | 7 | 28.6 % | 74 % | 0.0 % | -8.16 $ | -8.16 $ | -1.166 $ | -2.2 |
| Filtro ENTRAR YA | 27 | 11.1 % | 73 % | 11.1 % | -77.82 $ | -79.79 $ | -2.955 $ | -7.4 |
| Sin filtro ENTRAR YA | 291 | 8.6 % | 71 % | 8.9 % | -1087.52 $ | -1095.97 $ | -3.766 $ | -28.0 |
| Anti-scam (todas) | 182 | 12.6 % | 66 % | 11.5 % | -549.29 $ | -558.68 $ | -3.070 $ | -16.2 |
| **Anti-scam desde 17/12 17:00** | 163 | 11.0 % | 70 % | 11.0 % | -527.09 $ | -535.62 $ | -3.286 $ | -17.9 |
| Rechazadas por anti-scam | 136 | 3.7 % | 89 % | 5.9 % | -616.05 $ | -617.07 $ | -4.537 $ | -34.7 |
| **Anti-scam v2 desde 17/12 18:50** | 103 | 11.7 % | 74 % | 10.7 % | -343.41 $ | -349.30 $ | -3.391 $ | -15.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 155 | 5.2 % | 75 % | 8.4 % | -658.25 $ | -660.70 $ | -4.263 $ | -27.7 |

Cierres: liquidez desaparecida (rug): 186, stop -30 %: 105, cierre a las 24h: 16, TP hecho; resto al stop: 11

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), EVE42 (+2.53 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), e/opt (-5.22 $, momentum), Anthropug (-5.22 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 7 | 0.0 % | – | -22.99 $ | -23.49 $ | -3.356 $ | -5.2 |
| Azar + anti-scam v1 · plan | 7 | 0.0 % | – | -22.99 $ | -23.49 $ | -3.356 $ | -5.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 18 | 16.7 % | 92 % | -63.91 $ | -64.53 $ | -3.585 $ | -7.0 |
| 20 holders + anti-scam v2 · plan | 10 | 0.0 % | – | -39.54 $ | -40.16 $ | -4.016 $ | -8.5 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 117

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
| Confluencia anti-scam v2 · plan | 291 | 6.5 % | 40 % | -684.53 $ | -705.76 $ | -2.425 $ | -16.3 |
| Confluencia (3+ top) · plan | 343 | 6.7 % | 33 % | -774.46 $ | -799.59 $ | -2.331 $ | -12.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.22 $ · 7 % (nec. 63 %) · t -16.8 · 162 | -2.30 $ · 11 % (nec. 56 %) · t -8.6 · 89 | -2.60 $ · 12 % (nec. 53 %) · t -5.5 · 40 | -1.78 $ · 6 % (nec. 43 %) · t -9.9 · 77 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.23 $ · 60 % (nec. 87 %) · t -6.3 · 162 | -0.81 $ · 63 % (nec. 84 %) · t -3.6 · 89 | -1.02 $ · 60 % (nec. 85 %) · t -2.8 · 40 | -1.23 $ · 35 % (nec. 80 %) · t -6.8 · 77 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.54 $ · 46 % (nec. 77 %) · t -7.1 · 162 | -0.90 $ · 48 % (nec. 72 %) · t -3.7 · 89 | -1.27 $ · 42 % (nec. 74 %) · t -3.2 · 40 | -1.13 $ · 22 % (nec. 63 %) · t -6.4 · 77 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.25 $ · 30 % (nec. 67 %) · t -9.3 · 162 | -1.40 $ · 34 % (nec. 61 %) · t -4.7 · 89 | -1.99 $ · 30 % (nec. 66 %) · t -4.2 · 40 | -1.22 $ · 22 % (nec. 52 %) · t -5.5 · 77 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.08 $ · 31 % (nec. 73 %) · t -9.6 · 162 | -1.26 $ · 44 % (nec. 74 %) · t -4.7 · 89 | -1.75 $ · 32 % (nec. 70 %) · t -4.1 · 40 | -1.43 $ · 25 % (nec. 76 %) · t -7.8 · 77 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -3.76 $ · 6 % (nec. 75 %) · t -21.9 · 162 | -2.80 $ · 11 % (nec. 71 %) · t -10.8 · 89 | -3.21 $ · 8 % (nec. 55 %) · t -7.7 · 40 | -1.59 $ · 10 % (nec. 49 %) · t -8.1 · 77 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | -2.72 $ · 12 % (nec. 52 %) · t -10.7 · 133 | -1.89 $ · 17 % (nec. 46 %) · t -5.7 · 87 | -1.95 $ · 18 % (nec. 50 %) · t -3.6 · 33 | -1.65 $ · 7 % (nec. 33 %) · t -8.1 · 76 | -0.36 $ · 0 % · t – · 1 | – | – | – |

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
