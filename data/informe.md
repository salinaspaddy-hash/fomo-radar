# Prueba en papel del radar

Actualizado: 2027-01-02 02:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2772** · abiertas: **5**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2772 | 14.2 % | 69 % | 16.7 % | -9208.40 $ | -9291.16 $ | -3.352 $ | -61.7 |
| Alertas de explosión | 1816 | 11.6 % | 70 % | 15.3 % | -6547.11 $ | -6599.23 $ | -3.634 $ | -57.0 |
| Momentum | 915 | 18.5 % | 67 % | 19.8 % | -2639.49 $ | -2669.54 $ | -2.918 $ | -28.9 |
| Smart money | 41 | 34.1 % | 57 % | 7.3 % | -21.80 $ | -22.39 $ | -0.546 $ | -2.1 |
| Filtro ENTRAR YA | 171 | 16.4 % | 53 % | 19.3 % | -368.90 $ | -384.00 $ | -2.246 $ | -9.1 |
| Sin filtro ENTRAR YA | 2601 | 14.0 % | 70 % | 16.5 % | -8839.50 $ | -8907.16 $ | -3.425 $ | -62.0 |
| Anti-scam (todas) | 908 | 17.5 % | 53 % | 16.4 % | -1979.64 $ | -2044.36 $ | -2.251 $ | -19.9 |
| **Anti-scam desde 17/12 17:00** | 889 | 17.3 % | 53 % | 16.4 % | -1957.44 $ | -2021.29 $ | -2.274 $ | -19.9 |
| Rechazadas por anti-scam | 1864 | 12.6 % | 80 % | 16.8 % | -7228.76 $ | -7246.81 $ | -3.888 $ | -70.5 |
| **Anti-scam v2 desde 17/12 18:50** | 621 | 17.1 % | 50 % | 15.0 % | -1296.56 $ | -1340.01 $ | -2.158 $ | -15.0 |
| Rechazadas por v2 (desde 17/12 18:50) | 2091 | 13.3 % | 77 % | 17.4 % | -7748.16 $ | -7785.40 $ | -3.723 $ | -68.2 |

