# Prueba en papel del radar

Actualizado: 2026-12-19 01:50 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **340** · abiertas: **28**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 340 | 8.2 % | 71 % | 8.5 % | -1262.31 $ | -1273.61 $ | -3.746 $ | -30.8 |
| Alertas de explosión | 238 | 7.6 % | 77 % | 8.8 % | -933.76 $ | -940.44 $ | -3.951 $ | -30.0 |
| Momentum | 94 | 8.5 % | 58 % | 8.5 % | -318.65 $ | -323.16 $ | -3.438 $ | -12.7 |
| Smart money | 8 | 25.0 % | 74 % | 0.0 % | -9.90 $ | -10.00 $ | -1.250 $ | -2.7 |
| Filtro ENTRAR YA | 30 | 10.0 % | 74 % | 10.0 % | -90.57 $ | -92.76 $ | -3.092 $ | -8.3 |
| Sin filtro ENTRAR YA | 310 | 8.1 % | 71 % | 8.4 % | -1171.73 $ | -1180.84 $ | -3.809 $ | -29.8 |
| Anti-scam (todas) | 193 | 11.9 % | 66 % | 10.9 % | -590.16 $ | -600.44 $ | -3.111 $ | -17.2 |
| **Anti-scam desde 17/12 17:00** | 174 | 10.3 % | 70 % | 10.3 % | -567.96 $ | -577.37 $ | -3.318 $ | -19.0 |
| Rechazadas por anti-scam | 147 | 3.4 % | 89 % | 5.4 % | -672.15 $ | -673.17 $ | -4.579 $ | -37.7 |
| **Anti-scam v2 desde 17/12 18:50** | 114 | 10.5 % | 73 % | 9.6 % | -384.28 $ | -391.05 $ | -3.430 $ | -16.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 166 | 4.8 % | 75 % | 7.8 % | -714.35 $ | -716.80 $ | -4.318 $ | -29.9 |

Cierres: liquidez desaparecida (rug): 201, stop -30 %: 112, cierre a las 24h: 16, TP hecho; resto al stop: 11

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), EVE42 (+2.53 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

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
| 20 holders · plan | 30 | 26.7 % | 89 % | -90.74 $ | -91.43 $ | -3.048 $ | -6.6 |
| 20 holders + anti-scam v2 · plan | 11 | 0.0 % | – | -43.81 $ | -44.51 $ | -4.046 $ | -9.5 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 96

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 3 | 0.0 % | – | -1.60 $ | -1.84 $ | -0.614 $ | -3.4 |
| Copia top semanal · espejo | 3 | 0.0 % | – | -1.66 $ | -1.90 $ | -0.633 $ | -3.6 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 1 | 0.0 % | – | -0.61 $ | -0.61 $ | -0.611 $ | – |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 2 | 0.0 % | – | -0.77 $ | -0.89 $ | -0.446 $ | – |
| Copia anti-scam v2 · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Confluencia anti-scam v2 · plan | 327 | 8.3 % | 36 % | -696.55 $ | -721.24 $ | -2.206 $ | -13.6 |
| Confluencia (3+ top) · plan | 383 | 8.1 % | 32 % | -797.06 $ | -826.04 $ | -2.157 $ | -11.5 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.14 $ · 9 % (nec. 66 %) · t -17.1 · 175 | -2.13 $ · 14 % (nec. 59 %) · t -8.6 · 101 | -2.55 $ · 12 % (nec. 52 %) · t -5.8 · 43 | -1.39 $ · 11 % (nec. 37 %) · t -8.0 · 132 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.25 $ · 59 % (nec. 87 %) · t -6.7 · 175 | -0.75 $ · 63 % (nec. 84 %) · t -3.7 · 101 | -1.02 $ · 58 % (nec. 84 %) · t -3.0 · 43 | -1.04 $ · 38 % (nec. 78 %) · t -8.2 · 132 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.56 $ · 43 % (nec. 77 %) · t -7.6 · 175 | -0.84 $ · 48 % (nec. 71 %) · t -3.8 · 101 | -1.27 $ · 40 % (nec. 73 %) · t -3.5 · 43 | -0.96 $ · 23 % (nec. 60 %) · t -8.0 · 132 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.22 $ · 29 % (nec. 67 %) · t -9.7 · 175 | -1.19 $ · 37 % (nec. 60 %) · t -4.3 · 101 | -1.98 $ · 28 % (nec. 65 %) · t -4.5 · 43 | -0.95 $ · 26 % (nec. 50 %) · t -5.7 · 132 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.10 $ · 31 % (nec. 75 %) · t -10.5 · 175 | -1.14 $ · 46 % (nec. 74 %) · t -4.7 · 101 | -1.76 $ · 30 % (nec. 69 %) · t -4.4 · 43 | -1.15 $ · 29 % (nec. 70 %) · t -8.4 · 132 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -3.46 $ · 9 % (nec. 69 %) · t -18.9 · 175 | -2.49 $ · 13 % (nec. 61 %) · t -9.5 · 101 | -3.03 $ · 9 % (nec. 61 %) · t -7.5 · 43 | -0.99 $ · 13 % (nec. 28 %) · t -2.9 · 132 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | -2.61 $ · 14 % (nec. 52 %) · t -10.6 · 146 | -1.67 $ · 19 % (nec. 46 %) · t -5.4 · 99 | -1.94 $ · 17 % (nec. 49 %) · t -3.9 · 36 | -1.25 $ · 11 % (nec. 31 %) · t -6.6 · 131 | -0.36 $ · 0 % · t – · 1 | – | – | – |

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
