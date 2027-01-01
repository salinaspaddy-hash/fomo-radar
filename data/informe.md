# Prueba en papel del radar

Actualizado: 2027-01-01 07:05 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2703** · abiertas: **6**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2703 | 14.1 % | 69 % | 16.6 % | -8982.33 $ | -9063.61 $ | -3.353 $ | -60.8 |
| Alertas de explosión | 1770 | 11.4 % | 70 % | 15.1 % | -6402.48 $ | -6453.58 $ | -3.646 $ | -56.4 |
| Momentum | 893 | 18.7 % | 67 % | 19.9 % | -2557.57 $ | -2587.16 $ | -2.897 $ | -28.2 |
| Smart money | 40 | 32.5 % | 56 % | 7.5 % | -22.28 $ | -22.87 $ | -0.572 $ | -2.1 |
| Filtro ENTRAR YA | 168 | 16.7 % | 53 % | 19.6 % | -359.82 $ | -374.66 $ | -2.230 $ | -8.8 |
| Sin filtro ENTRAR YA | 2535 | 14.0 % | 70 % | 16.4 % | -8622.51 $ | -8688.96 $ | -3.428 $ | -61.1 |
| Anti-scam (todas) | 897 | 17.4 % | 53 % | 16.5 % | -1965.99 $ | -2029.76 $ | -2.263 $ | -19.9 |
| **Anti-scam desde 17/12 17:00** | 878 | 17.2 % | 53 % | 16.5 % | -1943.79 $ | -2006.70 $ | -2.286 $ | -19.9 |
| Rechazadas por anti-scam | 1806 | 12.5 % | 80 % | 16.6 % | -7016.34 $ | -7033.85 $ | -3.895 $ | -69.5 |
| **Anti-scam v2 desde 17/12 18:50** | 612 | 17.0 % | 50 % | 15.0 % | -1283.24 $ | -1325.85 $ | -2.166 $ | -14.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 2031 | 13.3 % | 77 % | 17.3 % | -7535.41 $ | -7572.01 $ | -3.728 $ | -67.3 |

