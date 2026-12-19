# Prueba en papel del radar

Actualizado: 2026-12-19 05:36 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **381** · abiertas: **23**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 381 | 7.3 % | 71 % | 7.9 % | -1426.03 $ | -1438.50 $ | -3.776 $ | -33.8 |
| Alertas de explosión | 262 | 6.9 % | 78 % | 8.4 % | -1040.37 $ | -1047.40 $ | -3.998 $ | -32.6 |
| Momentum | 110 | 7.3 % | 57 % | 7.3 % | -373.71 $ | -378.93 $ | -3.445 $ | -14.4 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 31 | 9.7 % | 73 % | 9.7 % | -92.46 $ | -94.76 $ | -3.057 $ | -8.4 |
| Sin filtro ENTRAR YA | 350 | 7.1 % | 71 % | 7.7 % | -1333.57 $ | -1343.74 $ | -3.839 $ | -32.8 |
| Anti-scam (todas) | 202 | 11.4 % | 66 % | 10.4 % | -612.61 $ | -623.56 $ | -3.087 $ | -17.8 |
| **Anti-scam desde 17/12 17:00** | 183 | 9.8 % | 69 % | 9.8 % | -590.41 $ | -600.49 $ | -3.281 $ | -19.6 |
| Rechazadas por anti-scam | 179 | 2.8 % | 89 % | 5.0 % | -813.43 $ | -814.94 $ | -4.553 $ | -41.4 |
| **Anti-scam v2 desde 17/12 18:50** | 119 | 10.1 % | 73 % | 9.2 % | -393.58 $ | -400.67 $ | -3.367 $ | -16.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 202 | 4.0 % | 75 % | 6.9 % | -868.78 $ | -872.07 $ | -4.317 $ | -34.1 |

