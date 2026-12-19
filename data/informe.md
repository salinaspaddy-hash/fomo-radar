# Prueba en papel del radar

Actualizado: 2026-12-19 12:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **432** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 432 | 7.2 % | 72 % | 7.6 % | -1647.23 $ | -1660.80 $ | -3.844 $ | -37.2 |
| Alertas de explosión | 291 | 6.9 % | 77 % | 8.2 % | -1170.96 $ | -1178.55 $ | -4.050 $ | -34.8 |
| Momentum | 132 | 6.8 % | 60 % | 6.8 % | -464.31 $ | -470.08 $ | -3.561 $ | -17.1 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 33 | 9.1 % | 74 % | 9.1 % | -102.69 $ | -105.11 $ | -3.185 $ | -9.0 |
| Sin filtro ENTRAR YA | 399 | 7.0 % | 71 % | 7.5 % | -1544.54 $ | -1555.68 $ | -3.899 $ | -36.2 |
| Anti-scam (todas) | 214 | 11.2 % | 65 % | 10.3 % | -648.68 $ | -660.41 $ | -3.086 $ | -18.3 |
| **Anti-scam desde 17/12 17:00** | 195 | 9.7 % | 68 % | 9.7 % | -626.48 $ | -637.34 $ | -3.268 $ | -20.0 |
| Rechazadas por anti-scam | 218 | 3.2 % | 91 % | 5.0 % | -998.56 $ | -1000.38 $ | -4.589 $ | -47.1 |
| **Anti-scam v2 desde 17/12 18:50** | 123 | 9.8 % | 73 % | 8.9 % | -405.96 $ | -413.12 $ | -3.359 $ | -17.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 249 | 4.4 % | 75 % | 6.8 % | -1077.60 $ | -1081.93 $ | -4.345 $ | -38.2 |

