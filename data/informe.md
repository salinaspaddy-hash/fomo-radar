# Prueba en papel del radar

Actualizado: 2026-12-18 21:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **300** · abiertas: **26**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 300 | 8.7 % | 71 % | 9.3 % | -1098.23 $ | -1107.73 $ | -3.692 $ | -27.9 |
| Alertas de explosión | 210 | 8.1 % | 76 % | 9.5 % | -810.23 $ | -815.79 $ | -3.885 $ | -26.9 |
| Momentum | 83 | 8.4 % | 57 % | 9.6 % | -279.84 $ | -283.78 $ | -3.419 $ | -11.7 |
| Smart money | 7 | 28.6 % | 74 % | 0.0 % | -8.16 $ | -8.16 $ | -1.166 $ | -2.2 |
| Filtro ENTRAR YA | 27 | 11.1 % | 73 % | 11.1 % | -77.82 $ | -79.79 $ | -2.955 $ | -7.4 |
| Sin filtro ENTRAR YA | 273 | 8.4 % | 70 % | 9.2 % | -1020.41 $ | -1027.94 $ | -3.765 $ | -27.0 |
| Anti-scam (todas) | 173 | 12.1 % | 65 % | 11.6 % | -524.96 $ | -533.67 $ | -3.085 $ | -15.9 |
| **Anti-scam desde 17/12 17:00** | 154 | 10.4 % | 69 % | 11.0 % | -502.77 $ | -510.60 $ | -3.316 $ | -17.7 |
| Rechazadas por anti-scam | 127 | 3.9 % | 89 % | 6.3 % | -573.26 $ | -574.06 $ | -4.520 $ | -32.8 |
| **Anti-scam v2 desde 17/12 18:50** | 95 | 10.5 % | 73 % | 10.5 % | -321.90 $ | -327.19 $ | -3.444 $ | -15.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 145 | 5.5 % | 75 % | 9.0 % | -612.65 $ | -614.78 $ | -4.240 $ | -26.1 |

Cierres: liquidez desaparecida (rug): 177, stop -30 %: 98, cierre a las 24h: 15, TP hecho; resto al stop: 10

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CLANKER (-5.21 $, new_alerts)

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
| 20 holders · plan | 12 | 8.3 % | 96 % | -46.69 $ | -47.19 $ | -3.932 $ | -7.3 |
| 20 holders + anti-scam v2 · plan | 7 | 0.0 % | – | -26.49 $ | -26.99 $ | -3.856 $ | -6.3 |
| Control sin filtro · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 108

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
| Confluencia anti-scam v2 · plan | 267 | 6.4 % | 39 % | -632.86 $ | -652.28 $ | -2.443 $ | -15.8 |
| Confluencia (3+ top) · plan | 315 | 6.0 % | 41 % | -768.67 $ | -791.01 $ | -2.511 $ | -18.6 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.16 $ · 7 % (nec. 62 %) · t -16.2 · 159 | -2.40 $ · 10 % (nec. 55 %) · t -8.7 · 86 | -2.68 $ · 10 % (nec. 49 %) · t -5.6 · 39 | -1.73 $ · 9 % (nec. 46 %) · t -8.6 · 70 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.22 $ · 60 % (nec. 87 %) · t -6.2 · 159 | -0.86 $ · 62 % (nec. 84 %) · t -3.7 · 86 | -1.06 $ · 59 % (nec. 85 %) · t -2.9 · 39 | -1.14 $ · 40 % (nec. 80 %) · t -5.7 · 70 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.49 $ · 47 % (nec. 77 %) · t -6.8 · 159 | -0.94 $ · 48 % (nec. 72 %) · t -3.7 · 86 | -1.33 $ · 41 % (nec. 74 %) · t -3.3 · 39 | -1.07 $ · 26 % (nec. 63 %) · t -5.5 · 70 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.13 $ · 31 % (nec. 67 %) · t -8.6 · 159 | -1.47 $ · 33 % (nec. 61 %) · t -4.9 · 86 | -2.09 $ · 28 % (nec. 66 %) · t -4.5 · 39 | -1.11 $ · 26 % (nec. 52 %) · t -4.5 · 70 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -1.99 $ · 31 % (nec. 71 %) · t -8.9 · 159 | -1.37 $ · 41 % (nec. 74 %) · t -5.0 · 86 | -1.80 $ · 31 % (nec. 69 %) · t -4.1 · 39 | -1.32 $ · 29 % (nec. 74 %) · t -6.3 · 70 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -3.83 $ · 5 % (nec. 74 %) · t -22.6 · 159 | -2.89 $ · 9 % (nec. 70 %) · t -11.0 · 86 | -3.28 $ · 8 % (nec. 56 %) · t -7.8 · 39 | -1.48 $ · 13 % (nec. 45 %) · t -6.2 · 70 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | +120.28 $ · 13 % (nec. 0 %) · t +1.0 · 115 | -1.74 $ · 18 % (nec. 46 %) · t -5.0 · 73 | -1.64 $ · 19 % (nec. 44 %) · t -2.7 · 27 | -1.55 $ · 9 % (nec. 34 %) · t -6.5 · 69 | -0.36 $ · 0 % · t – · 1 | – | – | – |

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
