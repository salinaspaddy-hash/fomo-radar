# Prueba en papel del radar

Actualizado: 2026-12-18 20:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **275** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 275 | 8.4 % | 73 % | 9.5 % | -1017.06 $ | -1025.21 $ | -3.728 $ | -27.9 |
| Alertas de explosión | 193 | 8.3 % | 76 % | 9.8 % | -745.48 $ | -750.26 $ | -3.887 $ | -25.6 |
| Momentum | 75 | 6.7 % | 61 % | 9.3 % | -263.42 $ | -266.78 $ | -3.557 $ | -12.8 |
| Smart money | 7 | 28.6 % | 74 % | 0.0 % | -8.16 $ | -8.16 $ | -1.166 $ | -2.2 |
| Filtro ENTRAR YA | 25 | 12.0 % | 74 % | 12.0 % | -74.13 $ | -75.99 $ | -3.040 $ | -7.1 |
| Sin filtro ENTRAR YA | 250 | 8.0 % | 73 % | 9.2 % | -942.93 $ | -949.21 $ | -3.797 $ | -27.1 |
| Anti-scam (todas) | 159 | 11.9 % | 68 % | 11.9 % | -488.49 $ | -496.04 $ | -3.120 $ | -16.1 |
| **Anti-scam desde 17/12 17:00** | 140 | 10.0 % | 74 % | 11.4 % | -466.29 $ | -472.97 $ | -3.378 $ | -18.5 |
| Rechazadas por anti-scam | 116 | 3.4 % | 89 % | 6.0 % | -528.57 $ | -529.17 $ | -4.562 $ | -32.3 |
| **Anti-scam v2 desde 17/12 18:50** | 83 | 10.8 % | 72 % | 12.0 % | -279.24 $ | -283.71 $ | -3.418 $ | -14.0 |
| Rechazadas por v2 (desde 17/12 18:50) | 132 | 4.5 % | 88 % | 8.3 % | -574.15 $ | -575.75 $ | -4.362 $ | -30.2 |

Cierres: liquidez desaparecida (rug): 164, stop -30 %: 90, cierre a las 24h: 12, TP hecho; resto al stop: 9

**Mejores:** CLANKER (+8.74 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 5 | 0.0 % | – | -19.12 $ | -19.52 $ | -3.903 $ | -4.9 |
| Azar + anti-scam v1 · plan | 5 | 0.0 % | – | -19.12 $ | -19.52 $ | -3.903 $ | -4.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 7 | 0.0 % | – | -32.50 $ | -32.73 $ | -4.676 $ | -10.5 |
| 20 holders + anti-scam v2 · plan | 4 | 0.0 % | – | -17.20 $ | -17.43 $ | -4.358 $ | -5.6 |
| Control sin filtro · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 110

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
| Confluencia anti-scam v2 · plan | 239 | 4.6 % | 52 % | -629.34 $ | -646.44 $ | -2.705 $ | -26.2 |
| Confluencia (3+ top) · plan | 285 | 4.6 % | 54 % | -758.06 $ | -777.98 $ | -2.730 $ | -29.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.32 $ · 7 % (nec. 68 %) · t -17.0 · 151 | -2.64 $ · 11 % (nec. 62 %) · t -9.1 · 76 | -3.06 $ · 8 % (nec. 57 %) · t -6.8 · 36 | -1.93 $ · 9 % (nec. 56 %) · t -7.7 · 45 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.29 $ · 60 % (nec. 87 %) · t -6.2 · 151 | -0.98 $ · 61 % (nec. 85 %) · t -3.8 · 76 | -1.28 $ · 56 % (nec. 86 %) · t -3.2 · 36 | -1.22 $ · 42 % (nec. 82 %) · t -4.3 · 45 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.59 $ · 46 % (nec. 78 %) · t -7.0 · 151 | -1.14 $ · 45 % (nec. 73 %) · t -4.1 · 76 | -1.62 $ · 36 % (nec. 75 %) · t -3.8 · 36 | -1.16 $ · 29 % (nec. 66 %) · t -4.1 · 45 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.14 $ · 34 % (nec. 68 %) · t -8.2 · 151 | -1.52 $ · 36 % (nec. 63 %) · t -4.5 · 76 | -2.30 $ · 28 % (nec. 68 %) · t -4.6 · 36 | -1.13 $ · 29 % (nec. 55 %) · t -3.3 · 45 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.09 $ · 29 % (nec. 68 %) · t -8.9 · 151 | -1.53 $ · 37 % (nec. 71 %) · t -5.0 · 76 | -2.06 $ · 25 % (nec. 64 %) · t -4.4 · 36 | -1.41 $ · 31 % (nec. 77 %) · t -4.9 · 45 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -4.04 $ · 4 % (nec. 71 %) · t -24.3 · 151 | -3.17 $ · 8 % (nec. 68 %) · t -11.2 · 76 | -3.56 $ · 6 % (nec. 50 %) · t -8.2 · 36 | -1.61 $ · 16 % (nec. 53 %) · t -5.1 · 45 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | +196.71 $ · 15 % (nec. 0 %) · t +1.0 · 71 | -1.34 $ · 20 % (nec. 45 %) · t -3.2 · 44 | -1.08 $ · 19 % (nec. 41 %) · t -1.7 · 16 | -1.57 $ · 9 % (nec. 35 %) · t -4.9 · 43 | -0.36 $ · 0 % · t – · 1 | – | – | – |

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
