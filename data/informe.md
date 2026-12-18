# Prueba en papel del radar

Actualizado: 2026-12-18 19:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **263** · abiertas: **27**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 263 | 8.7 % | 73 % | 9.9 % | -957.74 $ | -965.61 $ | -3.672 $ | -26.5 |
| Alertas de explosión | 183 | 8.7 % | 76 % | 10.4 % | -696.36 $ | -700.93 $ | -3.830 $ | -24.1 |
| Momentum | 73 | 6.8 % | 61 % | 9.6 % | -253.22 $ | -256.52 $ | -3.514 $ | -12.4 |
| Smart money | 7 | 28.6 % | 74 % | 0.0 % | -8.16 $ | -8.16 $ | -1.166 $ | -2.2 |
| Filtro ENTRAR YA | 25 | 12.0 % | 74 % | 12.0 % | -74.13 $ | -75.99 $ | -3.040 $ | -7.1 |
| Sin filtro ENTRAR YA | 238 | 8.4 % | 72 % | 9.7 % | -883.61 $ | -889.62 $ | -3.738 $ | -25.6 |
| Anti-scam (todas) | 156 | 12.2 % | 68 % | 12.2 % | -475.07 $ | -482.41 $ | -3.092 $ | -15.7 |
| **Anti-scam desde 17/12 17:00** | 137 | 10.2 % | 74 % | 11.7 % | -452.87 $ | -459.34 $ | -3.353 $ | -18.0 |
| Rechazadas por anti-scam | 107 | 3.7 % | 89 % | 6.5 % | -482.67 $ | -483.20 $ | -4.516 $ | -29.7 |
| **Anti-scam v2 desde 17/12 18:50** | 81 | 11.1 % | 72 % | 12.3 % | -270.92 $ | -275.24 $ | -3.398 $ | -13.6 |
| Rechazadas por v2 (desde 17/12 18:50) | 122 | 4.9 % | 87 % | 9.0 % | -523.15 $ | -524.62 $ | -4.300 $ | -27.7 |

Cierres: liquidez desaparecida (rug): 153, stop -30 %: 89, cierre a las 24h: 12, TP hecho; resto al stop: 9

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
| 20 holders · plan | 5 | 0.0 % | – | -22.30 $ | -22.53 $ | -4.506 $ | -7.2 |
| 20 holders + anti-scam v2 · plan | 3 | 0.0 % | – | -12.10 $ | -12.33 $ | -4.110 $ | -3.9 |
| Control sin filtro · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 101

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
| Confluencia anti-scam v2 · plan | 235 | 4.7 % | 52 % | -619.60 $ | -636.44 $ | -2.708 $ | -25.9 |
| Confluencia (3+ top) · plan | 281 | 4.6 % | 54 % | -748.33 $ | -767.98 $ | -2.733 $ | -29.2 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.35 $ · 7 % (nec. 68 %) · t -16.9 · 149 | -2.68 $ · 11 % (nec. 62 %) · t -8.8 · 72 | -3.13 $ · 9 % (nec. 58 %) · t -6.6 · 34 | -2.18 $ · 6 % (nec. 53 %) · t -6.9 · 32 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.30 $ · 61 % (nec. 87 %) · t -6.1 · 149 | -0.97 $ · 62 % (nec. 85 %) · t -3.6 · 72 | -1.24 $ · 59 % (nec. 86 %) · t -2.9 · 34 | -1.45 $ · 41 % (nec. 84 %) · t -3.9 · 32 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.60 $ · 47 % (nec. 78 %) · t -6.9 · 149 | -1.13 $ · 47 % (nec. 74 %) · t -3.8 · 72 | -1.63 $ · 38 % (nec. 76 %) · t -3.6 · 34 | -1.47 $ · 25 % (nec. 69 %) · t -4.0 · 32 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.14 $ · 35 % (nec. 68 %) · t -8.0 · 149 | -1.50 $ · 38 % (nec. 64 %) · t -4.2 · 72 | -2.32 $ · 29 % (nec. 68 %) · t -4.4 · 34 | -1.47 $ · 25 % (nec. 57 %) · t -3.5 · 32 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.09 $ · 30 % (nec. 67 %) · t -8.7 · 149 | -1.54 $ · 38 % (nec. 71 %) · t -4.8 · 72 | -2.07 $ · 26 % (nec. 65 %) · t -4.2 · 34 | -1.66 $ · 28 % (nec. 79 %) · t -4.5 · 32 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -4.14 $ · 4 % (nec. 72 %) · t -25.3 · 149 | -3.29 $ · 8 % (nec. 69 %) · t -11.3 · 72 | -3.69 $ · 6 % (nec. 51 %) · t -8.2 · 34 | -1.80 $ · 16 % (nec. 55 %) · t -4.4 · 32 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | +264.74 $ · 21 % (nec. 0 %) · t +1.0 · 53 | -0.61 $ · 26 % (nec. 39 %) · t -1.3 · 34 | -0.64 $ · 23 % (nec. 37 %) · t -0.9 · 13 | -1.68 $ · 7 % (nec. 37 %) · t -5.2 · 28 | -0.36 $ · 0 % · t – · 1 | – | – | – |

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
