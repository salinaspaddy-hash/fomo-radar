# Prueba en papel del radar

Actualizado: 2026-12-19 16:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **477** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 477 | 7.5 % | 70 % | 8.4 % | -1794.32 $ | -1808.95 $ | -3.792 $ | -37.4 |
| Alertas de explosión | 315 | 7.3 % | 73 % | 8.9 % | -1253.82 $ | -1261.67 $ | -4.005 $ | -33.8 |
| Momentum | 153 | 7.2 % | 63 % | 7.8 % | -528.55 $ | -535.11 $ | -3.497 $ | -18.3 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 442 | 7.5 % | 70 % | 8.4 % | -1688.40 $ | -1700.39 $ | -3.847 $ | -36.4 |
| Anti-scam (todas) | 225 | 11.1 % | 65 % | 10.7 % | -667.22 $ | -679.87 $ | -3.022 $ | -18.6 |
| **Anti-scam desde 17/12 17:00** | 206 | 9.7 % | 68 % | 10.2 % | -645.02 $ | -656.80 $ | -3.188 $ | -20.2 |
| Rechazadas por anti-scam | 252 | 4.4 % | 78 % | 6.3 % | -1127.10 $ | -1129.08 $ | -4.480 $ | -41.3 |
| **Anti-scam v2 desde 17/12 18:50** | 130 | 9.2 % | 72 % | 8.5 % | -421.35 $ | -429.05 $ | -3.300 $ | -17.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 287 | 5.6 % | 72 % | 8.4 % | -1209.29 $ | -1214.15 $ | -4.230 $ | -36.0 |

