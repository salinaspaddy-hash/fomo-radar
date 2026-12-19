# Prueba en papel del radar

Actualizado: 2026-12-19 06:05 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **387** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 387 | 7.2 % | 71 % | 7.8 % | -1453.45 $ | -1466.21 $ | -3.789 $ | -34.3 |
| Alertas de explosión | 265 | 6.8 % | 78 % | 8.3 % | -1055.67 $ | -1062.77 $ | -4.010 $ | -33.0 |
| Momentum | 113 | 7.1 % | 57 % | 7.1 % | -385.83 $ | -391.28 $ | -3.463 $ | -14.8 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 32 | 9.4 % | 74 % | 9.4 % | -97.56 $ | -99.92 $ | -3.122 $ | -8.7 |
| Sin filtro ENTRAR YA | 355 | 7.0 % | 71 % | 7.6 % | -1355.89 $ | -1366.29 $ | -3.849 $ | -33.3 |
| Anti-scam (todas) | 205 | 11.2 % | 66 % | 10.2 % | -624.73 $ | -635.91 $ | -3.102 $ | -18.1 |
| **Anti-scam desde 17/12 17:00** | 186 | 9.7 % | 69 % | 9.7 % | -602.53 $ | -612.84 $ | -3.295 $ | -19.9 |
| Rechazadas por anti-scam | 182 | 2.7 % | 89 % | 4.9 % | -828.73 $ | -830.30 $ | -4.562 $ | -42.1 |
| **Anti-scam v2 desde 17/12 18:50** | 119 | 10.1 % | 73 % | 9.2 % | -393.58 $ | -400.67 $ | -3.367 $ | -16.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 208 | 3.8 % | 75 % | 6.7 % | -896.20 $ | -899.78 $ | -4.326 $ | -35.0 |

