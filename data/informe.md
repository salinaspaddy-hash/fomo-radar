# Prueba en papel del radar

Actualizado: 2026-12-19 18:19 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **499** · abiertas: **15**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 499 | 8.0 % | 72 % | 8.4 % | -1875.84 $ | -1890.86 $ | -3.789 $ | -38.3 |
| Alertas de explosión | 328 | 7.3 % | 74 % | 8.5 % | -1312.49 $ | -1320.50 $ | -4.026 $ | -35.0 |
| Momentum | 162 | 8.6 % | 68 % | 8.6 % | -551.39 $ | -558.19 $ | -3.446 $ | -18.5 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 464 | 8.0 % | 72 % | 8.4 % | -1769.92 $ | -1782.30 $ | -3.841 $ | -37.3 |
| Anti-scam (todas) | 231 | 11.3 % | 65 % | 10.4 % | -685.36 $ | -698.24 $ | -3.023 $ | -18.9 |
| **Anti-scam desde 17/12 17:00** | 212 | 9.9 % | 69 % | 9.9 % | -663.16 $ | -675.17 $ | -3.185 $ | -20.5 |
| Rechazadas por anti-scam | 268 | 5.2 % | 81 % | 6.7 % | -1190.48 $ | -1192.61 $ | -4.450 $ | -41.6 |
| **Anti-scam v2 desde 17/12 18:50** | 133 | 9.8 % | 73 % | 8.3 % | -427.38 $ | -435.19 $ | -3.272 $ | -17.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 306 | 6.2 % | 75 % | 8.5 % | -1284.78 $ | -1289.92 $ | -4.215 $ | -36.9 |

