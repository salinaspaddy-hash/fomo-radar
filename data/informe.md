# Prueba en papel del radar

Actualizado: 2026-12-18 17:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **246** · abiertas: **24**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 246 | 9.3 % | 73 % | 10.6 % | -891.00 $ | -898.28 $ | -3.652 $ | -25.2 |
| Alertas de explosión | 173 | 9.2 % | 76 % | 11.0 % | -645.36 $ | -649.80 $ | -3.756 $ | -22.6 |
| Momentum | 67 | 7.5 % | 62 % | 10.4 % | -238.27 $ | -241.10 $ | -3.599 $ | -12.1 |
| Smart money | 6 | 33.3 % | 77 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ | -2.0 |
| Filtro ENTRAR YA | 25 | 12.0 % | 74 % | 12.0 % | -74.13 $ | -75.99 $ | -3.040 $ | -7.1 |
| Sin filtro ENTRAR YA | 221 | 9.0 % | 72 % | 10.4 % | -816.87 $ | -822.28 $ | -3.721 $ | -24.2 |
| Anti-scam (todas) | 148 | 12.8 % | 68 % | 12.8 % | -454.23 $ | -461.04 $ | -3.115 $ | -15.3 |
| **Anti-scam desde 17/12 17:00** | 129 | 10.9 % | 74 % | 12.4 % | -432.03 $ | -437.97 $ | -3.395 $ | -17.7 |
| Rechazadas por anti-scam | 98 | 4.1 % | 89 % | 7.1 % | -436.77 $ | -437.24 $ | -4.462 $ | -27.0 |
| **Anti-scam v2 desde 17/12 18:50** | 76 | 11.8 % | 72 % | 13.2 % | -251.62 $ | -255.66 $ | -3.364 $ | -12.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 113 | 5.3 % | 87 % | 9.7 % | -477.25 $ | -478.66 $ | -4.236 $ | -25.5 |

Cierres: liquidez desaparecida (rug): 141, stop -30 %: 87, cierre a las 24h: 9, TP hecho; resto al stop: 9

**Mejores:** CLANKER (+8.74 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 4 | 0.0 % | – | -17.33 $ | -17.62 $ | -4.405 $ | -5.6 |
| Azar + anti-scam v1 · plan | 4 | 0.0 % | – | -17.33 $ | -17.62 $ | -4.405 $ | -5.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1 | 0.0 % | – | -5.10 $ | -5.10 $ | -5.100 $ | – |
| 20 holders + anti-scam v2 · plan | 0 | – | – | – | – | – | – |
| Control sin filtro · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 5 · confluencia 104

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia top semanal · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Copia backtest+ · plan | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia backtest+ · espejo | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia resto del top · espejo | 1 | 0.0 % | – | -0.61 $ | -0.61 $ | -0.611 $ | – |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia anti-scam v2 · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Confluencia anti-scam v2 · plan | 218 | 3.7 % | 52 % | -589.74 $ | -605.32 $ | -2.777 $ | -27.6 |
| Confluencia (3+ top) · plan | 259 | 3.9 % | 54 % | -701.50 $ | -719.56 $ | -2.778 $ | -30.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.52 $ · 6 % (nec. 66 %) · t -17.2 · 138 | -2.94 $ · 10 % (nec. 60 %) · t -8.5 · 61 | -3.57 $ · 3 % (nec. 37 %) · t -7.1 · 29 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| todo a +20 %, stop −30 % | -1.37 $ · 62 % (nec. 88 %) · t -6.0 · 138 | -1.06 $ · 64 % (nec. 86 %) · t -3.4 · 61 | -1.45 $ · 55 % (nec. 86 %) · t -3.0 · 29 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| todo a +30 %, stop −20 % | -1.68 $ · 49 % (nec. 79 %) · t -6.7 · 138 | -1.20 $ · 51 % (nec. 76 %) · t -3.5 · 61 | -1.84 $ · 38 % (nec. 77 %) · t -3.6 · 29 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| todo a +50 %, stop −30 % | -2.22 $ · 36 % (nec. 69 %) · t -7.8 · 138 | -1.57 $ · 41 % (nec. 66 %) · t -3.7 · 61 | -2.65 $ · 28 % (nec. 68 %) · t -4.5 · 29 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.19 $ · 30 % (nec. 68 %) · t -8.5 · 138 | -1.66 $ · 39 % (nec. 72 %) · t -4.5 · 61 | -2.37 $ · 24 % (nec. 65 %) · t -4.3 · 29 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| salir a los 30 min (stop −30 %) | -4.46 $ · 3 % (nec. 85 %) · t -33.0 · 138 | -3.85 $ · 7 % (nec. 84 %) · t -14.7 · 61 | -4.40 $ · 3 % (nec. 79 %) · t -14.2 · 29 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| mitad a 2x, resto trailing 40 % | +380.06 $ · 24 % (nec. 0 %) · t +1.0 · 37 | -0.24 $ · 33 % (nec. 38 %) · t -0.4 · 21 | -1.09 $ · 14 % (nec. 31 %) · t -1.0 · 7 | – | – | – | – | – |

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