Cierres: liquidez desaparecida (rug): 228, stop -30 %: 124, cierre a las 24h: 18, TP hecho; resto al stop: 11

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), EVE42 (+2.53 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 16 | 0.0 % | – | -52.75 $ | -53.96 $ | -3.373 $ | -7.1 |
| Azar + anti-scam v1 · plan | 14 | 0.0 % | – | -42.55 $ | -43.70 $ | -3.121 $ | -6.1 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 44 | 20.5 % | 90 % | -148.51 $ | -149.53 $ | -3.398 $ | -9.7 |
| 20 holders + anti-scam v2 · plan | 15 | 0.0 % | – | -61.03 $ | -61.89 $ | -4.126 $ | -11.4 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 105

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 4 | 0.0 % | – | -3.95 $ | -4.19 $ | -1.048 $ | -2.3 |
| Copia top semanal · espejo | 3 | 0.0 % | – | -1.66 $ | -1.90 $ | -0.633 $ | -3.6 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 1 | 0.0 % | – | -0.61 $ | -0.61 $ | -0.611 $ | – |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 3 | 0.0 % | – | -3.12 $ | -3.24 $ | -1.081 $ | -1.7 |
| Copia anti-scam v2 · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Confluencia anti-scam v2 · plan | 371 | 8.9 % | 37 % | -771.08 $ | -799.29 $ | -2.154 $ | -14.4 |
| Confluencia (3+ top) · plan | 431 | 8.6 % | 33 % | -879.15 $ | -911.96 $ | -2.116 $ | -12.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.37 $ · 7 % (nec. 68 %) · t -23.3 · 250 | -2.26 $ · 13 % (nec. 61 %) · t -10.8 · 129 | -2.82 $ · 10 % (nec. 56 %) · t -8.1 · 59 | -1.37 $ · 14 % (nec. 44 %) · t -9.7 · 197 | -0.36 $ · 0 % · t – · 1 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.27 $ · 59 % (nec. 87 %) · t -8.1 · 250 | -0.60 $ · 66 % (nec. 83 %) · t -3.6 · 129 | -1.00 $ · 59 % (nec. 85 %) · t -3.5 · 59 | -0.99 $ · 42 % (nec. 79 %) · t -8.9 · 197 | -0.36 $ · 0 % · t – · 1 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.62 $ · 43 % (nec. 77 %) · t -9.4 · 250 | -0.71 $ · 49 % (nec. 70 %) · t -3.9 · 129 | -1.19 $ · 44 % (nec. 74 %) · t -3.7 · 59 | -0.89 $ · 28 % (nec. 61 %) · t -8.4 · 197 | -0.36 $ · 0 % · t – · 1 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.23 $ · 29 % (nec. 67 %) · t -11.6 · 250 | -1.19 $ · 36 % (nec. 60 %) · t -5.0 · 129 | -2.00 $ · 27 % (nec. 64 %) · t -5.4 · 59 | -0.95 $ · 27 % (nec. 51 %) · t -6.8 · 197 | -0.36 $ · 0 % · t – · 1 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.22 $ · 28 % (nec. 77 %) · t -13.7 · 250 | -1.06 $ · 47 % (nec. 75 %) · t -5.3 · 129 | -1.85 $ · 31 % (nec. 75 %) · t -5.8 · 59 | -1.07 $ · 33 % (nec. 69 %) · t -8.6 · 197 | -0.36 $ · 0 % · t – · 1 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.57 $ · 8 % (nec. 68 %) · t -23.6 · 250 | -2.43 $ · 13 % (nec. 60 %) · t -10.3 · 129 | -2.92 $ · 10 % (nec. 57 %) · t -8.1 · 59 | -1.06 $ · 13 % (nec. 31 %) · t -4.2 · 197 | -0.04 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.17 $ · 10 % (nec. 54 %) · t -18.3 · 250 | -1.91 $ · 17 % (nec. 47 %) · t -7.3 · 129 | -2.71 $ · 12 % (nec. 52 %) · t -7.4 · 59 | -1.22 $ · 14 % (nec. 35 %) · t -7.6 · 197 | -0.36 $ · 0 % · t – · 1 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.29 $ · 0 % · t -11.4 · 18 | -1.91 $ · 0 % · t – · 1 | -3.22 $ · 0 % · t -3.7 · 6 | – | – | -5.10 $ · 0 % · t – · 1 | -4.30 $ · 0 % · t -5.4 · 6 | – |
| todo a +20 %, stop −30 % | -1.86 $ · 50 % (nec. 87 %) · t -2.8 · 18 | -1.91 $ · 0 % · t – · 1 | -2.10 $ · 33 % (nec. 84 %) · t -2.0 · 6 | – | – | +0.66 $ · 100 % · t – · 1 | -0.30 $ · 83 % (nec. 89 %) · t -0.3 · 6 | – |
| todo a +30 %, stop −20 % | -2.05 $ · 39 % (nec. 78 %) · t -3.0 · 18 | -1.43 $ · 0 % · t – · 1 | -1.15 $ · 33 % (nec. 67 %) · t -1.2 · 6 | – | – | +1.14 $ · 100 % · t – · 1 | -0.94 $ · 67 % (nec. 82 %) · t -0.7 · 6 | – |
| todo a +50 %, stop −30 % | -2.96 $ · 22 % (nec. 68 %) · t -4.1 · 18 | -1.91 $ · 0 % · t – · 1 | -1.62 $ · 33 % (nec. 62 %) · t -1.2 · 6 | – | – | -5.10 $ · 0 % · t – · 1 | -1.50 $ · 50 % (nec. 71 %) · t -0.9 · 6 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.01 $ · 17 % (nec. 77 %) · t -5.2 · 18 | -1.91 $ · 0 % · t – · 1 | -2.19 $ · 17 % (nec. 53 %) · t -1.9 · 6 | – | – | -2.02 $ · 0 % · t – · 1 | -1.86 $ · 33 % (nec. 70 %) · t -1.5 · 6 | – |
| salir a los 30 min (stop −30 %) | -4.56 $ · 0 % · t -15.5 · 18 | -1.91 $ · 0 % · t – · 1 | -4.02 $ · 0 % · t -5.9 · 6 | – | – | -5.10 $ · 0 % · t – · 1 | -5.10 $ · 0 % · t – · 6 | – |
| mitad a 2x, resto trailing 40 % | -4.04 $ · 6 % (nec. 52 %) · t -7.2 · 18 | -1.91 $ · 0 % · t – · 1 | -2.48 $ · 17 % (nec. 48 %) · t -1.7 · 6 | – | – | -5.10 $ · 0 % · t – · 1 | -4.30 $ · 0 % · t -5.4 · 6 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
