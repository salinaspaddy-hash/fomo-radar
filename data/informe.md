# Prueba en papel del radar

Actualizado: 2026-12-18 23:51 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **320** · abiertas: **24**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 320 | 8.8 % | 71 % | 9.1 % | -1175.54 $ | -1186.02 $ | -3.706 $ | -29.1 |
| Alertas de explosión | 222 | 8.1 % | 77 % | 9.5 % | -861.42 $ | -867.54 $ | -3.908 $ | -28.1 |
| Momentum | 91 | 8.8 % | 58 % | 8.8 % | -305.96 $ | -310.31 $ | -3.410 $ | -12.2 |
| Smart money | 7 | 28.6 % | 74 % | 0.0 % | -8.16 $ | -8.16 $ | -1.166 $ | -2.2 |
| Filtro ENTRAR YA | 27 | 11.1 % | 73 % | 11.1 % | -77.82 $ | -79.79 $ | -2.955 $ | -7.4 |
| Sin filtro ENTRAR YA | 293 | 8.5 % | 71 % | 8.9 % | -1097.72 $ | -1106.23 $ | -3.776 $ | -28.2 |
| Anti-scam (todas) | 183 | 12.6 % | 66 % | 11.5 % | -554.39 $ | -563.85 $ | -3.081 $ | -16.4 |
| **Anti-scam desde 17/12 17:00** | 164 | 11.0 % | 70 % | 11.0 % | -532.19 $ | -540.78 $ | -3.297 $ | -18.1 |
| Rechazadas por anti-scam | 137 | 3.6 % | 89 % | 5.8 % | -621.15 $ | -622.17 $ | -4.541 $ | -35.0 |
| **Anti-scam v2 desde 17/12 18:50** | 104 | 11.5 % | 74 % | 10.6 % | -348.51 $ | -354.46 $ | -3.408 $ | -15.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 156 | 5.1 % | 75 % | 8.3 % | -663.35 $ | -665.80 $ | -4.268 $ | -27.9 |

Cierres: liquidez desaparecida (rug): 188, stop -30 %: 105, cierre a las 24h: 16, TP hecho; resto al stop: 11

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

Abiertas: copia 4 · confluencia 114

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
| Confluencia anti-scam v2 · plan | 296 | 7.1 % | 40 % | -683.62 $ | -705.32 $ | -2.383 $ | -15.9 |
| Confluencia (3+ top) · plan | 349 | 7.2 % | 33 % | -777.07 $ | -802.75 $ | -2.300 $ | -12.2 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.22 $ · 7 % (nec. 63 %) · t -16.8 · 161 | -2.30 $ · 11 % (nec. 56 %) · t -8.5 · 88 | -2.60 $ · 12 % (nec. 53 %) · t -5.5 · 40 | -1.78 $ · 6 % (nec. 43 %) · t -9.9 · 77 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.22 $ · 61 % (nec. 87 %) · t -6.2 · 161 | -0.80 $ · 64 % (nec. 84 %) · t -3.5 · 88 | -1.02 $ · 60 % (nec. 85 %) · t -2.8 · 40 | -1.23 $ · 35 % (nec. 80 %) · t -6.8 · 77 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.54 $ · 46 % (nec. 78 %) · t -7.0 · 161 | -0.89 $ · 49 % (nec. 72 %) · t -3.6 · 88 | -1.27 $ · 42 % (nec. 74 %) · t -3.2 · 40 | -1.13 $ · 22 % (nec. 63 %) · t -6.4 · 77 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.26 $ · 30 % (nec. 67 %) · t -9.3 · 161 | -1.39 $ · 34 % (nec. 61 %) · t -4.6 · 88 | -1.99 $ · 30 % (nec. 66 %) · t -4.2 · 40 | -1.22 $ · 22 % (nec. 52 %) · t -5.5 · 77 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.08 $ · 31 % (nec. 73 %) · t -9.6 · 161 | -1.26 $ · 44 % (nec. 74 %) · t -4.6 · 88 | -1.75 $ · 32 % (nec. 70 %) · t -4.1 · 40 | -1.43 $ · 25 % (nec. 76 %) · t -7.8 · 77 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -3.78 $ · 6 % (nec. 76 %) · t -22.1 · 161 | -2.82 $ · 11 % (nec. 72 %) · t -10.8 · 88 | -3.21 $ · 8 % (nec. 55 %) · t -7.7 · 40 | -1.59 $ · 10 % (nec. 49 %) · t -8.1 · 77 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | -2.73 $ · 12 % (nec. 52 %) · t -10.7 · 132 | -1.89 $ · 17 % (nec. 47 %) · t -5.7 · 86 | -1.95 $ · 18 % (nec. 50 %) · t -3.6 · 33 | -1.65 $ · 7 % (nec. 33 %) · t -8.1 · 76 | -0.36 $ · 0 % · t – · 1 | – | – | – |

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