Cierres: liquidez desaparecida (rug): 302, stop -30 %: 141, cierre a las 24h: 20, TP hecho; resto al stop: 14

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 27 | 3.7 % | 82 % | -92.45 $ | -94.50 $ | -3.500 $ | -9.6 |
| Azar + anti-scam v1 · plan | 23 | 4.3 % | 80 % | -72.05 $ | -73.97 $ | -3.216 $ | -8.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 105 | 20.0 % | 70 % | -323.04 $ | -324.85 $ | -3.094 $ | -8.1 |
| 20 holders + anti-scam v2 · plan | 33 | 6.1 % | 96 % | -123.18 $ | -124.71 $ | -3.779 $ | -12.8 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 12 · confluencia 98

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 14 | 7.1 % | 85 % | -23.57 $ | -24.50 $ | -1.750 $ | -4.0 |
| Copia top semanal · espejo | 13 | 30.8 % | 63 % | -10.62 $ | -11.27 $ | -0.867 $ | -1.5 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 11 | 36.4 % | 67 % | -9.58 $ | -9.98 $ | -0.907 $ | -1.3 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 12 | 8.3 % | 87 % | -22.73 $ | -23.53 $ | -1.961 $ | -4.1 |
| Copia anti-scam v2 · espejo | 11 | 36.4 % | 67 % | -9.78 $ | -10.30 $ | -0.937 $ | -1.4 |
| Confluencia anti-scam v2 · plan | 473 | 11.0 % | 32 % | -827.26 $ | -863.74 $ | -1.826 $ | -10.9 |
| Confluencia (3+ top) · plan | 556 | 11.0 % | 31 % | -971.78 $ | -1014.43 $ | -1.825 $ | -10.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.25 $ · 8 % (nec. 69 %) · t -23.0 · 265 | -2.18 $ · 13 % (nec. 61 %) · t -11.2 · 142 | -2.69 $ · 9 % (nec. 55 %) · t -8.8 · 68 | -1.14 $ · 14 % (nec. 35 %) · t -8.0 · 291 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.22 $ · 59 % (nec. 87 %) · t -8.2 · 265 | -0.58 $ · 65 % (nec. 83 %) · t -3.8 · 142 | -0.94 $ · 59 % (nec. 84 %) · t -3.7 · 68 | -0.88 $ · 43 % (nec. 78 %) · t -10.4 · 291 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.57 $ · 42 % (nec. 76 %) · t -9.6 · 265 | -0.71 $ · 47 % (nec. 68 %) · t -4.1 · 142 | -1.14 $ · 41 % (nec. 72 %) · t -4.1 · 68 | -0.79 $ · 29 % (nec. 60 %) · t -9.8 · 291 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.14 $ · 29 % (nec. 66 %) · t -11.6 · 265 | -1.14 $ · 35 % (nec. 59 %) · t -5.2 · 142 | -1.87 $ · 26 % (nec. 63 %) · t -5.7 · 68 | -0.89 $ · 26 % (nec. 49 %) · t -8.1 · 291 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.13 $ · 29 % (nec. 77 %) · t -13.6 · 265 | -1.01 $ · 46 % (nec. 74 %) · t -5.4 · 142 | -1.76 $ · 31 % (nec. 76 %) · t -6.3 · 68 | -0.97 $ · 34 % (nec. 68 %) · t -10.0 · 291 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.41 $ · 8 % (nec. 69 %) · t -23.0 · 265 | -2.29 $ · 13 % (nec. 60 %) · t -10.5 · 142 | -2.70 $ · 9 % (nec. 55 %) · t -8.4 · 68 | -0.62 $ · 14 % (nec. 22 %) · t -1.5 · 291 | -0.10 $ · 0 % · t – · 2 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.04 $ · 11 % (nec. 54 %) · t -18.0 · 265 | -1.84 $ · 17 % (nec. 46 %) · t -7.6 · 142 | -2.60 $ · 10 % (nec. 51 %) · t -8.1 · 68 | -1.08 $ · 14 % (nec. 33 %) · t -8.1 · 291 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.43 $ · 0 % · t -27.1 · 93 | -3.28 $ · 0 % · t -3.8 · 6 | -4.03 $ · 0 % · t -12.6 · 33 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.53 $ · 2 % (nec. 74 %) · t -11.4 · 56 | – |
| todo a +20 %, stop −30 % | -1.85 $ · 55 % (nec. 88 %) · t -6.3 · 93 | -1.77 $ · 50 % (nec. 89 %) · t -1.6 · 6 | -1.86 $ · 52 % (nec. 88 %) · t -3.9 · 33 | -5.13 $ · 0 % · t – · 2 | – | -1.07 $ · 71 % (nec. 90 %) · t -1.0 · 7 | -2.33 $ · 48 % (nec. 89 %) · t -6.0 · 56 | – |
| todo a +30 %, stop −20 % | -2.24 $ · 41 % (nec. 80 %) · t -7.2 · 93 | -2.26 $ · 17 % (nec. 74 %) · t -2.3 · 6 | -2.09 $ · 39 % (nec. 79 %) · t -4.1 · 33 | -5.13 $ · 0 % · t – · 2 | – | -1.61 $ · 57 % (nec. 83 %) · t -1.3 · 7 | -2.25 $ · 45 % (nec. 81 %) · t -5.4 · 56 | – |
| todo a +50 %, stop −30 % | -3.00 $ · 27 % (nec. 70 %) · t -9.1 · 93 | -1.70 $ · 33 % (nec. 64 %) · t -1.3 · 6 | -2.32 $ · 33 % (nec. 69 %) · t -4.0 · 33 | -5.13 $ · 0 % · t – · 2 | – | -3.11 $ · 29 % (nec. 73 %) · t -2.4 · 7 | -2.28 $ · 39 % (nec. 71 %) · t -4.8 · 56 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.06 $ · 17 % (nec. 74 %) · t -11.8 · 93 | -2.29 $ · 33 % (nec. 95 %) · t -2.3 · 6 | -2.71 $ · 21 % (nec. 70 %) · t -5.6 · 33 | -5.13 $ · 0 % · t – · 2 | – | -3.40 $ · 0 % · t -5.5 · 7 | -2.15 $ · 36 % (nec. 66 %) · t -4.5 · 56 | – |
| salir a los 30 min (stop −30 %) | -4.93 $ · 0 % · t -63.9 · 93 | -4.61 $ · 0 % · t -8.5 · 6 | -4.72 $ · 0 % · t -24.9 · 33 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -5.05 $ · 0 % · t -85.6 · 56 | – |
| mitad a 2x, resto trailing 40 % | -4.32 $ · 3 % (nec. 58 %) · t -21.1 · 93 | -2.72 $ · 17 % (nec. 57 %) · t -2.1 · 6 | -3.90 $ · 3 % (nec. 50 %) · t -10.0 · 33 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.35 $ · 5 % (nec. 50 %) · t -9.2 · 56 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
