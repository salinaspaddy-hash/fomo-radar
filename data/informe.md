# Prueba en papel del radar

Actualizado: 2026-12-19 04:21 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **374** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 374 | 7.5 % | 71 % | 8.0 % | -1396.38 $ | -1408.64 $ | -3.766 $ | -33.2 |
| Alertas de explosión | 257 | 7.0 % | 77 % | 8.6 % | -1014.87 $ | -1021.90 $ | -3.976 $ | -31.9 |
| Momentum | 108 | 7.4 % | 57 % | 7.4 % | -369.56 $ | -374.58 $ | -3.468 $ | -14.2 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 31 | 9.7 % | 73 % | 9.7 % | -92.46 $ | -94.76 $ | -3.057 $ | -8.4 |
| Sin filtro ENTRAR YA | 343 | 7.3 % | 71 % | 7.9 % | -1303.92 $ | -1313.89 $ | -3.831 $ | -32.2 |
| Anti-scam (todas) | 201 | 11.4 % | 66 % | 10.4 % | -610.33 $ | -621.18 $ | -3.090 $ | -17.7 |
| **Anti-scam desde 17/12 17:00** | 182 | 9.9 % | 69 % | 9.9 % | -588.14 $ | -598.12 $ | -3.286 $ | -19.5 |
| Rechazadas por anti-scam | 173 | 2.9 % | 89 % | 5.2 % | -786.05 $ | -787.46 $ | -4.552 $ | -40.4 |
| **Anti-scam v2 desde 17/12 18:50** | 119 | 10.1 % | 73 % | 9.2 % | -393.58 $ | -400.67 $ | -3.367 $ | -16.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 195 | 4.1 % | 75 % | 7.2 % | -839.13 $ | -842.22 $ | -4.319 $ | -33.3 |

Cierres: liquidez desaparecida (rug): 223, stop -30 %: 122, cierre a las 24h: 18, TP hecho; resto al stop: 11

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
| 20 holders · plan | 39 | 20.5 % | 89 % | -128.21 $ | -129.16 $ | -3.312 $ | -8.8 |
| 20 holders + anti-scam v2 · plan | 13 | 0.0 % | – | -50.83 $ | -51.62 $ | -3.971 $ | -9.9 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 97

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
| Confluencia anti-scam v2 · plan | 358 | 9.2 % | 37 % | -738.45 $ | -765.70 $ | -2.139 $ | -13.9 |
| Confluencia (3+ top) · plan | 418 | 8.9 % | 33 % | -846.52 $ | -878.36 $ | -2.101 $ | -12.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.30 $ · 7 % (nec. 66 %) · t -21.5 · 222 | -2.29 $ · 12 % (nec. 59 %) · t -10.6 · 120 | -2.77 $ · 9 % (nec. 53 %) · t -7.7 · 55 | -1.28 $ · 14 % (nec. 42 %) · t -8.3 · 173 | -0.36 $ · 0 % · t – · 1 | -4.21 $ · 0 % · t -4.4 · 5 | -4.32 $ · 0 % · t -5.4 · 6 | – |
| todo a +20 %, stop −30 % | -1.28 $ · 59 % (nec. 87 %) · t -7.7 · 222 | -0.64 $ · 65 % (nec. 83 %) · t -3.7 · 120 | -1.12 $ · 56 % (nec. 85 %) · t -3.7 · 55 | -0.92 $ · 43 % (nec. 79 %) · t -8.1 · 173 | -0.36 $ · 0 % · t – · 1 | -1.75 $ · 60 % (nec. 91 %) · t -1.3 · 5 | -3.20 $ · 33 % (nec. 89 %) · t -2.6 · 6 | – |
| todo a +30 %, stop −20 % | -1.62 $ · 42 % (nec. 77 %) · t -9.0 · 222 | -0.73 $ · 48 % (nec. 69 %) · t -3.8 · 120 | -1.24 $ · 42 % (nec. 74 %) · t -3.8 · 55 | -0.81 $ · 30 % (nec. 61 %) · t -7.4 · 173 | -0.36 $ · 0 % · t – · 1 | -1.46 $ · 60 % (nec. 84 %) · t -1.0 · 5 | -3.04 $ · 33 % (nec. 82 %) · t -2.3 · 6 | – |
| todo a +50 %, stop −30 % | -2.27 $ · 28 % (nec. 66 %) · t -11.3 · 222 | -1.21 $ · 35 % (nec. 60 %) · t -4.9 · 120 | -2.04 $ · 25 % (nec. 64 %) · t -5.5 · 55 | -0.83 $ · 29 % (nec. 50 %) · t -5.6 · 173 | -0.36 $ · 0 % · t – · 1 | -0.90 $ · 60 % (nec. 73 %) · t -0.5 · 5 | -2.72 $ · 33 % (nec. 71 %) · t -1.8 · 6 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 29 % (nec. 78 %) · t -12.8 · 222 | -1.12 $ · 46 % (nec. 77 %) · t -5.4 · 120 | -1.86 $ · 31 % (nec. 77 %) · t -5.7 · 55 | -0.99 $ · 35 % (nec. 69 %) · t -7.7 · 173 | -0.36 $ · 0 % · t – · 1 | -2.39 $ · 20 % (nec. 58 %) · t -1.7 · 5 | -3.29 $ · 17 % (nec. 62 %) · t -2.5 · 6 | – |
| salir a los 30 min (stop −30 %) | -3.51 $ · 8 % (nec. 72 %) · t -22.4 · 222 | -2.48 $ · 12 % (nec. 64 %) · t -10.7 · 120 | -2.97 $ · 9 % (nec. 65 %) · t -8.7 · 55 | -0.92 $ · 14 % (nec. 29 %) · t -3.3 · 173 | -0.04 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 5 | -5.12 $ · 0 % · t -388.6 · 6 | – |
| mitad a 2x, resto trailing 40 % | -3.11 $ · 9 % (nec. 53 %) · t -17.0 · 222 | -1.96 $ · 16 % (nec. 46 %) · t -7.3 · 120 | -2.70 $ · 11 % (nec. 52 %) · t -7.3 · 55 | -1.12 $ · 14 % (nec. 34 %) · t -6.5 · 173 | -0.36 $ · 0 % · t – · 1 | -4.21 $ · 0 % · t -4.4 · 5 | -4.32 $ · 0 % · t -5.4 · 6 | – |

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
