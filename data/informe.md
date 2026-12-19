# Prueba en papel del radar

Actualizado: 2026-12-19 04:06 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **371** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 371 | 7.5 % | 71 % | 8.1 % | -1385.19 $ | -1397.37 $ | -3.766 $ | -33.0 |
| Alertas de explosión | 256 | 7.0 % | 77 % | 8.6 % | -1011.18 $ | -1018.13 $ | -3.977 $ | -31.8 |
| Momentum | 106 | 7.5 % | 57 % | 7.5 % | -362.05 $ | -367.07 $ | -3.463 $ | -14.0 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 31 | 9.7 % | 73 % | 9.7 % | -92.46 $ | -94.76 $ | -3.057 $ | -8.4 |
| Sin filtro ENTRAR YA | 340 | 7.4 % | 71 % | 7.9 % | -1292.73 $ | -1302.61 $ | -3.831 $ | -32.0 |
| Anti-scam (todas) | 199 | 11.6 % | 66 % | 10.6 % | -604.24 $ | -615.01 $ | -3.090 $ | -17.6 |
| **Anti-scam desde 17/12 17:00** | 180 | 10.0 % | 69 % | 10.0 % | -582.04 $ | -591.94 $ | -3.289 $ | -19.3 |
| Rechazadas por anti-scam | 172 | 2.9 % | 89 % | 5.2 % | -780.95 $ | -782.36 $ | -4.549 $ | -40.1 |
| **Anti-scam v2 desde 17/12 18:50** | 118 | 10.2 % | 73 % | 9.3 % | -391.17 $ | -398.26 $ | -3.375 $ | -16.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 193 | 4.1 % | 75 % | 7.3 % | -830.34 $ | -833.35 $ | -4.318 $ | -32.9 |

Cierres: liquidez desaparecida (rug): 222, stop -30 %: 120, cierre a las 24h: 18, TP hecho; resto al stop: 11

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), EVE42 (+2.53 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 13 | 0.0 % | – | -45.83 $ | -46.75 $ | -3.596 $ | -7.3 |
| Azar + anti-scam v1 · plan | 11 | 0.0 % | – | -35.63 $ | -36.48 $ | -3.317 $ | -6.1 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 37 | 21.6 % | 89 % | -120.55 $ | -121.51 $ | -3.284 $ | -8.4 |
| 20 holders + anti-scam v2 · plan | 13 | 0.0 % | – | -50.83 $ | -51.62 $ | -3.971 $ | -9.9 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 97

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
| Confluencia anti-scam v2 · plan | 354 | 9.3 % | 37 % | -731.37 $ | -758.40 $ | -2.142 $ | -13.8 |
| Confluencia (3+ top) · plan | 413 | 9.0 % | 33 % | -837.52 $ | -869.14 $ | -2.104 $ | -11.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.24 $ · 7 % (nec. 66 %) · t -20.5 · 213 | -2.24 $ · 12 % (nec. 59 %) · t -10.3 · 118 | -2.63 $ · 10 % (nec. 52 %) · t -7.1 · 52 | -1.29 $ · 14 % (nec. 41 %) · t -8.4 · 171 | -0.36 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 2 | -5.13 $ · 0 % · t -284.4 · 4 | – |
| todo a +20 %, stop −30 % | -1.19 $ · 60 % (nec. 86 %) · t -7.1 · 213 | -0.66 $ · 64 % (nec. 83 %) · t -3.8 · 118 | -1.00 $ · 58 % (nec. 84 %) · t -3.3 · 52 | -0.93 $ · 43 % (nec. 79 %) · t -8.2 · 171 | -0.36 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 2 | -3.69 $ · 25 % (nec. 89 %) · t -2.5 · 4 | – |
| todo a +30 %, stop −20 % | -1.54 $ · 43 % (nec. 77 %) · t -8.4 · 213 | -0.74 $ · 48 % (nec. 70 %) · t -3.8 · 118 | -1.14 $ · 42 % (nec. 73 %) · t -3.5 · 52 | -0.83 $ · 29 % (nec. 61 %) · t -7.5 · 171 | -0.36 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 2 | -3.57 $ · 25 % (nec. 82 %) · t -2.3 · 4 | – |
| todo a +50 %, stop −30 % | -2.23 $ · 28 % (nec. 66 %) · t -10.9 · 213 | -1.27 $ · 34 % (nec. 60 %) · t -5.1 · 118 | -2.00 $ · 25 % (nec. 64 %) · t -5.3 · 52 | -0.86 $ · 28 % (nec. 50 %) · t -5.8 · 171 | -0.36 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 2 | -3.33 $ · 25 % (nec. 71 %) · t -1.8 · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.14 $ · 30 % (nec. 77 %) · t -12.3 · 213 | -1.14 $ · 45 % (nec. 76 %) · t -5.4 · 118 | -1.78 $ · 31 % (nec. 75 %) · t -5.4 · 52 | -1.01 $ · 34 % (nec. 70 %) · t -7.9 · 171 | -0.36 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 2 | -4.36 $ · 0 % · t -5.6 · 4 | – |
| salir a los 30 min (stop −30 %) | -3.46 $ · 8 % (nec. 71 %) · t -21.5 · 213 | -2.44 $ · 13 % (nec. 63 %) · t -10.4 · 118 | -2.85 $ · 10 % (nec. 64 %) · t -8.1 · 52 | -0.93 $ · 14 % (nec. 29 %) · t -3.3 · 171 | -0.04 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 2 | -5.13 $ · 0 % · t -284.4 · 4 | – |
| mitad a 2x, resto trailing 40 % | -3.04 $ · 10 % (nec. 53 %) · t -16.1 · 213 | -1.90 $ · 16 % (nec. 46 %) · t -7.1 · 118 | -2.56 $ · 12 % (nec. 52 %) · t -6.7 · 52 | -1.13 $ · 14 % (nec. 34 %) · t -6.5 · 171 | -0.36 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 2 | -5.13 $ · 0 % · t -284.4 · 4 | – |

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
