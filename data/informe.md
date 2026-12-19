# Prueba en papel del radar

Actualizado: 2026-12-19 03:36 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **365** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 365 | 7.7 % | 71 % | 8.2 % | -1361.49 $ | -1373.49 $ | -3.763 $ | -32.5 |
| Alertas de explosión | 253 | 7.1 % | 77 % | 8.7 % | -995.88 $ | -1002.83 $ | -3.964 $ | -31.3 |
| Momentum | 103 | 7.8 % | 58 % | 7.8 % | -353.65 $ | -358.49 $ | -3.481 $ | -13.8 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 31 | 9.7 % | 73 % | 9.7 % | -92.46 $ | -94.76 $ | -3.057 $ | -8.4 |
| Sin filtro ENTRAR YA | 334 | 7.5 % | 71 % | 8.1 % | -1269.03 $ | -1278.73 $ | -3.829 $ | -31.6 |
| Anti-scam (todas) | 197 | 11.7 % | 66 % | 10.7 % | -600.94 $ | -611.59 $ | -3.105 $ | -17.5 |
| **Anti-scam desde 17/12 17:00** | 178 | 10.1 % | 69 % | 10.1 % | -578.74 $ | -588.52 $ | -3.306 $ | -19.3 |
| Rechazadas por anti-scam | 168 | 3.0 % | 89 % | 5.4 % | -760.55 $ | -761.90 $ | -4.535 $ | -39.2 |
| **Anti-scam v2 desde 17/12 18:50** | 116 | 10.3 % | 73 % | 9.5 % | -387.87 $ | -394.85 $ | -3.404 $ | -16.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 189 | 4.2 % | 75 % | 7.4 % | -809.94 $ | -812.88 $ | -4.301 $ | -32.2 |

Cierres: liquidez desaparecida (rug): 218, stop -30 %: 119, cierre a las 24h: 17, TP hecho; resto al stop: 11

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), EVE42 (+2.53 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 12 | 0.0 % | – | -43.16 $ | -43.98 $ | -3.665 $ | -6.9 |
| Azar + anti-scam v1 · plan | 10 | 0.0 % | – | -32.96 $ | -33.72 $ | -3.372 $ | -5.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 36 | 22.2 % | 89 % | -115.45 $ | -116.41 $ | -3.233 $ | -8.1 |
| 20 holders + anti-scam v2 · plan | 12 | 0.0 % | – | -45.73 $ | -46.52 $ | -3.877 $ | -9.1 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 96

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
| Confluencia anti-scam v2 · plan | 349 | 9.5 % | 37 % | -720.64 $ | -747.37 $ | -2.141 $ | -13.6 |
| Confluencia (3+ top) · plan | 407 | 9.1 % | 33 % | -824.93 $ | -856.15 $ | -2.104 $ | -11.7 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.15 $ · 8 % (nec. 66 %) · t -18.4 · 190 | -2.15 $ · 13 % (nec. 58 %) · t -9.5 · 110 | -2.58 $ · 10 % (nec. 52 %) · t -6.5 · 48 | -1.26 $ · 13 % (nec. 40 %) · t -8.1 · 164 | -0.36 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 1 | – | – |
| todo a +20 %, stop −30 % | -1.19 $ · 60 % (nec. 86 %) · t -6.7 · 190 | -0.71 $ · 64 % (nec. 84 %) · t -3.8 · 110 | -0.96 $ · 58 % (nec. 84 %) · t -3.1 · 48 | -0.93 $ · 41 % (nec. 78 %) · t -8.4 · 164 | -0.36 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 1 | – | – |
| todo a +30 %, stop −20 % | -1.45 $ · 45 % (nec. 76 %) · t -7.5 · 190 | -0.78 $ · 48 % (nec. 70 %) · t -3.8 · 110 | -1.14 $ · 42 % (nec. 72 %) · t -3.4 · 48 | -0.81 $ · 29 % (nec. 60 %) · t -7.5 · 164 | -0.36 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 1 | – | – |
| todo a +50 %, stop −30 % | -2.16 $ · 29 % (nec. 66 %) · t -9.9 · 190 | -1.24 $ · 35 % (nec. 60 %) · t -4.8 · 110 | -2.04 $ · 25 % (nec. 64 %) · t -5.2 · 48 | -0.83 $ · 28 % (nec. 49 %) · t -5.6 · 164 | -0.36 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 1 | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.07 $ · 31 % (nec. 77 %) · t -11.1 · 190 | -1.14 $ · 45 % (nec. 76 %) · t -5.1 · 110 | -1.74 $ · 31 % (nec. 74 %) · t -5.0 · 48 | -0.99 $ · 34 % (nec. 69 %) · t -7.9 · 164 | -0.36 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 1 | – | – |
| salir a los 30 min (stop −30 %) | -3.39 $ · 8 % (nec. 70 %) · t -19.5 · 190 | -2.40 $ · 13 % (nec. 62 %) · t -9.9 · 110 | -2.85 $ · 8 % (nec. 59 %) · t -7.8 · 48 | -0.91 $ · 14 % (nec. 29 %) · t -3.1 · 164 | -0.04 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 1 | – | – |
| mitad a 2x, resto trailing 40 % | -2.91 $ · 11 % (nec. 53 %) · t -14.1 · 189 | -1.76 $ · 17 % (nec. 45 %) · t -6.2 · 109 | -2.44 $ · 13 % (nec. 51 %) · t -6.0 · 47 | -1.14 $ · 13 % (nec. 33 %) · t -6.6 · 164 | -0.36 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 1 | – | – |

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
