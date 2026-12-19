# Prueba en papel del radar

Actualizado: 2026-12-19 15:47 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **473** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 473 | 7.4 % | 70 % | 8.2 % | -1782.77 $ | -1797.40 $ | -3.800 $ | -37.4 |
| Alertas de explosión | 313 | 7.3 % | 73 % | 8.9 % | -1243.62 $ | -1251.47 $ | -3.998 $ | -33.6 |
| Momentum | 151 | 6.6 % | 62 % | 7.3 % | -527.19 $ | -533.76 $ | -3.535 $ | -18.5 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 438 | 7.3 % | 70 % | 8.2 % | -1676.85 $ | -1688.84 $ | -3.856 $ | -36.4 |
| Anti-scam (todas) | 224 | 11.2 % | 65 % | 10.7 % | -665.06 $ | -677.71 $ | -3.025 $ | -18.5 |
| **Anti-scam desde 17/12 17:00** | 205 | 9.8 % | 68 % | 10.2 % | -642.86 $ | -654.64 $ | -3.193 $ | -20.1 |
| Rechazadas por anti-scam | 249 | 4.0 % | 78 % | 6.0 % | -1117.70 $ | -1119.69 $ | -4.497 $ | -41.8 |
| **Anti-scam v2 desde 17/12 18:50** | 130 | 9.2 % | 72 % | 8.5 % | -421.35 $ | -429.05 $ | -3.300 $ | -17.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 283 | 5.3 % | 71 % | 8.1 % | -1197.74 $ | -1202.59 $ | -4.249 $ | -36.1 |

Cierres: liquidez desaparecida (rug): 299, stop -30 %: 140, cierre a las 24h: 20, TP hecho; resto al stop: 14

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
| 20 holders · plan | 104 | 19.2 % | 69 % | -323.23 $ | -325.05 $ | -3.125 $ | -8.1 |
| 20 holders + anti-scam v2 · plan | 32 | 3.1 % | 98 % | -123.37 $ | -124.90 $ | -3.903 $ | -14.1 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 12 · confluencia 103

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
| Confluencia anti-scam v2 · plan | 469 | 11.1 % | 32 % | -820.26 $ | -856.32 $ | -1.826 $ | -10.8 |
| Confluencia (3+ top) · plan | 549 | 11.1 % | 31 % | -956.38 $ | -998.52 $ | -1.819 $ | -10.6 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.27 $ · 8 % (nec. 68 %) · t -23.2 · 263 | -2.19 $ · 13 % (nec. 61 %) · t -11.2 · 141 | -2.71 $ · 9 % (nec. 55 %) · t -8.7 · 67 | -1.14 $ · 14 % (nec. 35 %) · t -8.0 · 291 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.23 $ · 59 % (nec. 87 %) · t -8.2 · 263 | -0.57 $ · 66 % (nec. 83 %) · t -3.7 · 141 | -0.93 $ · 60 % (nec. 84 %) · t -3.6 · 67 | -0.88 $ · 43 % (nec. 78 %) · t -10.4 · 291 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.58 $ · 42 % (nec. 77 %) · t -9.6 · 263 | -0.70 $ · 48 % (nec. 69 %) · t -4.1 · 141 | -1.14 $ · 42 % (nec. 72 %) · t -4.0 · 67 | -0.79 $ · 29 % (nec. 60 %) · t -9.8 · 291 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.15 $ · 29 % (nec. 66 %) · t -11.6 · 263 | -1.14 $ · 35 % (nec. 59 %) · t -5.1 · 141 | -1.87 $ · 27 % (nec. 63 %) · t -5.6 · 67 | -0.89 $ · 26 % (nec. 49 %) · t -8.1 · 291 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.14 $ · 29 % (nec. 76 %) · t -13.6 · 263 | -1.01 $ · 47 % (nec. 74 %) · t -5.3 · 141 | -1.76 $ · 31 % (nec. 76 %) · t -6.2 · 67 | -0.97 $ · 34 % (nec. 68 %) · t -10.0 · 291 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.44 $ · 8 % (nec. 68 %) · t -23.1 · 263 | -2.30 $ · 13 % (nec. 60 %) · t -10.5 · 141 | -2.73 $ · 9 % (nec. 55 %) · t -8.4 · 67 | -0.62 $ · 14 % (nec. 22 %) · t -1.5 · 291 | -0.10 $ · 0 % · t – · 2 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.06 $ · 10 % (nec. 54 %) · t -18.1 · 263 | -1.84 $ · 17 % (nec. 46 %) · t -7.5 · 141 | -2.61 $ · 10 % (nec. 51 %) · t -8.0 · 67 | -1.08 $ · 14 % (nec. 33 %) · t -8.1 · 291 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.46 $ · 0 % · t -27.5 · 90 | -3.28 $ · 0 % · t -3.8 · 6 | -4.15 $ · 0 % · t -13.5 · 32 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.59 $ · 2 % (nec. 74 %) · t -11.6 · 55 | – |
| todo a +20 %, stop −30 % | -1.87 $ · 54 % (nec. 88 %) · t -6.3 · 90 | -1.77 $ · 50 % (nec. 89 %) · t -1.6 · 6 | -1.93 $ · 50 % (nec. 88 %) · t -4.0 · 32 | -5.13 $ · 0 % · t – · 2 | – | -1.07 $ · 71 % (nec. 90 %) · t -1.0 · 7 | -2.38 $ · 47 % (nec. 89 %) · t -6.1 · 55 | – |
| todo a +30 %, stop −20 % | -2.28 $ · 40 % (nec. 80 %) · t -7.2 · 90 | -2.26 $ · 17 % (nec. 74 %) · t -2.3 · 6 | -2.19 $ · 38 % (nec. 79 %) · t -4.3 · 32 | -5.13 $ · 0 % · t – · 2 | – | -1.61 $ · 57 % (nec. 83 %) · t -1.3 · 7 | -2.31 $ · 44 % (nec. 81 %) · t -5.5 · 55 | – |
| todo a +50 %, stop −30 % | -3.09 $ · 26 % (nec. 70 %) · t -9.4 · 90 | -1.70 $ · 33 % (nec. 64 %) · t -1.3 · 6 | -2.46 $ · 31 % (nec. 69 %) · t -4.2 · 32 | -5.13 $ · 0 % · t – · 2 | – | -3.11 $ · 29 % (nec. 73 %) · t -2.4 · 7 | -2.36 $ · 38 % (nec. 71 %) · t -4.9 · 55 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.11 $ · 17 % (nec. 76 %) · t -12.0 · 90 | -2.29 $ · 33 % (nec. 95 %) · t -2.3 · 6 | -2.88 $ · 19 % (nec. 72 %) · t -6.2 · 32 | -5.13 $ · 0 % · t – · 2 | – | -3.40 $ · 0 % · t -5.5 · 7 | -2.24 $ · 35 % (nec. 66 %) · t -4.7 · 55 | – |
| salir a los 30 min (stop −30 %) | -4.93 $ · 0 % · t -61.8 · 90 | -4.61 $ · 0 % · t -8.5 · 6 | -4.70 $ · 0 % · t -24.1 · 32 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -5.05 $ · 0 % · t -84.0 · 55 | – |
| mitad a 2x, resto trailing 40 % | -4.34 $ · 3 % (nec. 58 %) · t -21.1 · 90 | -2.72 $ · 17 % (nec. 57 %) · t -2.1 · 6 | -4.01 $ · 3 % (nec. 51 %) · t -10.4 · 32 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.40 $ · 5 % (nec. 51 %) · t -9.3 · 55 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
