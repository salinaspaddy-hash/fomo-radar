# Prueba en papel del radar

Actualizado: 2026-12-18 17:35 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **244** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 244 | 9.4 % | 73 % | 10.7 % | -882.60 $ | -889.88 $ | -3.647 $ | -25.0 |
| Alertas de explosión | 171 | 9.4 % | 76 % | 11.1 % | -636.95 $ | -641.40 $ | -3.751 $ | -22.3 |
| Momentum | 67 | 7.5 % | 62 % | 10.4 % | -238.27 $ | -241.10 $ | -3.599 $ | -12.1 |
| Smart money | 6 | 33.3 % | 77 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ | -2.0 |
| Filtro ENTRAR YA | 24 | 12.5 % | 74 % | 12.5 % | -70.83 $ | -72.69 $ | -3.029 $ | -6.8 |
| Sin filtro ENTRAR YA | 220 | 9.1 % | 72 % | 10.5 % | -811.77 $ | -817.18 $ | -3.714 $ | -24.1 |
| Anti-scam (todas) | 147 | 12.9 % | 68 % | 12.9 % | -450.93 $ | -457.73 $ | -3.114 $ | -15.2 |
| **Anti-scam desde 17/12 17:00** | 128 | 10.9 % | 74 % | 12.5 % | -428.73 $ | -434.67 $ | -3.396 $ | -17.6 |
| Rechazadas por anti-scam | 97 | 4.1 % | 89 % | 7.2 % | -431.67 $ | -432.14 $ | -4.455 $ | -26.7 |
| **Anti-scam v2 desde 17/12 18:50** | 75 | 12.0 % | 72 % | 13.3 % | -248.32 $ | -252.36 $ | -3.365 $ | -12.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 112 | 5.4 % | 87 % | 9.8 % | -472.15 $ | -473.56 $ | -4.228 $ | -25.2 |

Cierres: liquidez desaparecida (rug): 140, stop -30 %: 86, cierre a las 24h: 9, TP hecho; resto al stop: 9

**Mejores:** CLANKER (+8.74 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 3 | 0.0 % | – | -12.23 $ | -12.46 $ | -4.152 $ | -3.9 |
| Azar + anti-scam v1 · plan | 3 | 0.0 % | – | -12.23 $ | -12.46 $ | -4.152 $ | -3.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1 | 0.0 % | – | -5.10 $ | -5.10 $ | -5.100 $ | – |
| 20 holders + anti-scam v2 · plan | 0 | – | – | – | – | – | – |
| Control sin filtro · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 5 · confluencia 105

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
| Confluencia anti-scam v2 · plan | 215 | 3.3 % | 54 % | -590.83 $ | -606.20 $ | -2.820 $ | -29.4 |
| Confluencia (3+ top) · plan | 254 | 3.1 % | 56 % | -703.24 $ | -721.08 $ | -2.839 $ | -32.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.63 $ · 5 % (nec. 65 %) · t -17.4 · 132 | -3.07 $ · 9 % (nec. 58 %) · t -8.5 · 57 | -3.72 $ · 4 % (nec. 39 %) · t -7.0 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| todo a +20 %, stop −30 % | -1.41 $ · 62 % (nec. 88 %) · t -6.0 · 132 | -1.09 $ · 65 % (nec. 87 %) · t -3.3 · 57 | -1.45 $ · 59 % (nec. 87 %) · t -2.8 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| todo a +30 %, stop −20 % | -1.74 $ · 48 % (nec. 80 %) · t -6.7 · 132 | -1.28 $ · 51 % (nec. 77 %) · t -3.5 · 57 | -1.87 $ · 41 % (nec. 78 %) · t -3.4 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| todo a +50 %, stop −30 % | -2.33 $ · 36 % (nec. 70 %) · t -7.9 · 132 | -1.69 $ · 40 % (nec. 67 %) · t -3.8 · 57 | -2.74 $ · 30 % (nec. 70 %) · t -4.3 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.28 $ · 29 % (nec. 67 %) · t -8.6 · 132 | -1.76 $ · 39 % (nec. 73 %) · t -4.6 · 57 | -2.44 $ · 26 % (nec. 66 %) · t -4.2 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| salir a los 30 min (stop −30 %) | -4.61 $ · 2 % (nec. 85 %) · t -37.4 · 132 | -4.06 $ · 5 % (nec. 84 %) · t -15.9 · 57 | -4.63 $ · 4 % (nec. 80 %) · t -16.4 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| mitad a 2x, resto trailing 40 % | +502.80 $ · 29 % (nec. 0 %) · t +1.0 · 28 | -0.14 $ · 35 % (nec. 38 %) · t -0.2 · 17 | -0.95 $ · 20 % (nec. 34 %) · t -0.6 · 5 | – | – | – | – | – |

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