Cierres: liquidez desaparecida (rug): 318, stop -30 %: 144, cierre a las 24h: 23, TP hecho; resto al stop: 14

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 34 | 20.6 % | 64 % | -82.51 $ | -85.58 $ | -2.517 $ | -5.0 |
| Azar + anti-scam v1 · plan | 30 | 23.3 % | 62 % | -62.11 $ | -65.05 $ | -2.168 $ | -4.1 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 117 | 21.4 % | 72 % | -358.06 $ | -360.30 $ | -3.080 $ | -8.7 |
| 20 holders + anti-scam v2 · plan | 39 | 12.8 % | 88 % | -133.54 $ | -135.43 $ | -3.473 $ | -10.6 |
| Control sin filtro · plan | 4 | 0.0 % | – | -10.63 $ | -10.88 $ | -2.720 $ | -1.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 104

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 15 | 6.7 % | 85 % | -25.30 $ | -26.22 $ | -1.748 $ | -4.3 |
| Copia top semanal · espejo | 14 | 28.6 % | 64 % | -13.44 $ | -14.18 $ | -1.013 $ | -1.8 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 12 | 33.3 % | 68 % | -12.40 $ | -12.89 $ | -1.074 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 13 | 7.7 % | 86 % | -24.45 $ | -25.26 $ | -1.943 $ | -4.4 |
| Copia anti-scam v2 · espejo | 12 | 33.3 % | 68 % | -12.60 $ | -13.22 $ | -1.101 $ | -1.7 |
| Confluencia anti-scam v2 · plan | 494 | 10.9 % | 33 % | -872.58 $ | -910.73 $ | -1.844 $ | -11.4 |
| Confluencia (3+ top) · plan | 579 | 10.9 % | 32 % | -1023.72 $ | -1068.22 $ | -1.845 $ | -11.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.19 $ · 8 % (nec. 70 %) · t -23.0 · 273 | -2.15 $ · 14 % (nec. 62 %) · t -11.5 · 148 | -2.61 $ · 10 % (nec. 57 %) · t -8.9 · 72 | -1.15 $ · 14 % (nec. 35 %) · t -8.6 · 308 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.99 $ · 35 % (nec. 54 %) · t -1.3 · 17 | -2.22 $ · 10 % (nec. 64 %) · t -3.8 · 20 | -0.31 $ · 0 % · t – · 1 |
| todo a +20 %, stop −30 % | -1.20 $ · 59 % (nec. 86 %) · t -8.2 · 273 | -0.56 $ · 66 % (nec. 83 %) · t -3.8 · 148 | -0.89 $ · 60 % (nec. 84 %) · t -3.6 · 72 | -0.86 $ · 43 % (nec. 78 %) · t -10.6 · 308 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.29 $ · 82 % (nec. 89 %) · t -0.6 · 17 | -1.66 $ · 55 % (nec. 88 %) · t -2.7 · 20 | -0.31 $ · 0 % · t – · 1 |
| todo a +30 %, stop −20 % | -1.54 $ · 42 % (nec. 76 %) · t -9.7 · 273 | -0.70 $ · 47 % (nec. 68 %) · t -4.2 · 148 | -1.12 $ · 40 % (nec. 71 %) · t -4.2 · 72 | -0.79 $ · 29 % (nec. 60 %) · t -10.1 · 308 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.16 $ · 71 % (nec. 75 %) · t -0.3 · 17 | -1.62 $ · 45 % (nec. 79 %) · t -2.6 · 20 | -0.31 $ · 0 % · t – · 1 |
| todo a +50 %, stop −30 % | -2.11 $ · 29 % (nec. 66 %) · t -11.7 · 273 | -1.15 $ · 34 % (nec. 59 %) · t -5.4 · 148 | -1.83 $ · 26 % (nec. 63 %) · t -5.9 · 72 | -0.88 $ · 26 % (nec. 49 %) · t -8.3 · 308 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.12 $ · 59 % (nec. 61 %) · t -0.2 · 17 | -0.94 $ · 55 % (nec. 70 %) · t -1.2 · 20 | -0.31 $ · 0 % · t – · 1 |
| mitad a +30 %, resto a 2x o a 0 % | -2.08 $ · 30 % (nec. 77 %) · t -13.6 · 273 | -1.00 $ · 47 % (nec. 75 %) · t -5.5 · 148 | -1.69 $ · 32 % (nec. 77 %) · t -6.3 · 72 | -0.95 $ · 34 % (nec. 69 %) · t -10.3 · 308 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.29 $ · 59 % (nec. 65 %) · t -0.5 · 17 | -0.84 $ · 50 % (nec. 63 %) · t -1.0 · 20 | -0.31 $ · 0 % · t – · 1 |
| salir a los 30 min (stop −30 %) | -3.35 $ · 8 % (nec. 69 %) · t -22.9 · 273 | -2.25 $ · 13 % (nec. 59 %) · t -10.7 · 148 | -2.62 $ · 8 % (nec. 54 %) · t -8.5 · 72 | -0.66 $ · 14 % (nec. 22 %) · t -1.7 · 308 | -0.10 $ · 0 % · t – · 2 | -2.14 $ · 6 % (nec. 91 %) · t -3.7 · 17 | -4.30 $ · 5 % (nec. 100 %) · t -11.3 · 20 | -0.31 $ · 0 % · t – · 1 |
| mitad a 2x, resto trailing 40 % | -2.98 $ · 11 % (nec. 55 %) · t -18.0 · 273 | -1.82 $ · 17 % (nec. 47 %) · t -7.8 · 148 | -2.52 $ · 11 % (nec. 53 %) · t -8.2 · 72 | -1.10 $ · 14 % (nec. 33 %) · t -8.7 · 308 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.99 $ · 35 % (nec. 54 %) · t -1.3 · 17 | -2.23 $ · 10 % (nec. 67 %) · t -3.9 · 20 | -0.31 $ · 0 % · t – · 1 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.36 $ · 0 % · t -27.2 · 107 | -3.33 $ · 0 % · t -4.8 · 8 | -3.84 $ · 0 % · t -12.1 · 38 | -5.13 $ · 0 % · t -284.4 · 4 | – | -5.15 $ · 0 % · t -503.2 · 8 | -3.41 $ · 2 % (nec. 73 %) · t -11.5 · 63 | – |
| todo a +20 %, stop −30 % | -1.65 $ · 58 % (nec. 88 %) · t -6.2 · 107 | -2.20 $ · 38 % (nec. 88 %) · t -2.4 · 8 | -1.59 $ · 55 % (nec. 87 %) · t -3.7 · 38 | -5.13 $ · 0 % · t -284.4 · 4 | – | -1.58 $ · 62 % (nec. 90 %) · t -1.5 · 8 | -2.18 $ · 51 % (nec. 89 %) · t -5.9 · 63 | – |
| todo a +30 %, stop −20 % | -2.05 $ · 44 % (nec. 80 %) · t -7.1 · 107 | -2.51 $ · 12 % (nec. 75 %) · t -3.1 · 8 | -1.73 $ · 45 % (nec. 78 %) · t -3.7 · 38 | -5.13 $ · 0 % · t -284.4 · 4 | – | -2.06 $ · 50 % (nec. 83 %) · t -1.8 · 8 | -2.18 $ · 46 % (nec. 81 %) · t -5.5 · 63 | – |
| todo a +50 %, stop −30 % | -2.84 $ · 29 % (nec. 70 %) · t -9.1 · 107 | -2.15 $ · 25 % (nec. 64 %) · t -2.1 · 8 | -2.03 $ · 37 % (nec. 68 %) · t -3.7 · 38 | -5.13 $ · 0 % · t -284.4 · 4 | – | -3.37 $ · 25 % (nec. 73 %) · t -2.9 · 8 | -2.13 $ · 41 % (nec. 71 %) · t -4.7 · 63 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.88 $ · 19 % (nec. 72 %) · t -11.5 · 107 | -2.59 $ · 25 % (nec. 95 %) · t -3.2 · 8 | -2.36 $ · 24 % (nec. 66 %) · t -5.1 · 38 | -5.13 $ · 0 % · t -284.4 · 4 | – | -3.62 $ · 0 % · t -6.3 · 8 | -2.02 $ · 38 % (nec. 67 %) · t -4.4 · 63 | – |
| salir a los 30 min (stop −30 %) | -4.92 $ · 0 % · t -67.4 · 107 | -4.33 $ · 0 % · t -8.2 · 8 | -4.68 $ · 0 % · t -25.8 · 38 | -5.13 $ · 0 % · t -284.4 · 4 | – | -5.15 $ · 0 % · t -503.2 · 8 | -5.05 $ · 0 % · t -96.3 · 63 | – |
| mitad a 2x, resto trailing 40 % | -4.19 $ · 5 % (nec. 58 %) · t -19.9 · 107 | -2.91 $ · 12 % (nec. 56 %) · t -2.9 · 8 | -3.53 $ · 8 % (nec. 53 %) · t -8.1 · 38 | -5.13 $ · 0 % · t -284.4 · 4 | – | -5.15 $ · 0 % · t -503.2 · 8 | -3.24 $ · 5 % (nec. 49 %) · t -9.5 · 63 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
