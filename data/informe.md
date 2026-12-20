# Prueba en papel del radar

Actualizado: 2026-12-20 06:44 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **630** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 630 | 8.9 % | 72 % | 9.8 % | -2353.40 $ | -2373.21 $ | -3.767 $ | -41.6 |
| Alertas de explosión | 414 | 7.5 % | 74 % | 9.2 % | -1662.15 $ | -1672.72 $ | -4.040 $ | -39.1 |
| Momentum | 206 | 11.2 % | 68 % | 11.7 % | -678.90 $ | -687.94 $ | -3.340 $ | -19.2 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 45 | 8.9 % | 72 % | 11.1 % | -133.74 $ | -137.30 $ | -3.051 $ | -9.9 |
| Sin filtro ENTRAR YA | 585 | 8.9 % | 72 % | 9.7 % | -2219.66 $ | -2235.91 $ | -3.822 $ | -40.5 |
| Anti-scam (todas) | 278 | 12.9 % | 64 % | 12.6 % | -800.82 $ | -817.79 $ | -2.942 $ | -19.3 |
| **Anti-scam desde 17/12 17:00** | 259 | 12.0 % | 66 % | 12.4 % | -778.62 $ | -794.73 $ | -3.068 $ | -20.4 |
| Rechazadas por anti-scam | 352 | 5.7 % | 81 % | 7.7 % | -1552.58 $ | -1555.42 $ | -4.419 $ | -46.2 |
| **Anti-scam v2 desde 17/12 18:50** | 173 | 12.7 % | 68 % | 12.1 % | -523.12 $ | -534.46 $ | -3.089 $ | -16.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 397 | 6.5 % | 76 % | 9.1 % | -1666.61 $ | -1672.99 $ | -4.214 $ | -42.2 |

Cierres: liquidez desaparecida (rug): 417, stop -30 %: 164, cierre a las 24h: 26, TP hecho; resto al stop: 23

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
| Control sin filtro · plan | 48 | 0.0 % | – | -178.02 $ | -181.13 $ | -3.773 $ | -12.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 105

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 19 | 15.8 % | 62 % | -25.84 $ | -27.00 $ | -1.421 $ | -3.4 |
| Copia top semanal · espejo | 20 | 25.0 % | 69 % | -23.99 $ | -25.16 $ | -1.258 $ | -2.7 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 18 | 27.8 % | 71 % | -22.94 $ | -23.87 $ | -1.326 $ | -2.5 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 16 | 12.5 % | 57 % | -25.52 $ | -26.42 $ | -1.652 $ | -3.5 |
| Copia anti-scam v2 · espejo | 17 | 23.5 % | 69 % | -23.66 $ | -24.59 $ | -1.446 $ | -2.7 |
| Confluencia anti-scam v2 · plan | 654 | 12.2 % | 31 % | -1022.11 $ | -1072.99 $ | -1.641 $ | -9.4 |
| Confluencia (3+ top) · plan | 761 | 12.2 % | 31 % | -1216.40 $ | -1275.53 $ | -1.676 $ | -10.2 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 10. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -4.08 $ · 2 % (nec. 78 %) · t -31.2 · 204 | -2.83 $ · 8 % (nec. 73 %) · t -8.2 · 36 | -3.56 $ · 1 % (nec. 76 %) · t -14.2 · 68 | -0.71 $ · 19 % (nec. 28 %) · t -1.2 · 74 | +0.04 $ · 50 % (nec. 49 %) · t +0.0 · 4 | -3.76 $ · 8 % (nec. 80 %) · t -8.6 · 24 | -3.35 $ · 1 % (nec. 72 %) · t -14.6 · 100 | -0.61 $ · 0 % · t – · 2 |
| todo a +20 %, stop −30 % | -1.46 $ · 59 % (nec. 88 %) · t -7.8 · 204 | -1.86 $ · 39 % (nec. 86 %) · t -4.8 · 36 | -1.19 $ · 62 % (nec. 87 %) · t -3.9 · 68 | -1.06 $ · 46 % (nec. 81 %) · t -5.2 · 74 | -0.01 $ · 75 % (nec. 76 %) · t -0.0 · 4 | -1.08 $ · 67 % (nec. 89 %) · t -2.1 · 24 | -2.29 $ · 42 % (nec. 87 %) · t -8.2 · 100 | -0.61 $ · 0 % · t – · 2 |
| todo a +30 %, stop −20 % | -2.01 $ · 42 % (nec. 79 %) · t -9.8 · 204 | -2.10 $ · 19 % (nec. 74 %) · t -5.6 · 36 | -1.38 $ · 49 % (nec. 77 %) · t -4.1 · 68 | -1.06 $ · 28 % (nec. 65 %) · t -5.4 · 74 | -0.15 $ · 50 % (nec. 56 %) · t -0.2 · 4 | -1.34 $ · 54 % (nec. 80 %) · t -2.3 · 24 | -2.27 $ · 37 % (nec. 79 %) · t -7.7 · 100 | -0.61 $ · 0 % · t – · 2 |
| todo a +50 %, stop −30 % | -2.69 $ · 29 % (nec. 69 %) · t -11.9 · 204 | -2.02 $ · 25 % (nec. 63 %) · t -4.4 · 36 | -1.84 $ · 40 % (nec. 68 %) · t -4.5 · 68 | -1.12 $ · 27 % (nec. 54 %) · t -4.6 · 74 | -0.33 $ · 50 % (nec. 61 %) · t -0.4 · 4 | -2.77 $ · 25 % (nec. 72 %) · t -4.7 · 24 | -2.12 $ · 36 % (nec. 68 %) · t -6.2 · 100 | -0.61 $ · 0 % · t – · 2 |
| mitad a +30 %, resto a 2x o a 0 % | -2.72 $ · 20 % (nec. 69 %) · t -14.5 · 204 | -2.20 $ · 25 % (nec. 72 %) · t -5.2 · 36 | -1.92 $ · 31 % (nec. 67 %) · t -5.4 · 68 | -1.18 $ · 34 % (nec. 68 %) · t -5.1 · 74 | +0.44 $ · 75 % (nec. 61 %) · t +0.5 · 4 | -2.44 $ · 21 % (nec. 77 %) · t -5.2 · 24 | -2.17 $ · 30 % (nec. 63 %) · t -6.4 · 100 | -0.61 $ · 0 % · t – · 2 |
| salir a los 30 min (stop −30 %) | -4.69 $ · 0 % · t -58.3 · 204 | -3.47 $ · 0 % · t -12.0 · 36 | -4.54 $ · 0 % · t -30.0 · 68 | -0.76 $ · 19 % (nec. 30 %) · t -1.5 · 74 | -0.16 $ · 25 % (nec. 62 %) · t -1.3 · 4 | -3.82 $ · 4 % (nec. 89 %) · t -8.7 · 24 | -4.68 $ · 0 % · t -37.1 · 100 | -0.60 $ · 0 % · t – · 2 |
| mitad a 2x, resto trailing 40 % | -3.92 $ · 5 % (nec. 57 %) · t -24.0 · 204 | -2.59 $ · 11 % (nec. 53 %) · t -6.1 · 36 | -3.30 $ · 7 % (nec. 52 %) · t -10.3 · 68 | -1.10 $ · 19 % (nec. 38 %) · t -3.5 · 74 | +0.04 $ · 50 % (nec. 49 %) · t +0.0 · 4 | -3.76 $ · 8 % (nec. 80 %) · t -8.6 · 24 | -3.25 $ · 3 % (nec. 48 %) · t -12.8 · 100 | -0.61 $ · 0 % · t – · 2 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