Cierres: liquidez desaparecida (rug): 1917, stop -30 %: 604, cierre a las 24h: 129, TP hecho; resto al stop: 122

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), Max (+17.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 448 | 12.3 % | 64 % | -1370.67 $ | -1403.90 $ | -3.134 $ | -25.0 |
| Azar + anti-scam v1 · plan | 414 | 13.3 % | 64 % | -1207.27 $ | -1239.61 $ | -2.994 $ | -22.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1341 | 20.1 % | 58 % | -3108.73 $ | -3160.91 $ | -2.357 $ | -20.1 |
| 20 holders + anti-scam v2 · plan | 596 | 16.3 % | 44 % | -1090.03 $ | -1129.29 $ | -1.895 $ | -12.7 |
| Control sin filtro · plan | 1228 | 1.5 % | 32 % | -4933.53 $ | -4998.38 $ | -4.070 $ | -54.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 38 · confluencia 140

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 337 | 22.0 % | 41 % | -319.50 $ | -342.97 $ | -1.018 $ | -6.4 |
| Copia top semanal · espejo | 346 | 23.1 % | 41 % | -298.99 $ | -323.21 $ | -0.934 $ | -5.2 |
| Copia backtest+ · plan | 35 | 28.6 % | 28 % | +3.66 $ | +0.79 $ | +0.022 $ | +0.0 |
| Copia backtest+ · espejo | 47 | 17.0 % | 19 % | -3.20 $ | -6.97 $ | -0.148 $ | -0.2 |
| Copia resto del top · espejo | 299 | 24.1 % | 45 % | -295.79 $ | -316.24 $ | -1.058 $ | -5.8 |
| Copia con 2+ traders vigilados · plan | 26 | 30.8 % | 36 % | -5.72 $ | -7.19 $ | -0.277 $ | -0.4 |
| Copia anti-scam v2 · plan | 300 | 22.3 % | 41 % | -278.07 $ | -298.20 $ | -0.994 $ | -6.2 |
| Copia anti-scam v2 · espejo | 312 | 23.7 % | 42 % | -266.74 $ | -287.85 $ | -0.923 $ | -5.2 |
| Confluencia anti-scam v2 · plan | 4163 | 14.8 % | 32 % | -5665.21 $ | -5993.11 $ | -1.440 $ | -23.2 |
| Confluencia (3+ top) · plan | 4997 | 14.7 % | 34 % | -7160.33 $ | -7550.45 $ | -1.511 $ | -27.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 5. Con backtest positivo (copia a 60 s, 7 días): Crypton_on_x (+1 %), nadomac (+1 %)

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
| plan actual (−30 %, mitad a 2x) | +3.23 $ · 12 % (nec. 6 %) · t +0.6 · 2306 | -1.37 $ · 19 % (nec. 48 %) · t -11.6 · 645 | -1.89 $ · 13 % (nec. 39 %) · t -8.0 · 731 | -1.05 $ · 16 % (nec. 37 %) · t -23.2 · 3258 | -0.89 $ · 22 % (nec. 43 %) · t -6.9 · 272 | -2.76 $ · 12 % (nec. 65 %) · t -21.9 · 391 | -2.06 $ · 12 % (nec. 54 %) · t -26.3 · 1217 | -0.57 $ · 6 % (nec. 39 %) · t -5.5 · 109 |
| todo a +20 %, stop −30 % | -0.88 $ · 65 % (nec. 85 %) · t -18.6 · 2306 | -0.63 $ · 58 % (nec. 80 %) · t -10.1 · 645 | -0.68 $ · 66 % (nec. 84 %) · t -8.9 · 731 | -0.80 $ · 44 % (nec. 77 %) · t -33.1 · 3258 | -0.67 $ · 48 % (nec. 76 %) · t -8.4 · 272 | -1.02 $ · 60 % (nec. 86 %) · t -9.2 · 391 | -1.13 $ · 51 % (nec. 83 %) · t -17.4 · 1217 | -0.56 $ · 10 % (nec. 58 %) · t -5.8 · 109 |
| todo a +30 %, stop −20 % | -1.09 $ · 50 % (nec. 75 %) · t -20.5 · 2306 | -0.67 $ · 40 % (nec. 64 %) · t -10.2 · 645 | -0.71 $ · 53 % (nec. 71 %) · t -8.4 · 731 | -0.76 $ · 29 % (nec. 59 %) · t -32.8 · 3258 | -0.69 $ · 29 % (nec. 58 %) · t -9.6 · 272 | -1.26 $ · 44 % (nec. 75 %) · t -10.2 · 391 | -1.09 $ · 43 % (nec. 72 %) · t -15.7 · 1217 | -0.55 $ · 8 % (nec. 49 %) · t -5.7 · 109 |
| todo a +50 %, stop −30 % | -1.52 $ · 40 % (nec. 66 %) · t -23.4 · 2306 | -0.75 $ · 37 % (nec. 54 %) · t -8.4 · 645 | -0.97 $ · 45 % (nec. 63 %) · t -8.9 · 731 | -0.88 $ · 25 % (nec. 49 %) · t -28.1 · 3258 | -0.61 $ · 33 % (nec. 50 %) · t -5.5 · 272 | -1.56 $ · 35 % (nec. 65 %) · t -10.8 · 391 | -1.15 $ · 39 % (nec. 62 %) · t -13.9 · 1217 | -0.52 $ · 8 % (nec. 36 %) · t -4.9 · 109 |
| mitad a +30 %, resto a 2x o a 0 % | -1.55 $ · 35 % (nec. 68 %) · t -27.6 · 2306 | -0.83 $ · 44 % (nec. 70 %) · t -10.7 · 645 | -0.97 $ · 43 % (nec. 64 %) · t -9.8 · 731 | -0.87 $ · 35 % (nec. 67 %) · t -30.5 · 3258 | -0.75 $ · 38 % (nec. 65 %) · t -7.7 · 272 | -1.82 $ · 31 % (nec. 76 %) · t -15.1 · 391 | -1.14 $ · 37 % (nec. 62 %) · t -14.4 · 1217 | -0.54 $ · 8 % (nec. 39 %) · t -5.0 · 109 |
| salir a los 30 min (stop −30 %) | +95.13 $ · 11 % (nec. 0 %) · t +2.1 · 2306 | -1.38 $ · 16 % (nec. 43 %) · t -11.9 · 645 | +43.91 $ · 11 % (nec. 1 %) · t +0.9 · 731 | -0.85 $ · 16 % (nec. 32 %) · t -15.7 · 3258 | -0.62 $ · 22 % (nec. 46 %) · t -6.1 · 272 | -2.71 $ · 10 % (nec. 75 %) · t -21.9 · 391 | -2.83 $ · 10 % (nec. 58 %) · t -35.6 · 1217 | -0.55 $ · 2 % (nec. 53 %) · t -6.1 · 109 |
| mitad a 2x, resto trailing 40 % | +32.90 $ · 15 % (nec. 1 %) · t +2.3 · 2306 | -1.14 $ · 20 % (nec. 39 %) · t -10.7 · 645 | +11.86 $ · 17 % (nec. 3 %) · t +0.9 · 731 | -0.95 $ · 16 % (nec. 33 %) · t -22.1 · 3258 | -0.80 $ · 22 % (nec. 40 %) · t -6.1 · 272 | -2.68 $ · 12 % (nec. 58 %) · t -20.8 · 391 | +48.39 $ · 13 % (nec. 1 %) · t +1.4 · 1217 | -0.54 $ · 6 % (nec. 31 %) · t -4.8 · 109 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
