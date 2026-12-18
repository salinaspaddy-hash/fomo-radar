# Prueba en papel del radar

Actualizado: 2026-12-18 21:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **286** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 286 | 8.7 % | 70 % | 9.8 % | -1042.95 $ | -1051.82 $ | -3.678 $ | -26.9 |
| Alertas de explosión | 202 | 8.4 % | 76 % | 9.9 % | -774.37 $ | -779.64 $ | -3.860 $ | -25.9 |
| Momentum | 77 | 7.8 % | 54 % | 10.4 % | -260.42 $ | -264.01 $ | -3.429 $ | -11.1 |
| Smart money | 7 | 28.6 % | 74 % | 0.0 % | -8.16 $ | -8.16 $ | -1.166 $ | -2.2 |
| Filtro ENTRAR YA | 27 | 11.1 % | 73 % | 11.1 % | -77.82 $ | -79.79 $ | -2.955 $ | -7.4 |
| Sin filtro ENTRAR YA | 259 | 8.5 % | 70 % | 9.7 % | -965.14 $ | -972.03 $ | -3.753 $ | -25.9 |
| Anti-scam (todas) | 166 | 12.0 % | 64 % | 12.0 % | -499.79 $ | -507.93 $ | -3.060 $ | -15.4 |
| **Anti-scam desde 17/12 17:00** | 147 | 10.2 % | 68 % | 11.6 % | -477.59 $ | -484.86 $ | -3.298 $ | -17.1 |
| Rechazadas por anti-scam | 120 | 4.2 % | 89 % | 6.7 % | -543.16 $ | -543.89 $ | -4.532 $ | -31.6 |
| **Anti-scam v2 desde 17/12 18:50** | 88 | 10.2 % | 72 % | 11.4 % | -296.73 $ | -301.45 $ | -3.426 $ | -14.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 138 | 5.8 % | 75 % | 9.4 % | -582.55 $ | -584.61 $ | -4.236 $ | -25.1 |

Cierres: liquidez desaparecida (rug): 170, stop -30 %: 92, cierre a las 24h: 14, TP hecho; resto al stop: 10

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 6 | 0.0 % | – | -20.95 $ | -21.45 $ | -3.575 $ | -4.9 |
| Azar + anti-scam v1 · plan | 6 | 0.0 % | – | -20.95 $ | -21.45 $ | -3.575 $ | -4.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 10 | 10.0 % | 95 % | -36.49 $ | -36.92 $ | -3.692 $ | -5.9 |
| 20 holders + anti-scam v2 · plan | 6 | 0.0 % | – | -21.39 $ | -21.83 $ | -3.638 $ | -5.3 |
| Control sin filtro · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 115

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
| Confluencia anti-scam v2 · plan | 251 | 5.6 % | 37 % | -607.57 $ | -625.53 $ | -2.492 $ | -15.6 |
| Confluencia (3+ top) · plan | 298 | 5.4 % | 39 % | -741.40 $ | -762.17 $ | -2.558 $ | -18.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.21 $ · 7 % (nec. 63 %) · t -16.1 · 156 | -2.47 $ · 11 % (nec. 56 %) · t -8.4 · 81 | -2.77 $ · 10 % (nec. 50 %) · t -5.8 · 39 | -1.80 $ · 8 % (nec. 47 %) · t -8.6 · 63 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.26 $ · 60 % (nec. 87 %) · t -6.2 · 156 | -0.95 $ · 60 % (nec. 85 %) · t -3.9 · 81 | -1.20 $ · 56 % (nec. 85 %) · t -3.2 · 39 | -1.25 $ · 37 % (nec. 80 %) · t -5.9 · 63 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.54 $ · 46 % (nec. 78 %) · t -6.9 · 156 | -1.07 $ · 46 % (nec. 73 %) · t -4.0 · 81 | -1.48 $ · 38 % (nec. 75 %) · t -3.7 · 39 | -1.15 $ · 24 % (nec. 64 %) · t -5.5 · 63 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.10 $ · 33 % (nec. 67 %) · t -8.2 · 156 | -1.48 $ · 35 % (nec. 62 %) · t -4.6 · 81 | -2.17 $ · 28 % (nec. 67 %) · t -4.6 · 39 | -1.21 $ · 24 % (nec. 53 %) · t -4.6 · 63 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.04 $ · 30 % (nec. 69 %) · t -8.9 · 156 | -1.48 $ · 38 % (nec. 72 %) · t -5.1 · 81 | -1.94 $ · 28 % (nec. 68 %) · t -4.4 · 39 | -1.42 $ · 25 % (nec. 73 %) · t -6.5 · 63 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -3.95 $ · 4 % (nec. 72 %) · t -23.6 · 156 | -3.04 $ · 9 % (nec. 68 %) · t -11.1 · 81 | -3.36 $ · 8 % (nec. 56 %) · t -7.9 · 39 | -1.54 $ · 13 % (nec. 47 %) · t -6.1 · 63 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | +158.23 $ · 15 % (nec. 0 %) · t +1.0 · 88 | -1.30 $ · 20 % (nec. 42 %) · t -3.2 · 54 | -1.01 $ · 20 % (nec. 38 %) · t -1.6 · 20 | -1.54 $ · 8 % (nec. 33 %) · t -6.2 · 61 | -0.36 $ · 0 % · t – · 1 | – | – | – |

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