Cierres: liquidez desaparecida (rug): 233, stop -30 %: 125, cierre a las 24h: 18, TP hecho; resto al stop: 11

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), EVE42 (+2.53 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 17 | 0.0 % | – | -57.85 $ | -59.13 $ | -3.478 $ | -7.6 |
| Azar + anti-scam v1 · plan | 15 | 0.0 % | – | -47.65 $ | -48.86 $ | -3.258 $ | -6.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 47 | 19.1 % | 90 % | -161.45 $ | -162.63 $ | -3.460 $ | -10.4 |
| 20 holders + anti-scam v2 · plan | 18 | 0.0 % | – | -73.97 $ | -74.98 $ | -4.166 $ | -13.0 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 101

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
| Confluencia anti-scam v2 · plan | 376 | 9.0 % | 35 % | -764.74 $ | -793.29 $ | -2.110 $ | -13.3 |
| Confluencia (3+ top) · plan | 437 | 8.7 % | 32 % | -874.98 $ | -908.23 $ | -2.078 $ | -11.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.37 $ · 7 % (nec. 68 %) · t -23.3 · 251 | -2.26 $ · 13 % (nec. 61 %) · t -10.8 · 130 | -2.82 $ · 10 % (nec. 56 %) · t -8.1 · 59 | -1.38 $ · 14 % (nec. 43 %) · t -9.9 · 200 | -0.36 $ · 0 % · t – · 1 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.27 $ · 59 % (nec. 87 %) · t -8.1 · 251 | -0.59 $ · 66 % (nec. 83 %) · t -3.6 · 130 | -1.00 $ · 59 % (nec. 85 %) · t -3.5 · 59 | -0.98 $ · 42 % (nec. 79 %) · t -8.9 · 200 | -0.36 $ · 0 % · t – · 1 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.61 $ · 43 % (nec. 77 %) · t -9.4 · 251 | -0.70 $ · 49 % (nec. 70 %) · t -3.8 · 130 | -1.19 $ · 44 % (nec. 74 %) · t -3.7 · 59 | -0.88 $ · 28 % (nec. 61 %) · t -8.3 · 200 | -0.36 $ · 0 % · t – · 1 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.23 $ · 29 % (nec. 66 %) · t -11.7 · 251 | -1.20 $ · 35 % (nec. 60 %) · t -5.1 · 130 | -2.00 $ · 27 % (nec. 64 %) · t -5.4 · 59 | -0.97 $ · 26 % (nec. 51 %) · t -7.0 · 200 | -0.36 $ · 0 % · t – · 1 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.21 $ · 29 % (nec. 77 %) · t -13.7 · 251 | -1.05 $ · 47 % (nec. 75 %) · t -5.2 · 130 | -1.85 $ · 31 % (nec. 75 %) · t -5.8 · 59 | -1.06 $ · 34 % (nec. 70 %) · t -8.6 · 200 | -0.36 $ · 0 % · t – · 1 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.56 $ · 8 % (nec. 68 %) · t -23.6 · 251 | -2.42 $ · 13 % (nec. 59 %) · t -10.3 · 130 | -2.92 $ · 10 % (nec. 57 %) · t -8.1 · 59 | -1.07 $ · 13 % (nec. 31 %) · t -4.3 · 200 | -0.04 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.16 $ · 10 % (nec. 54 %) · t -18.3 · 251 | -1.91 $ · 17 % (nec. 47 %) · t -7.4 · 130 | -2.71 $ · 12 % (nec. 52 %) · t -7.4 · 59 | -1.23 $ · 14 % (nec. 35 %) · t -7.8 · 200 | -0.36 $ · 0 % · t – · 1 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.54 $ · 0 % · t -18.7 · 34 | -2.50 $ · 0 % · t -1.8 · 3 | -4.10 $ · 0 % · t -7.5 · 11 | – | – | -5.14 $ · 0 % · t -246.8 · 3 | -4.37 $ · 0 % · t -8.7 · 13 | – |
| todo a +20 %, stop −30 % | -1.88 $ · 53 % (nec. 88 %) · t -3.9 · 34 | -0.29 $ · 67 % (nec. 78 %) · t -0.4 · 3 | -1.93 $ · 45 % (nec. 87 %) · t -2.4 · 11 | – | – | -1.32 $ · 67 % (nec. 90 %) · t -0.7 · 3 | -2.45 $ · 46 % (nec. 89 %) · t -2.9 · 13 | – |
| todo a +30 %, stop −20 % | -2.55 $ · 32 % (nec. 79 %) · t -5.2 · 34 | -0.62 $ · 33 % (nec. 59 %) · t -0.8 · 3 | -1.85 $ · 36 % (nec. 77 %) · t -2.2 · 11 | – | – | -3.06 $ · 33 % (nec. 82 %) · t -1.5 · 3 | -2.71 $ · 38 % (nec. 82 %) · t -3.1 · 13 | – |
| todo a +50 %, stop −30 % | -3.14 $ · 24 % (nec. 70 %) · t -6.0 · 34 | +0.66 $ · 67 % (nec. 49 %) · t +0.5 · 3 | -1.93 $ · 36 % (nec. 67 %) · t -1.9 · 11 | – | – | -5.14 $ · 0 % · t -246.8 · 3 | -2.89 $ · 31 % (nec. 71 %) · t -3.0 · 13 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.42 $ · 15 % (nec. 85 %) · t -8.9 · 34 | -0.52 $ · 67 % (nec. 92 %) · t -0.7 · 3 | -2.77 $ · 18 % (nec. 72 %) · t -3.5 · 11 | – | – | -4.11 $ · 0 % · t -3.9 · 3 | -3.01 $ · 23 % (nec. 70 %) · t -3.5 · 13 | – |
| salir a los 30 min (stop −30 %) | -4.82 $ · 0 % · t -29.8 · 34 | -4.08 $ · 0 % · t -3.8 · 3 | -4.53 $ · 0 % · t -11.4 · 11 | – | – | -5.14 $ · 0 % · t -246.8 · 3 | -5.11 $ · 0 % · t -784.9 · 13 | – |
| mitad a 2x, resto trailing 40 % | -4.31 $ · 6 % (nec. 58 %) · t -11.4 · 34 | -1.38 $ · 33 % (nec. 55 %) · t -0.6 · 3 | -3.69 $ · 9 % (nec. 52 %) · t -4.2 · 11 | – | – | -5.14 $ · 0 % · t -246.8 · 3 | -4.37 $ · 0 % · t -8.7 · 13 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
