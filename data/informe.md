# Prueba en papel del radar

Actualizado: 2026-12-28 11:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2256** · abiertas: **23**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2256 | 13.4 % | 71 % | 15.6 % | -7789.98 $ | -7856.30 $ | -3.482 $ | -62.0 |
| Alertas de explosión | 1494 | 10.7 % | 73 % | 14.0 % | -5606.98 $ | -5648.71 $ | -3.781 $ | -61.6 |
| Momentum | 734 | 18.0 % | 67 % | 19.1 % | -2167.19 $ | -2191.31 $ | -2.985 $ | -26.2 |
| Smart money | 28 | 39.3 % | 60 % | 7.1 % | -15.81 $ | -16.28 $ | -0.581 $ | -1.6 |
| Filtro ENTRAR YA | 139 | 18.0 % | 53 % | 20.9 % | -287.41 $ | -299.57 $ | -2.155 $ | -7.6 |
| Sin filtro ENTRAR YA | 2117 | 13.1 % | 72 % | 15.2 % | -7502.56 $ | -7556.73 $ | -3.570 $ | -63.3 |
| Anti-scam (todas) | 767 | 16.6 % | 58 % | 16.3 % | -1853.32 $ | -1906.33 $ | -2.485 $ | -23.2 |
| **Anti-scam desde 17/12 17:00** | 748 | 16.3 % | 58 % | 16.3 % | -1831.13 $ | -1883.26 $ | -2.518 $ | -23.3 |
| Rechazadas por anti-scam | 1489 | 11.8 % | 79 % | 15.2 % | -5936.65 $ | -5949.96 $ | -3.996 $ | -65.8 |
| **Anti-scam v2 desde 17/12 18:50** | 522 | 15.7 % | 56 % | 14.9 % | -1240.63 $ | -1275.97 $ | -2.444 $ | -18.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 1674 | 12.7 % | 76 % | 16.0 % | -6385.67 $ | -6414.57 $ | -3.832 $ | -63.9 |

