# Prueba en papel del radar

Actualizado: 2026-12-20 01:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **565** · abiertas: **29**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 565 | 8.5 % | 72 % | 8.8 % | -2131.84 $ | -2149.24 $ | -3.804 $ | -40.5 |
| Alertas de explosión | 375 | 6.9 % | 74 % | 8.0 % | -1525.69 $ | -1535.01 $ | -4.093 $ | -38.9 |
| Momentum | 181 | 11.0 % | 68 % | 11.0 % | -594.19 $ | -602.06 $ | -3.326 $ | -17.9 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 40 | 7.5 % | 74 % | 7.5 % | -128.17 $ | -131.16 $ | -3.279 $ | -10.5 |
| Sin filtro ENTRAR YA | 525 | 8.6 % | 72 % | 9.0 % | -2003.66 $ | -2018.07 $ | -3.844 $ | -39.1 |
| Anti-scam (todas) | 255 | 11.8 % | 65 % | 11.0 % | -756.27 $ | -771.19 $ | -3.024 $ | -19.6 |
| **Anti-scam desde 17/12 17:00** | 236 | 10.6 % | 68 % | 10.6 % | -734.07 $ | -748.12 $ | -3.170 $ | -20.9 |
| Rechazadas por anti-scam | 310 | 5.8 % | 80 % | 7.1 % | -1375.57 $ | -1378.05 $ | -4.445 $ | -43.9 |
| **Anti-scam v2 desde 17/12 18:50** | 155 | 11.0 % | 71 % | 9.7 % | -491.37 $ | -501.05 $ | -3.233 $ | -17.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 350 | 6.6 % | 75 % | 8.6 % | -1476.79 $ | -1482.43 $ | -4.236 $ | -39.7 |

Cierres: liquidez desaparecida (rug): 371, stop -30 %: 152, cierre a las 24h: 24, TP hecho; resto al stop: 18

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), MISANTHROPIC (+4.52 $, momentum), LAURA (+4.44 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 47 | 21.3 % | 69 % | -123.39 $ | -127.25 $ | -2.708 $ | -6.5 |
| Azar + anti-scam v1 · plan | 40 | 25.0 % | 67 % | -87.69 $ | -91.30 $ | -2.283 $ | -5.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 154 | 19.5 % | 68 % | -463.63 $ | -467.48 $ | -3.036 $ | -9.9 |
| 20 holders + anti-scam v2 · plan | 58 | 13.8 % | 58 % | -165.61 $ | -168.92 $ | -2.912 $ | -6.7 |
| Control sin filtro · plan | 27 | 0.0 % | – | -94.60 $ | -96.28 $ | -3.566 $ | -8.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 12 · confluencia 110

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 17 | 5.9 % | 85 % | -29.21 $ | -30.24 $ | -1.779 $ | -5.0 |
| Copia top semanal · espejo | 15 | 26.7 % | 63 % | -14.00 $ | -14.73 $ | -0.982 $ | -1.9 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 13 | 30.8 % | 66 % | -12.95 $ | -13.45 $ | -1.034 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 15 | 6.7 % | 86 % | -28.37 $ | -29.27 $ | -1.952 $ | -5.1 |
| Copia anti-scam v2 · espejo | 13 | 30.8 % | 66 % | -13.15 $ | -13.77 $ | -1.059 $ | -1.8 |
| Confluencia anti-scam v2 · plan | 587 | 11.9 % | 33 % | -981.72 $ | -1027.62 $ | -1.751 $ | -10.5 |
| Confluencia (3+ top) · plan | 685 | 12.0 % | 33 % | -1154.78 $ | -1208.04 $ | -1.764 $ | -10.9 |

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
| plan actual (−30 %, mitad a 2x) | -4.25 $ · 1 % (nec. 79 %) · t -30.3 · 156 | -3.33 $ · 5 % (nec. 75 %) · t -7.9 · 22 | -3.74 $ · 0 % · t -12.8 · 48 | -2.56 $ · 5 % (nec. 47 %) · t -5.9 · 21 | – | -4.76 $ · 6 % (nec. 83 %) · t -12.3 · 16 | -3.49 $ · 1 % (nec. 73 %) · t -13.8 · 84 | – |
| todo a +20 %, stop −30 % | -1.61 $ · 58 % (nec. 88 %) · t -7.4 · 156 | -2.32 $ · 32 % (nec. 87 %) · t -4.5 · 22 | -1.42 $ · 58 % (nec. 87 %) · t -3.7 · 48 | -1.99 $ · 33 % (nec. 86 %) · t -4.0 · 21 | – | -1.23 $ · 69 % (nec. 90 %) · t -1.8 · 16 | -2.32 $ · 46 % (nec. 88 %) · t -7.4 · 84 | – |
| todo a +30 %, stop −20 % | -2.21 $ · 40 % (nec. 80 %) · t -9.4 · 156 | -2.87 $ · 5 % (nec. 75 %) · t -6.7 · 22 | -1.76 $ · 44 % (nec. 78 %) · t -4.2 · 48 | -2.00 $ · 19 % (nec. 73 %) · t -4.1 · 21 | – | -1.67 $ · 56 % (nec. 83 %) · t -2.1 · 16 | -2.34 $ · 40 % (nec. 80 %) · t -7.0 · 84 | – |
| todo a +50 %, stop −30 % | -2.79 $ · 29 % (nec. 70 %) · t -10.8 · 156 | -2.86 $ · 14 % (nec. 65 %) · t -5.4 · 22 | -2.01 $ · 38 % (nec. 68 %) · t -4.1 · 48 | -2.25 $ · 14 % (nec. 60 %) · t -4.5 · 21 | – | -3.42 $ · 25 % (nec. 75 %) · t -4.4 · 16 | -2.17 $ · 39 % (nec. 70 %) · t -5.6 · 84 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.95 $ · 17 % (nec. 69 %) · t -14.1 · 156 | -2.99 $ · 14 % (nec. 79 %) · t -6.2 · 22 | -2.31 $ · 25 % (nec. 64 %) · t -5.4 · 48 | -2.32 $ · 19 % (nec. 83 %) · t -5.1 · 21 | – | -3.23 $ · 6 % (nec. 77 %) · t -6.8 · 16 | -2.19 $ · 33 % (nec. 65 %) · t -5.7 · 84 | – |
| salir a los 30 min (stop −30 %) | -4.81 $ · 0 % · t -61.1 · 156 | -3.80 $ · 0 % · t -10.8 · 22 | -4.71 $ · 0 % · t -30.0 · 48 | -2.33 $ · 10 % (nec. 62 %) · t -5.0 · 21 | – | -4.84 $ · 0 % · t -15.9 · 16 | -4.96 $ · 0 % · t -56.7 · 84 | – |
| mitad a 2x, resto trailing 40 % | -4.08 $ · 5 % (nec. 57 %) · t -22.6 · 156 | -3.09 $ · 9 % (nec. 55 %) · t -5.8 · 22 | -3.49 $ · 6 % (nec. 52 %) · t -9.3 · 48 | -2.56 $ · 5 % (nec. 47 %) · t -5.9 · 21 | – | -4.76 $ · 6 % (nec. 83 %) · t -12.3 · 16 | -3.37 $ · 4 % (nec. 49 %) · t -11.9 · 84 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