Cierres: liquidez desaparecida (rug): 1862, stop -30 %: 596, cierre a las 24h: 124, TP hecho; resto al stop: 121

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), Max (+17.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 417 | 12.0 % | 65 % | -1296.56 $ | -1327.21 $ | -3.183 $ | -24.6 |
| Azar + anti-scam v1 · plan | 385 | 13.0 % | 64 % | -1143.36 $ | -1173.13 $ | -3.047 $ | -22.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1280 | 20.1 % | 59 % | -3037.90 $ | -3086.42 $ | -2.411 $ | -20.3 |
| 20 holders + anti-scam v2 · plan | 557 | 16.3 % | 46 % | -1070.42 $ | -1106.57 $ | -1.987 $ | -13.7 |
| Control sin filtro · plan | 1146 | 1.4 % | 35 % | -4634.43 $ | -4694.45 $ | -4.096 $ | -56.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 20 · confluencia 139

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 304 | 22.7 % | 41 % | -278.28 $ | -299.52 $ | -0.985 $ | -5.7 |
| Copia top semanal · espejo | 303 | 23.1 % | 42 % | -289.92 $ | -311.32 $ | -1.027 $ | -5.3 |
| Copia backtest+ · plan | 34 | 29.4 % | 28 % | +5.56 $ | +2.79 $ | +0.082 $ | +0.1 |
| Copia backtest+ · espejo | 34 | 20.6 % | 20 % | +4.76 $ | +1.82 $ | +0.053 $ | +0.1 |
| Copia resto del top · espejo | 269 | 23.4 % | 47 % | -294.69 $ | -313.13 $ | -1.164 $ | -6.3 |
| Copia con 2+ traders vigilados · plan | 22 | 31.8 % | 32 % | +0.21 $ | -0.82 $ | -0.037 $ | -0.1 |
| Copia anti-scam v2 · plan | 272 | 23.2 % | 41 % | -240.86 $ | -259.26 $ | -0.953 $ | -5.5 |
| Copia anti-scam v2 · espejo | 271 | 24.0 % | 44 % | -247.64 $ | -266.31 $ | -0.983 $ | -5.1 |
| Confluencia anti-scam v2 · plan | 3876 | 15.1 % | 33 % | -5247.69 $ | -5552.44 $ | -1.433 $ | -22.1 |
| Confluencia (3+ top) · plan | 4659 | 14.9 % | 34 % | -6681.40 $ | -7044.30 $ | -1.512 $ | -26.2 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 17. Con backtest positivo (copia a 60 s, 7 días): muhhharmmard (+8 %), mistxyz (+11 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.04 $ · 9 % (nec. 70 %) · t -22.9 · 296 | -2.05 $ · 14 % (nec. 62 %) · t -12.1 · 167 | -2.46 $ · 10 % (nec. 57 %) · t -9.2 · 81 | -1.13 $ · 15 % (nec. 38 %) · t -9.8 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.89 $ · 38 % (nec. 57 %) · t -1.4 · 21 | -1.31 $ · 17 % (nec. 41 %) · t -2.1 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |
| todo a +20 %, stop −30 % | -1.10 $ · 60 % (nec. 86 %) · t -8.1 · 296 | -0.51 $ · 66 % (nec. 82 %) · t -3.8 · 167 | -0.82 $ · 59 % (nec. 83 %) · t -3.7 · 81 | -0.78 $ · 45 % (nec. 77 %) · t -10.9 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.36 $ · 76 % (nec. 86 %) · t -0.9 · 21 | -1.12 $ · 59 % (nec. 86 %) · t -2.5 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |
| todo a +30 %, stop −20 % | -1.47 $ · 41 % (nec. 75 %) · t -9.9 · 296 | -0.70 $ · 44 % (nec. 67 %) · t -4.7 · 167 | -1.08 $ · 38 % (nec. 70 %) · t -4.5 · 81 | -0.69 $ · 31 % (nec. 59 %) · t -10.0 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.17 $ · 67 % (nec. 72 %) · t -0.4 · 21 | -1.38 $ · 34 % (nec. 72 %) · t -3.1 · 29 | -0.60 $ · 0 % · t -2.7 · 6 |
| todo a +50 %, stop −30 % | -1.99 $ · 29 % (nec. 65 %) · t -11.7 · 296 | -1.08 $ · 34 % (nec. 58 %) · t -5.6 · 167 | -1.67 $ · 27 % (nec. 62 %) · t -5.7 · 81 | -0.83 $ · 27 % (nec. 49 %) · t -8.9 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.14 $ · 57 % (nec. 60 %) · t -0.3 · 21 | -0.76 $ · 48 % (nec. 64 %) · t -1.4 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |
| mitad a +30 %, resto a 2x o a 0 % | -1.97 $ · 31 % (nec. 77 %) · t -13.6 · 296 | -0.97 $ · 46 % (nec. 75 %) · t -5.9 · 167 | -1.61 $ · 32 % (nec. 77 %) · t -6.6 · 81 | -0.88 $ · 37 % (nec. 70 %) · t -10.8 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.25 $ · 57 % (nec. 63 %) · t -0.5 · 21 | -0.66 $ · 48 % (nec. 61 %) · t -1.1 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |
| salir a los 30 min (stop −30 %) | -3.15 $ · 9 % (nec. 70 %) · t -22.2 · 296 | -2.07 $ · 14 % (nec. 60 %) · t -10.7 · 167 | -2.46 $ · 7 % (nec. 52 %) · t -8.8 · 81 | -0.64 $ · 15 % (nec. 24 %) · t -2.0 · 378 | -0.10 $ · 0 % · t – · 2 | -1.72 $ · 14 % (nec. 87 %) · t -3.4 · 21 | -2.47 $ · 14 % (nec. 43 %) · t -2.9 · 29 | -0.69 $ · 0 % · t -2.6 · 6 |
| mitad a 2x, resto trailing 40 % | -2.81 $ · 11 % (nec. 54 %) · t -17.6 · 296 | -1.71 $ · 17 % (nec. 45 %) · t -7.9 · 167 | -2.36 $ · 11 % (nec. 52 %) · t -8.4 · 81 | -1.06 $ · 15 % (nec. 35 %) · t -9.6 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.75 $ · 38 % (nec. 53 %) · t -1.1 · 21 | -1.51 $ · 17 % (nec. 51 %) · t -3.0 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | +3.49 $ · 12 % (nec. 6 %) · t +0.6 · 2196 | -1.38 $ · 18 % (nec. 47 %) · t -11.5 · 626 | -1.87 $ · 13 % (nec. 38 %) · t -7.5 · 694 | -1.04 $ · 16 % (nec. 37 %) · t -22.1 · 3027 | -0.87 $ · 23 % (nec. 44 %) · t -6.4 · 249 | -2.75 $ · 12 % (nec. 65 %) · t -21.0 · 367 | -2.12 $ · 11 % (nec. 56 %) · t -27.6 · 1163 | -0.53 $ · 6 % (nec. 35 %) · t -5.5 · 104 |
| todo a +20 %, stop −30 % | -0.90 $ · 64 % (nec. 86 %) · t -18.5 · 2196 | -0.64 $ · 58 % (nec. 80 %) · t -10.1 · 626 | -0.71 $ · 66 % (nec. 84 %) · t -8.9 · 694 | -0.80 $ · 44 % (nec. 77 %) · t -31.5 · 3027 | -0.67 $ · 49 % (nec. 77 %) · t -7.9 · 249 | -1.04 $ · 60 % (nec. 86 %) · t -9.0 · 367 | -1.15 $ · 51 % (nec. 83 %) · t -17.2 · 1163 | -0.52 $ · 10 % (nec. 55 %) · t -5.8 · 104 |
| todo a +30 %, stop −20 % | -1.12 $ · 50 % (nec. 75 %) · t -20.4 · 2196 | -0.68 $ · 40 % (nec. 64 %) · t -10.2 · 626 | -0.74 $ · 52 % (nec. 72 %) · t -8.5 · 694 | -0.76 $ · 29 % (nec. 59 %) · t -31.3 · 3027 | -0.69 $ · 29 % (nec. 58 %) · t -9.2 · 249 | -1.29 $ · 44 % (nec. 76 %) · t -10.1 · 367 | -1.12 $ · 43 % (nec. 72 %) · t -15.6 · 1163 | -0.51 $ · 8 % (nec. 44 %) · t -5.6 · 104 |
| todo a +50 %, stop −30 % | -1.56 $ · 39 % (nec. 66 %) · t -23.3 · 2196 | -0.74 $ · 37 % (nec. 54 %) · t -8.1 · 626 | -1.01 $ · 44 % (nec. 63 %) · t -8.9 · 694 | -0.88 $ · 26 % (nec. 49 %) · t -26.6 · 3027 | -0.61 $ · 34 % (nec. 50 %) · t -5.2 · 249 | -1.57 $ · 35 % (nec. 65 %) · t -10.6 · 367 | -1.19 $ · 38 % (nec. 62 %) · t -14.0 · 1163 | -0.49 $ · 8 % (nec. 32 %) · t -4.7 · 104 |
| mitad a +30 %, resto a 2x o a 0 % | -1.59 $ · 34 % (nec. 68 %) · t -27.5 · 2196 | -0.84 $ · 44 % (nec. 71 %) · t -10.7 · 626 | -0.98 $ · 43 % (nec. 64 %) · t -9.5 · 694 | -0.86 $ · 36 % (nec. 67 %) · t -29.0 · 3027 | -0.74 $ · 39 % (nec. 65 %) · t -7.1 · 249 | -1.83 $ · 31 % (nec. 75 %) · t -14.5 · 367 | -1.17 $ · 37 % (nec. 63 %) · t -14.3 · 1163 | -0.50 $ · 8 % (nec. 35 %) · t -4.9 · 104 |
| salir a los 30 min (stop −30 %) | +100.02 $ · 11 % (nec. 0 %) · t +2.1 · 2196 | -1.39 $ · 16 % (nec. 43 %) · t -11.8 · 626 | +46.40 $ · 11 % (nec. 1 %) · t +1.0 · 694 | -0.82 $ · 16 % (nec. 32 %) · t -14.3 · 3027 | -0.60 $ · 23 % (nec. 46 %) · t -5.5 · 249 | -2.73 $ · 11 % (nec. 75 %) · t -21.3 · 367 | -2.88 $ · 9 % (nec. 59 %) · t -36.0 · 1163 | -0.52 $ · 2 % (nec. 51 %) · t -6.1 · 104 |
| mitad a 2x, resto trailing 40 % | +34.63 $ · 14 % (nec. 1 %) · t +2.3 · 2196 | -1.15 $ · 19 % (nec. 39 %) · t -10.6 · 626 | +12.61 $ · 17 % (nec. 3 %) · t +0.9 · 694 | -0.94 $ · 16 % (nec. 33 %) · t -20.9 · 3027 | -0.78 $ · 23 % (nec. 41 %) · t -5.7 · 249 | -2.67 $ · 12 % (nec. 57 %) · t -19.8 · 367 | +50.68 $ · 13 % (nec. 1 %) · t +1.4 · 1163 | -0.50 $ · 6 % (nec. 27 %) · t -4.7 · 104 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
