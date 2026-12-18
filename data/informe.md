# Prueba en papel del radar

Actualizado: 2026-12-18 21:19 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **289** · abiertas: **27**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 289 | 8.7 % | 70 % | 9.7 % | -1052.87 $ | -1061.82 $ | -3.674 $ | -27.1 |
| Alertas de explosión | 203 | 8.4 % | 76 % | 9.9 % | -777.08 $ | -782.45 $ | -3.854 $ | -26.0 |
| Momentum | 79 | 7.6 % | 54 % | 10.1 % | -267.63 $ | -271.22 $ | -3.433 $ | -11.3 |
| Smart money | 7 | 28.6 % | 74 % | 0.0 % | -8.16 $ | -8.16 $ | -1.166 $ | -2.2 |
| Filtro ENTRAR YA | 27 | 11.1 % | 73 % | 11.1 % | -77.82 $ | -79.79 $ | -2.955 $ | -7.4 |
| Sin filtro ENTRAR YA | 262 | 8.4 % | 70 % | 9.5 % | -975.05 $ | -982.04 $ | -3.748 $ | -26.1 |
| Anti-scam (todas) | 167 | 12.0 % | 64 % | 12.0 % | -502.50 $ | -510.73 $ | -3.058 $ | -15.5 |
| **Anti-scam desde 17/12 17:00** | 148 | 10.1 % | 68 % | 11.5 % | -480.30 $ | -487.66 $ | -3.295 $ | -17.2 |
| Rechazadas por anti-scam | 122 | 4.1 % | 89 % | 6.6 % | -550.36 $ | -551.10 $ | -4.517 $ | -31.7 |
| **Anti-scam v2 desde 17/12 18:50** | 89 | 10.1 % | 72 % | 11.2 % | -299.44 $ | -304.25 $ | -3.419 $ | -14.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 140 | 5.7 % | 75 % | 9.3 % | -589.75 $ | -591.82 $ | -4.227 $ | -25.2 |

Cierres: liquidez desaparecida (rug): 171, stop -30 %: 94, cierre a las 24h: 14, TP hecho; resto al stop: 10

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
| 20 holders · plan | 11 | 9.1 % | 95 % | -41.59 $ | -42.02 $ | -3.820 $ | -6.6 |
| 20 holders + anti-scam v2 · plan | 6 | 0.0 % | – | -21.39 $ | -21.83 $ | -3.638 $ | -5.3 |
| Control sin filtro · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 104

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
| Confluencia anti-scam v2 · plan | 261 | 5.4 % | 37 % | -632.78 $ | -651.63 $ | -2.497 $ | -16.2 |
| Confluencia (3+ top) · plan | 308 | 5.2 % | 39 % | -766.60 $ | -788.27 $ | -2.559 $ | -19.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.20 $ · 7 % (nec. 63 %) · t -16.1 · 156 | -2.46 $ · 11 % (nec. 56 %) · t -8.6 · 83 | -2.77 $ · 10 % (nec. 50 %) · t -5.8 · 39 | -1.80 $ · 8 % (nec. 47 %) · t -8.9 · 65 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.26 $ · 60 % (nec. 87 %) · t -6.2 · 156 | -0.92 $ · 61 % (nec. 85 %) · t -3.8 · 83 | -1.20 $ · 56 % (nec. 85 %) · t -3.2 · 39 | -1.20 $ · 38 % (nec. 81 %) · t -5.7 · 65 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.54 $ · 46 % (nec. 78 %) · t -6.9 · 156 | -1.02 $ · 47 % (nec. 73 %) · t -3.9 · 83 | -1.48 $ · 38 % (nec. 75 %) · t -3.7 · 39 | -1.12 $ · 25 % (nec. 64 %) · t -5.5 · 65 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.15 $ · 32 % (nec. 67 %) · t -8.5 · 156 | -1.49 $ · 34 % (nec. 62 %) · t -4.7 · 83 | -2.17 $ · 28 % (nec. 67 %) · t -4.6 · 39 | -1.23 $ · 23 % (nec. 52 %) · t -4.9 · 65 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.04 $ · 31 % (nec. 70 %) · t -9.0 · 156 | -1.44 $ · 40 % (nec. 73 %) · t -5.1 · 83 | -1.94 $ · 28 % (nec. 68 %) · t -4.4 · 39 | -1.41 $ · 26 % (nec. 74 %) · t -6.6 · 65 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -3.88 $ · 5 % (nec. 74 %) · t -22.7 · 156 | -2.97 $ · 10 % (nec. 70 %) · t -10.9 · 83 | -3.36 $ · 8 % (nec. 56 %) · t -7.9 · 39 | -1.55 $ · 12 % (nec. 47 %) · t -6.4 · 65 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | +134.68 $ · 14 % (nec. 0 %) · t +1.0 · 103 | -1.60 $ · 19 % (nec. 45 %) · t -4.2 · 64 | -1.55 $ · 17 % (nec. 42 %) · t -2.4 · 23 | -1.55 $ · 8 % (nec. 33 %) · t -6.4 · 63 | -0.36 $ · 0 % · t – · 1 | – | – | – |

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
