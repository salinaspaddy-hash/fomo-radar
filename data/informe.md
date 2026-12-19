# Prueba en papel del radar

Actualizado: 2026-12-19 03:20 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **361** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 361 | 7.8 % | 71 % | 8.3 % | -1344.26 $ | -1356.20 $ | -3.757 $ | -32.2 |
| Alertas de explosión | 250 | 7.2 % | 77 % | 8.8 % | -983.75 $ | -990.70 $ | -3.963 $ | -31.1 |
| Momentum | 102 | 7.8 % | 58 % | 7.8 % | -348.55 $ | -353.33 $ | -3.464 $ | -13.6 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 31 | 9.7 % | 73 % | 9.7 % | -92.46 $ | -94.76 $ | -3.057 $ | -8.4 |
| Sin filtro ENTRAR YA | 330 | 7.6 % | 71 % | 8.2 % | -1251.80 $ | -1261.44 $ | -3.823 $ | -31.2 |
| Anti-scam (todas) | 197 | 11.7 % | 66 % | 10.7 % | -600.94 $ | -611.59 $ | -3.105 $ | -17.5 |
| **Anti-scam desde 17/12 17:00** | 178 | 10.1 % | 69 % | 10.1 % | -578.74 $ | -588.52 $ | -3.306 $ | -19.3 |
| Rechazadas por anti-scam | 164 | 3.0 % | 89 % | 5.5 % | -743.32 $ | -744.61 $ | -4.540 $ | -38.7 |
| **Anti-scam v2 desde 17/12 18:50** | 116 | 10.3 % | 73 % | 9.5 % | -387.87 $ | -394.85 $ | -3.404 $ | -16.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 185 | 4.3 % | 75 % | 7.6 % | -792.71 $ | -795.59 $ | -4.301 $ | -31.7 |

Cierres: liquidez desaparecida (rug): 215, stop -30 %: 118, cierre a las 24h: 17, TP hecho; resto al stop: 11

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), EVE42 (+2.53 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 11 | 0.0 % | – | -42.97 $ | -43.66 $ | -3.969 $ | -8.3 |
| Azar + anti-scam v1 · plan | 9 | 0.0 % | – | -32.77 $ | -33.40 $ | -3.711 $ | -6.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 35 | 22.9 % | 89 % | -113.54 $ | -114.39 $ | -3.268 $ | -8.0 |
| 20 holders + anti-scam v2 · plan | 11 | 0.0 % | – | -43.81 $ | -44.51 $ | -4.046 $ | -9.5 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 6 · confluencia 98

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
| Confluencia anti-scam v2 · plan | 343 | 9.6 % | 37 % | -703.63 $ | -729.99 $ | -2.128 $ | -13.3 |
| Confluencia (3+ top) · plan | 401 | 9.2 % | 33 % | -807.92 $ | -838.77 $ | -2.092 $ | -11.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.10 $ · 8 % (nec. 65 %) · t -17.8 · 185 | -2.15 $ · 13 % (nec. 58 %) · t -9.5 · 110 | -2.58 $ · 10 % (nec. 52 %) · t -6.5 · 48 | -1.34 $ · 11 % (nec. 38 %) · t -8.6 · 158 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.21 $ · 59 % (nec. 86 %) · t -6.7 · 185 | -0.71 $ · 64 % (nec. 84 %) · t -3.8 · 110 | -0.96 $ · 58 % (nec. 84 %) · t -3.1 · 48 | -0.98 $ · 39 % (nec. 78 %) · t -8.7 · 158 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.49 $ · 44 % (nec. 76 %) · t -7.6 · 185 | -0.78 $ · 48 % (nec. 70 %) · t -3.8 · 110 | -1.14 $ · 42 % (nec. 72 %) · t -3.4 · 48 | -0.84 $ · 27 % (nec. 60 %) · t -7.8 · 158 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.20 $ · 28 % (nec. 66 %) · t -10.1 · 185 | -1.24 $ · 35 % (nec. 60 %) · t -4.8 · 110 | -2.04 $ · 25 % (nec. 64 %) · t -5.2 · 48 | -0.91 $ · 26 % (nec. 49 %) · t -6.2 · 158 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.05 $ · 31 % (nec. 77 %) · t -10.8 · 185 | -1.14 $ · 45 % (nec. 76 %) · t -5.1 · 110 | -1.74 $ · 31 % (nec. 74 %) · t -5.0 · 48 | -1.07 $ · 32 % (nec. 71 %) · t -8.7 · 158 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -3.35 $ · 9 % (nec. 70 %) · t -18.8 · 185 | -2.40 $ · 13 % (nec. 62 %) · t -9.9 · 110 | -2.85 $ · 8 % (nec. 59 %) · t -7.8 · 48 | -0.98 $ · 13 % (nec. 28 %) · t -3.4 · 158 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | -2.79 $ · 12 % (nec. 52 %) · t -12.9 · 177 | -1.76 $ · 17 % (nec. 45 %) · t -6.2 · 109 | -2.38 $ · 13 % (nec. 51 %) · t -5.8 · 46 | -1.23 $ · 11 % (nec. 32 %) · t -7.3 · 158 | -0.36 $ · 0 % · t – · 1 | – | – | – |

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