Cierres: liquidez desaparecida (rug): 1582, stop -30 %: 484, TP hecho; resto al stop: 100, cierre a las 24h: 90

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 298 | 12.8 % | 71 % | -957.22 $ | -979.09 $ | -3.286 $ | -23.1 |
| Azar + anti-scam v1 · plan | 273 | 13.9 % | 71 % | -839.71 $ | -860.71 $ | -3.153 $ | -20.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1010 | 19.9 % | 61 % | -2561.26 $ | -2596.58 $ | -2.571 $ | -23.1 |
| 20 holders + anti-scam v2 · plan | 426 | 16.7 % | 46 % | -837.37 $ | -864.33 $ | -2.029 $ | -11.6 |
| Control sin filtro · plan | 800 | 0.6 % | 34 % | -3328.53 $ | -3370.50 $ | -4.213 $ | -53.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 14 · confluencia 79

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 230 | 23.5 % | 39 % | -182.59 $ | -198.62 $ | -0.864 $ | -4.1 |
| Copia top semanal · espejo | 224 | 24.1 % | 38 % | -162.59 $ | -178.46 $ | -0.797 $ | -3.3 |
| Copia backtest+ · plan | 26 | 23.1 % | 25 % | -1.83 $ | -3.87 $ | -0.149 $ | -0.2 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 198 | 24.7 % | 43 % | -169.31 $ | -182.97 $ | -0.924 $ | -4.1 |
| Copia con 2+ traders vigilados · plan | 12 | 33.3 % | 39 % | -3.39 $ | -3.94 $ | -0.328 $ | -0.3 |
| Copia anti-scam v2 · plan | 202 | 23.8 % | 39 % | -153.36 $ | -166.97 $ | -0.827 $ | -4.0 |
| Copia anti-scam v2 · espejo | 198 | 24.7 % | 39 % | -137.94 $ | -151.62 $ | -0.766 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 2856 | 15.2 % | 33 % | -3800.54 $ | -4022.63 $ | -1.408 $ | -18.4 |
| Confluencia (3+ top) · plan | 3417 | 15.1 % | 34 % | -4795.09 $ | -5057.63 $ | -1.480 $ | -21.7 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 15. Con backtest positivo (copia a 60 s, 7 días): nftimm (+13 %)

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
| plan actual (−30 %, mitad a 2x) | -3.08 $ · 9 % (nec. 65 %) · t -49.9 · 1640 | -1.58 $ · 19 % (nec. 55 %) · t -14.2 · 475 | -2.40 $ · 10 % (nec. 53 %) · t -19.5 · 511 | -1.04 $ · 16 % (nec. 36 %) · t -18.5 · 2142 | -0.86 $ · 24 % (nec. 45 %) · t -5.3 · 188 | -2.90 $ · 11 % (nec. 71 %) · t -19.6 · 246 | -2.32 $ · 10 % (nec. 56 %) · t -24.6 · 824 | -0.48 $ · 7 % (nec. 33 %) · t -3.8 · 67 |
| todo a +20 %, stop −30 % | -1.05 $ · 63 % (nec. 86 %) · t -17.8 · 1640 | -0.71 $ · 58 % (nec. 82 %) · t -9.0 · 475 | -0.82 $ · 64 % (nec. 85 %) · t -8.5 · 511 | -0.79 $ · 45 % (nec. 77 %) · t -25.8 · 2142 | -0.67 $ · 49 % (nec. 77 %) · t -6.8 · 188 | -1.02 $ · 62 % (nec. 87 %) · t -7.2 · 246 | -1.38 $ · 47 % (nec. 84 %) · t -16.6 · 824 | -0.50 $ · 10 % (nec. 55 %) · t -4.4 · 67 |
| todo a +30 %, stop −20 % | -1.29 $ · 48 % (nec. 76 %) · t -19.6 · 1640 | -0.75 $ · 41 % (nec. 66 %) · t -9.0 · 475 | -0.87 $ · 51 % (nec. 73 %) · t -8.2 · 511 | -0.75 $ · 30 % (nec. 59 %) · t -25.5 · 2142 | -0.69 $ · 29 % (nec. 58 %) · t -8.0 · 188 | -1.20 $ · 47 % (nec. 76 %) · t -7.6 · 246 | -1.35 $ · 40 % (nec. 74 %) · t -15.3 · 824 | -0.49 $ · 9 % (nec. 46 %) · t -4.3 · 67 |
| todo a +50 %, stop −30 % | -1.82 $ · 37 % (nec. 67 %) · t -23.2 · 1640 | -0.78 $ · 38 % (nec. 56 %) · t -7.1 · 475 | -1.17 $ · 43 % (nec. 64 %) · t -8.7 · 511 | -0.85 $ · 27 % (nec. 49 %) · t -21.5 · 2142 | -0.60 $ · 35 % (nec. 51 %) · t -4.5 · 188 | -1.54 $ · 37 % (nec. 66 %) · t -8.4 · 246 | -1.49 $ · 35 % (nec. 64 %) · t -14.5 · 824 | -0.45 $ · 9 % (nec. 32 %) · t -3.4 · 67 |
| mitad a +30 %, resto a 2x o a 0 % | -1.82 $ · 31 % (nec. 68 %) · t -27.0 · 1640 | -0.89 $ · 44 % (nec. 70 %) · t -9.2 · 475 | -1.14 $ · 41 % (nec. 64 %) · t -9.3 · 511 | -0.85 $ · 36 % (nec. 67 %) · t -23.6 · 2142 | -0.72 $ · 40 % (nec. 66 %) · t -6.0 · 188 | -1.87 $ · 30 % (nec. 74 %) · t -12.3 · 246 | -1.42 $ · 33 % (nec. 63 %) · t -14.3 · 824 | -0.45 $ · 9 % (nec. 31 %) · t -3.3 · 67 |
| salir a los 30 min (stop −30 %) | -3.24 $ · 8 % (nec. 36 %) · t -9.4 · 1640 | -1.50 $ · 16 % (nec. 42 %) · t -10.5 · 475 | -3.20 $ · 8 % (nec. 49 %) · t -22.7 · 511 | -0.83 $ · 16 % (nec. 32 %) · t -12.2 · 2142 | -0.55 $ · 26 % (nec. 45 %) · t -4.1 · 188 | -3.00 $ · 10 % (nec. 82 %) · t -20.0 · 246 | -3.16 $ · 8 % (nec. 61 %) · t -33.8 · 824 | -0.50 $ · 1 % (nec. 74 %) · t -4.8 · 67 |
| mitad a 2x, resto trailing 40 % | -2.65 $ · 12 % (nec. 42 %) · t -14.2 · 1640 | -1.21 $ · 20 % (nec. 39 %) · t -9.2 · 475 | -2.09 $ · 14 % (nec. 44 %) · t -14.9 · 511 | -0.94 $ · 16 % (nec. 32 %) · t -16.9 · 2142 | -0.75 $ · 24 % (nec. 41 %) · t -4.7 · 188 | -2.82 $ · 11 % (nec. 62 %) · t -17.7 · 246 | -2.10 $ · 12 % (nec. 43 %) · t -17.9 · 824 | -0.44 $ · 7 % (nec. 25 %) · t -3.0 · 67 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
