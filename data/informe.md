# Prueba en papel del radar

Actualizado: 2026-12-20 00:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **557** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 557 | 8.3 % | 72 % | 8.6 % | -2103.22 $ | -2120.44 $ | -3.807 $ | -40.3 |
| Alertas de explosión | 371 | 7.0 % | 74 % | 8.1 % | -1505.29 $ | -1514.55 $ | -4.082 $ | -38.4 |
| Momentum | 177 | 10.2 % | 67 % | 10.2 % | -585.97 $ | -593.73 $ | -3.354 $ | -18.0 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 39 | 7.7 % | 74 % | 7.7 % | -123.07 $ | -126.00 $ | -3.231 $ | -10.2 |
| Sin filtro ENTRAR YA | 518 | 8.3 % | 72 % | 8.7 % | -1980.15 $ | -1994.44 $ | -3.850 $ | -39.1 |
| Anti-scam (todas) | 252 | 11.9 % | 65 % | 11.1 % | -740.97 $ | -755.70 $ | -2.999 $ | -19.2 |
| **Anti-scam desde 17/12 17:00** | 233 | 10.7 % | 68 % | 10.7 % | -718.77 $ | -732.63 $ | -3.144 $ | -20.6 |
| Rechazadas por anti-scam | 305 | 5.2 % | 80 % | 6.6 % | -1362.26 $ | -1364.74 $ | -4.475 $ | -44.8 |
| **Anti-scam v2 desde 17/12 18:50** | 152 | 11.2 % | 71 % | 9.9 % | -476.07 $ | -485.56 $ | -3.194 $ | -17.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 345 | 6.1 % | 74 % | 8.1 % | -1463.48 $ | -1469.12 $ | -4.258 $ | -40.2 |

Cierres: liquidez desaparecida (rug): 363, stop -30 %: 152, cierre a las 24h: 24, TP hecho; resto al stop: 18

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
| 20 holders · plan | 153 | 19.6 % | 68 % | -461.93 $ | -465.67 $ | -3.044 $ | -9.8 |
| 20 holders + anti-scam v2 · plan | 57 | 14.0 % | 58 % | -163.91 $ | -167.11 $ | -2.932 $ | -6.6 |
| Control sin filtro · plan | 24 | 0.0 % | – | -84.11 $ | -85.54 $ | -3.564 $ | -7.6 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 13 · confluencia 106

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 16 | 6.2 % | 85 % | -27.31 $ | -28.33 $ | -1.771 $ | -4.6 |
| Copia top semanal · espejo | 15 | 26.7 % | 63 % | -14.00 $ | -14.73 $ | -0.982 $ | -1.9 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 13 | 30.8 % | 66 % | -12.95 $ | -13.45 $ | -1.034 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 14 | 7.1 % | 86 % | -26.46 $ | -27.37 $ | -1.955 $ | -4.8 |
| Copia anti-scam v2 · espejo | 13 | 30.8 % | 66 % | -13.15 $ | -13.77 $ | -1.059 $ | -1.8 |
| Confluencia anti-scam v2 · plan | 576 | 11.6 % | 32 % | -970.24 $ | -1015.30 $ | -1.763 $ | -10.4 |
| Confluencia (3+ top) · plan | 674 | 11.7 % | 32 % | -1143.29 $ | -1195.73 $ | -1.774 $ | -10.8 |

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
| plan actual (−30 %, mitad a 2x) | -4.29 $ · 1 % (nec. 79 %) · t -30.3 · 148 | -3.21 $ · 5 % (nec. 75 %) · t -7.0 · 19 | -3.83 $ · 0 % · t -13.0 · 44 | -4.22 $ · 0 % · t -7.1 · 7 | – | -4.76 $ · 6 % (nec. 83 %) · t -12.3 · 16 | -3.57 $ · 1 % (nec. 74 %) · t -14.1 · 82 | – |
| todo a +20 %, stop −30 % | -1.56 $ · 59 % (nec. 88 %) · t -6.9 · 148 | -2.34 $ · 32 % (nec. 87 %) · t -4.2 · 19 | -1.47 $ · 57 % (nec. 87 %) · t -3.7 · 44 | -3.87 $ · 14 % (nec. 90 %) · t -4.5 · 7 | – | -1.23 $ · 69 % (nec. 90 %) · t -1.8 · 16 | -2.37 $ · 48 % (nec. 89 %) · t -7.4 · 82 | – |
| todo a +30 %, stop −20 % | -2.16 $ · 41 % (nec. 80 %) · t -8.9 · 148 | -2.70 $ · 5 % (nec. 74 %) · t -5.9 · 19 | -1.74 $ · 43 % (nec. 78 %) · t -4.0 · 44 | -4.08 $ · 0 % · t -6.0 · 7 | – | -1.67 $ · 56 % (nec. 83 %) · t -2.1 · 16 | -2.39 $ · 41 % (nec. 81 %) · t -7.0 · 82 | – |
| todo a +50 %, stop −30 % | -2.78 $ · 29 % (nec. 70 %) · t -10.5 · 148 | -2.67 $ · 16 % (nec. 64 %) · t -4.6 · 19 | -2.05 $ · 36 % (nec. 68 %) · t -4.1 · 44 | -4.22 $ · 0 % · t -7.1 · 7 | – | -3.42 $ · 25 % (nec. 75 %) · t -4.4 · 16 | -2.21 $ · 40 % (nec. 71 %) · t -5.6 · 82 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.96 $ · 17 % (nec. 70 %) · t -14.0 · 148 | -2.82 $ · 16 % (nec. 78 %) · t -5.3 · 19 | -2.42 $ · 23 % (nec. 65 %) · t -5.6 · 44 | -4.22 $ · 0 % · t -7.1 · 7 | – | -3.23 $ · 6 % (nec. 77 %) · t -6.8 · 16 | -2.24 $ · 34 % (nec. 66 %) · t -5.7 · 82 | – |
| salir a los 30 min (stop −30 %) | -4.81 $ · 0 % · t -59.9 · 148 | -3.76 $ · 0 % · t -9.8 · 19 | -4.67 $ · 0 % · t -27.4 · 44 | -4.02 $ · 0 % · t -5.5 · 7 | – | -4.84 $ · 0 % · t -15.9 · 16 | -5.07 $ · 0 % · t -125.5 · 82 | – |
| mitad a 2x, resto trailing 40 % | -4.11 $ · 5 % (nec. 57 %) · t -22.1 · 148 | -2.93 $ · 11 % (nec. 55 %) · t -4.9 · 19 | -3.56 $ · 7 % (nec. 53 %) · t -9.1 · 44 | -4.22 $ · 0 % · t -7.1 · 7 | – | -4.76 $ · 6 % (nec. 83 %) · t -12.3 · 16 | -3.44 $ · 4 % (nec. 50 %) · t -12.1 · 82 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
