# Prueba en papel del radar

Actualizado: 2026-12-20 06:02 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **624** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 624 | 8.8 % | 71 % | 9.6 % | -2333.28 $ | -2352.96 $ | -3.771 $ | -41.5 |
| Alertas de explosión | 410 | 7.6 % | 74 % | 9.3 % | -1641.75 $ | -1652.32 $ | -4.030 $ | -38.6 |
| Momentum | 204 | 10.8 % | 67 % | 10.8 % | -679.18 $ | -688.09 $ | -3.373 $ | -19.4 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 45 | 8.9 % | 72 % | 11.1 % | -133.74 $ | -137.30 $ | -3.051 $ | -9.9 |
| Sin filtro ENTRAR YA | 579 | 8.8 % | 71 % | 9.5 % | -2199.54 $ | -2215.67 $ | -3.827 $ | -40.4 |
| Anti-scam (todas) | 278 | 12.9 % | 64 % | 12.6 % | -800.82 $ | -817.79 $ | -2.942 $ | -19.3 |
| **Anti-scam desde 17/12 17:00** | 259 | 12.0 % | 66 % | 12.4 % | -778.62 $ | -794.73 $ | -3.068 $ | -20.4 |
| Rechazadas por anti-scam | 346 | 5.5 % | 81 % | 7.2 % | -1532.46 $ | -1535.17 $ | -4.437 $ | -46.5 |
| **Anti-scam v2 desde 17/12 18:50** | 173 | 12.7 % | 68 % | 12.1 % | -523.12 $ | -534.46 $ | -3.089 $ | -16.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 391 | 6.4 % | 76 % | 8.7 % | -1646.49 $ | -1652.75 $ | -4.227 $ | -42.2 |