Cierres: liquidez desaparecida (rug): 270, stop -30 %: 132, cierre a las 24h: 18, TP hecho; resto al stop: 12

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts), HALO (+2.57 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 22 | 4.5 % | 80 % | -66.90 $ | -68.69 $ | -3.122 $ | -7.6 |
| Azar + anti-scam v1 · plan | 20 | 5.0 % | 79 % | -56.70 $ | -58.43 $ | -2.922 $ | -6.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 78 | 20.5 % | 66 % | -230.34 $ | -231.93 $ | -2.973 $ | -6.1 |
| 20 holders + anti-scam v2 · plan | 27 | 3.7 % | 98 % | -104.43 $ | -105.79 $ | -3.918 $ | -13.1 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 101

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 12 | 8.3 % | 85 % | -19.18 $ | -19.90 $ | -1.659 $ | -3.3 |
| Copia top semanal · espejo | 9 | 22.2 % | 81 % | -9.83 $ | -10.27 $ | -1.141 $ | -1.7 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 7 | 28.6 % | 84 % | -8.79 $ | -8.98 $ | -1.283 $ | -1.5 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 10 | 10.0 % | 87 % | -18.33 $ | -18.94 $ | -1.894 $ | -3.3 |
| Copia anti-scam v2 · espejo | 7 | 28.6 % | 84 % | -8.99 $ | -9.31 $ | -1.330 $ | -1.6 |
| Confluencia anti-scam v2 · plan | 441 | 11.1 % | 33 % | -788.37 $ | -821.99 $ | -1.864 $ | -10.8 |
| Confluencia (3+ top) · plan | 516 | 11.0 % | 32 % | -917.55 $ | -957.20 $ | -1.855 $ | -10.5 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.34 $ · 7 % (nec. 68 %) · t -23.4 · 255 | -2.25 $ · 13 % (nec. 61 %) · t -11.1 · 134 | -2.78 $ · 10 % (nec. 56 %) · t -8.3 · 62 | -1.11 $ · 15 % (nec. 35 %) · t -7.3 · 271 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.27 $ · 59 % (nec. 87 %) · t -8.2 · 255 | -0.61 $ · 65 % (nec. 83 %) · t -3.8 · 134 | -1.00 $ · 58 % (nec. 85 %) · t -3.6 · 62 | -0.91 $ · 42 % (nec. 78 %) · t -10.4 · 271 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.61 $ · 42 % (nec. 77 %) · t -9.5 · 255 | -0.72 $ · 48 % (nec. 69 %) · t -4.0 · 134 | -1.20 $ · 42 % (nec. 73 %) · t -3.9 · 62 | -0.81 $ · 29 % (nec. 60 %) · t -9.5 · 271 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.21 $ · 29 % (nec. 66 %) · t -11.7 · 255 | -1.19 $ · 35 % (nec. 59 %) · t -5.1 · 134 | -1.93 $ · 27 % (nec. 64 %) · t -5.4 · 62 | -0.89 $ · 27 % (nec. 50 %) · t -7.8 · 271 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 29 % (nec. 77 %) · t -13.8 · 255 | -1.06 $ · 46 % (nec. 75 %) · t -5.4 · 134 | -1.82 $ · 31 % (nec. 75 %) · t -6.0 · 62 | -0.97 $ · 34 % (nec. 67 %) · t -9.4 · 271 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.52 $ · 7 % (nec. 68 %) · t -23.5 · 255 | -2.39 $ · 13 % (nec. 59 %) · t -10.5 · 134 | -2.84 $ · 10 % (nec. 56 %) · t -8.1 · 62 | -0.56 $ · 14 % (nec. 21 %) · t -1.3 · 271 | -0.10 $ · 0 % · t – · 2 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.14 $ · 10 % (nec. 54 %) · t -18.4 · 255 | -1.91 $ · 16 % (nec. 47 %) · t -7.6 · 134 | -2.67 $ · 11 % (nec. 52 %) · t -7.6 · 62 | -1.05 $ · 15 % (nec. 33 %) · t -7.4 · 271 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.57 $ · 0 % · t -26.7 · 66 | -2.91 $ · 0 % · t -3.0 · 5 | -4.17 $ · 0 % · t -11.9 · 24 | -5.10 $ · 0 % · t – · 1 | – | -5.14 $ · 0 % · t -246.8 · 3 | -3.51 $ · 3 % (nec. 74 %) · t -9.0 · 37 | – |
| todo a +20 %, stop −30 % | -1.79 $ · 56 % (nec. 89 %) · t -5.2 · 66 | -1.10 $ · 60 % (nec. 87 %) · t -1.0 · 5 | -1.74 $ · 54 % (nec. 88 %) · t -3.1 · 24 | -5.10 $ · 0 % · t – · 1 | – | -1.32 $ · 67 % (nec. 90 %) · t -0.7 · 3 | -1.99 $ · 54 % (nec. 89 %) · t -4.2 · 37 | – |
| todo a +30 %, stop −20 % | -2.26 $ · 39 % (nec. 80 %) · t -6.2 · 66 | -1.69 $ · 20 % (nec. 70 %) · t -1.7 · 5 | -2.16 $ · 38 % (nec. 79 %) · t -3.6 · 24 | -5.10 $ · 0 % · t – · 1 | – | -3.06 $ · 33 % (nec. 82 %) · t -1.5 · 3 | -2.07 $ · 49 % (nec. 82 %) · t -4.0 · 37 | – |
| todo a +50 %, stop −30 % | -3.28 $ · 23 % (nec. 70 %) · t -8.8 · 66 | -1.02 $ · 40 % (nec. 61 %) · t -0.8 · 5 | -2.62 $ · 29 % (nec. 69 %) · t -4.0 · 24 | -5.10 $ · 0 % · t – · 1 | – | -5.14 $ · 0 % · t -246.8 · 3 | -2.18 $ · 41 % (nec. 71 %) · t -3.7 · 37 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.16 $ · 17 % (nec. 81 %) · t -10.9 · 66 | -1.73 $ · 40 % (nec. 94 %) · t -1.8 · 5 | -2.87 $ · 21 % (nec. 76 %) · t -5.3 · 24 | -5.10 $ · 0 % · t – · 1 | – | -4.11 $ · 0 % · t -3.9 · 3 | -1.99 $ · 38 % (nec. 67 %) · t -3.4 · 37 | – |
| salir a los 30 min (stop −30 %) | -4.91 $ · 0 % · t -50.6 · 66 | -4.51 $ · 0 % · t -6.9 · 5 | -4.71 $ · 0 % · t -20.8 · 24 | -5.10 $ · 0 % · t – · 1 | – | -5.14 $ · 0 % · t -246.8 · 3 | -5.02 $ · 0 % · t -56.2 · 37 | – |
| mitad a 2x, resto trailing 40 % | -4.45 $ · 3 % (nec. 57 %) · t -19.6 · 66 | -2.24 $ · 20 % (nec. 55 %) · t -1.5 · 5 | -3.99 $ · 4 % (nec. 51 %) · t -8.5 · 24 | -5.10 $ · 0 % · t – · 1 | – | -5.14 $ · 0 % · t -246.8 · 3 | -3.34 $ · 5 % (nec. 51 %) · t -7.5 · 37 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