Cierres: liquidez desaparecida (rug): 411, stop -30 %: 164, cierre a las 24h: 26, TP hecho; resto al stop: 23

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts), MISANTHROPIC (+4.52 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 54 | 20.4 % | 70 % | -147.41 $ | -151.66 $ | -2.809 $ | -7.4 |
| Azar + anti-scam v1 · plan | 46 | 23.9 % | 69 % | -106.61 $ | -110.61 $ | -2.405 $ | -5.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 176 | 19.3 % | 68 % | -516.06 $ | -520.81 $ | -2.959 $ | -10.7 |
| 20 holders + anti-scam v2 · plan | 66 | 16.7 % | 60 % | -174.98 $ | -178.73 $ | -2.708 $ | -6.7 |
| Control sin filtro · plan | 44 | 0.0 % | – | -161.85 $ | -164.78 $ | -3.745 $ | -11.3 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 104

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 19 | 15.8 % | 62 % | -25.84 $ | -27.00 $ | -1.421 $ | -3.4 |
| Copia top semanal · espejo | 19 | 26.3 % | 67 % | -19.08 $ | -20.19 $ | -1.063 $ | -2.4 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 17 | 29.4 % | 69 % | -18.04 $ | -18.90 $ | -1.112 $ | -2.2 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 16 | 12.5 % | 57 % | -25.52 $ | -26.42 $ | -1.652 $ | -3.5 |
| Copia anti-scam v2 · espejo | 16 | 25.0 % | 66 % | -18.76 $ | -19.61 $ | -1.226 $ | -2.4 |
| Confluencia anti-scam v2 · plan | 647 | 12.1 % | 31 % | -1024.17 $ | -1074.33 $ | -1.660 $ | -9.6 |
| Confluencia (3+ top) · plan | 754 | 12.1 % | 31 % | -1218.46 $ | -1276.88 $ | -1.693 $ | -10.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -4.08 $ · 2 % (nec. 78 %) · t -30.8 · 199 | -2.83 $ · 8 % (nec. 73 %) · t -8.2 · 36 | -3.60 $ · 1 % (nec. 76 %) · t -14.4 · 67 | -0.98 $ · 16 % (nec. 29 %) · t -1.6 · 69 | +0.04 $ · 50 % (nec. 49 %) · t +0.0 · 4 | -3.84 $ · 9 % (nec. 81 %) · t -8.6 · 23 | -3.40 $ · 1 % (nec. 73 %) · t -14.7 · 98 | -0.57 $ · 0 % · t – · 1 |
| todo a +20 %, stop −30 % | -1.45 $ · 59 % (nec. 88 %) · t -7.7 · 199 | -1.86 $ · 39 % (nec. 86 %) · t -4.8 · 36 | -1.21 $ · 61 % (nec. 87 %) · t -3.9 · 67 | -1.14 $ · 43 % (nec. 82 %) · t -5.3 · 69 | -0.01 $ · 75 % (nec. 76 %) · t -0.0 · 4 | -1.15 $ · 65 % (nec. 89 %) · t -2.2 · 23 | -2.32 $ · 43 % (nec. 87 %) · t -8.2 · 98 | -0.57 $ · 0 % · t – · 1 |
| todo a +30 %, stop −20 % | -2.01 $ · 42 % (nec. 79 %) · t -9.7 · 199 | -2.10 $ · 19 % (nec. 74 %) · t -5.6 · 36 | -1.42 $ · 48 % (nec. 77 %) · t -4.2 · 67 | -1.11 $ · 28 % (nec. 65 %) · t -5.3 · 69 | -0.15 $ · 50 % (nec. 56 %) · t -0.2 · 4 | -1.44 $ · 52 % (nec. 80 %) · t -2.4 · 23 | -2.30 $ · 38 % (nec. 79 %) · t -7.7 · 98 | -0.57 $ · 0 % · t – · 1 |
| todo a +50 %, stop −30 % | -2.67 $ · 30 % (nec. 69 %) · t -11.7 · 199 | -2.02 $ · 25 % (nec. 63 %) · t -4.4 · 36 | -1.89 $ · 39 % (nec. 68 %) · t -4.6 · 67 | -1.22 $ · 25 % (nec. 54 %) · t -4.8 · 69 | -0.33 $ · 50 % (nec. 61 %) · t -0.4 · 4 | -2.81 $ · 26 % (nec. 73 %) · t -4.5 · 23 | -2.14 $ · 37 % (nec. 69 %) · t -6.2 · 98 | -0.57 $ · 0 % · t – · 1 |
| mitad a +30 %, resto a 2x o a 0 % | -2.72 $ · 20 % (nec. 69 %) · t -14.3 · 199 | -2.20 $ · 25 % (nec. 72 %) · t -5.2 · 36 | -1.98 $ · 30 % (nec. 67 %) · t -5.6 · 67 | -1.25 $ · 32 % (nec. 68 %) · t -5.2 · 69 | +0.44 $ · 75 % (nec. 61 %) · t +0.5 · 4 | -2.55 $ · 17 % (nec. 73 %) · t -5.3 · 23 | -2.19 $ · 31 % (nec. 63 %) · t -6.4 · 98 | -0.57 $ · 0 % · t – · 1 |
| salir a los 30 min (stop −30 %) | -4.68 $ · 0 % · t -56.8 · 199 | -3.47 $ · 0 % · t -12.0 · 36 | -4.53 $ · 0 % · t -29.6 · 67 | -0.96 $ · 16 % (nec. 30 %) · t -1.8 · 69 | -0.16 $ · 25 % (nec. 62 %) · t -1.3 · 4 | -3.90 $ · 4 % (nec. 89 %) · t -8.6 · 23 | -4.75 $ · 0 % · t -40.8 · 98 | -0.56 $ · 0 % · t – · 1 |
| mitad a 2x, resto trailing 40 % | -3.91 $ · 6 % (nec. 57 %) · t -23.6 · 199 | -2.59 $ · 11 % (nec. 53 %) · t -6.1 · 36 | -3.34 $ · 7 % (nec. 53 %) · t -10.4 · 67 | -1.35 $ · 16 % (nec. 41 %) · t -4.9 · 69 | +0.04 $ · 50 % (nec. 49 %) · t +0.0 · 4 | -3.84 $ · 9 % (nec. 81 %) · t -8.6 · 23 | -3.29 $ · 3 % (nec. 48 %) · t -12.9 · 98 | -0.57 $ · 0 % · t – · 1 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
