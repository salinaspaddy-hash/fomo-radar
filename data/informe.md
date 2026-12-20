# Prueba en papel del radar

Actualizado: 2026-12-20 01:38 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **569** · abiertas: **28**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 569 | 8.4 % | 72 % | 9.0 % | -2144.58 $ | -2162.14 $ | -3.800 $ | -40.6 |
| Alertas de explosión | 378 | 6.9 % | 74 % | 8.2 % | -1535.91 $ | -1545.29 $ | -4.088 $ | -38.9 |
| Momentum | 182 | 11.0 % | 68 % | 11.0 % | -596.71 $ | -604.68 $ | -3.322 $ | -18.0 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 40 | 7.5 % | 74 % | 7.5 % | -128.17 $ | -131.16 $ | -3.279 $ | -10.5 |
| Sin filtro ENTRAR YA | 529 | 8.5 % | 72 % | 9.1 % | -2016.40 $ | -2030.97 $ | -3.839 $ | -39.2 |
| Anti-scam (todas) | 257 | 11.7 % | 65 % | 10.9 % | -763.83 $ | -778.91 $ | -3.031 $ | -19.7 |
| **Anti-scam desde 17/12 17:00** | 238 | 10.5 % | 68 % | 10.5 % | -741.63 $ | -755.84 $ | -3.176 $ | -21.1 |
| Rechazadas por anti-scam | 312 | 5.8 % | 80 % | 7.4 % | -1380.75 $ | -1383.23 $ | -4.433 $ | -43.6 |
| **Anti-scam v2 desde 17/12 18:50** | 157 | 10.8 % | 71 % | 9.6 % | -498.93 $ | -508.77 $ | -3.241 $ | -18.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 352 | 6.5 % | 75 % | 8.8 % | -1481.97 $ | -1487.61 $ | -4.226 $ | -39.6 |

Cierres: liquidez desaparecida (rug): 373, stop -30 %: 154, cierre a las 24h: 24, TP hecho; resto al stop: 18

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), MISANTHROPIC (+4.52 $, momentum), LAURA (+4.44 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 49 | 20.4 % | 69 % | -128.59 $ | -132.59 $ | -2.706 $ | -6.7 |
| Azar + anti-scam v1 · plan | 41 | 24.4 % | 67 % | -87.79 $ | -91.54 $ | -2.233 $ | -5.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 154 | 19.5 % | 68 % | -463.63 $ | -467.48 $ | -3.036 $ | -9.9 |
| 20 holders + anti-scam v2 · plan | 58 | 13.8 % | 58 % | -165.61 $ | -168.92 $ | -2.912 $ | -6.7 |
| Control sin filtro · plan | 29 | 0.0 % | – | -99.81 $ | -101.68 $ | -3.506 $ | -8.2 |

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
| Confluencia anti-scam v2 · plan | 594 | 11.8 % | 33 % | -996.45 $ | -1042.86 $ | -1.756 $ | -10.6 |
| Confluencia (3+ top) · plan | 692 | 11.8 % | 33 % | -1169.50 $ | -1223.29 $ | -1.768 $ | -11.0 |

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
| plan actual (−30 %, mitad a 2x) | -4.21 $ · 1 % (nec. 79 %) · t -29.9 · 159 | -3.27 $ · 4 % (nec. 75 %) · t -8.0 · 23 | -3.70 $ · 0 % · t -12.9 · 49 | -2.31 $ · 8 % (nec. 52 %) · t -5.7 · 25 | – | -4.54 $ · 6 % (nec. 82 %) · t -10.8 · 18 | -3.49 $ · 1 % (nec. 73 %) · t -13.8 · 84 | – |
| todo a +20 %, stop −30 % | -1.62 $ · 57 % (nec. 88 %) · t -7.5 · 159 | -2.30 $ · 30 % (nec. 87 %) · t -4.7 · 23 | -1.43 $ · 57 % (nec. 87 %) · t -3.9 · 49 | -1.78 $ · 36 % (nec. 85 %) · t -4.1 · 25 | – | -1.35 $ · 67 % (nec. 90 %) · t -2.1 · 18 | -2.32 $ · 46 % (nec. 88 %) · t -7.4 · 84 | – |
| todo a +30 %, stop −20 % | -2.20 $ · 40 % (nec. 79 %) · t -9.4 · 159 | -2.81 $ · 4 % (nec. 75 %) · t -6.8 · 23 | -1.75 $ · 43 % (nec. 78 %) · t -4.3 · 49 | -1.81 $ · 20 % (nec. 72 %) · t -4.3 · 25 | – | -1.71 $ · 56 % (nec. 83 %) · t -2.3 · 18 | -2.34 $ · 40 % (nec. 80 %) · t -7.0 · 84 | – |
| todo a +50 %, stop −30 % | -2.77 $ · 29 % (nec. 70 %) · t -10.8 · 159 | -2.82 $ · 13 % (nec. 64 %) · t -5.6 · 23 | -2.01 $ · 37 % (nec. 68 %) · t -4.2 · 49 | -2.04 $ · 16 % (nec. 59 %) · t -4.5 · 25 | – | -3.22 $ · 28 % (nec. 74 %) · t -4.3 · 18 | -2.17 $ · 39 % (nec. 70 %) · t -5.6 · 84 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.92 $ · 18 % (nec. 69 %) · t -14.0 · 159 | -2.95 $ · 13 % (nec. 78 %) · t -6.4 · 23 | -2.31 $ · 24 % (nec. 64 %) · t -5.4 · 49 | -2.08 $ · 20 % (nec. 74 %) · t -4.8 · 25 | – | -3.01 $ · 11 % (nec. 66 %) · t -5.5 · 18 | -2.19 $ · 33 % (nec. 65 %) · t -5.7 · 84 | – |
| salir a los 30 min (stop −30 %) | -4.79 $ · 0 % · t -60.4 · 159 | -3.72 $ · 0 % · t -10.7 · 23 | -4.65 $ · 0 % · t -28.3 · 49 | -2.06 $ · 12 % (nec. 55 %) · t -4.6 · 25 | – | -4.87 $ · 0 % · t -18.0 · 18 | -4.96 $ · 0 % · t -56.7 · 84 | – |
| mitad a 2x, resto trailing 40 % | -4.05 $ · 5 % (nec. 57 %) · t -22.6 · 159 | -3.04 $ · 9 % (nec. 54 %) · t -5.9 · 23 | -3.46 $ · 6 % (nec. 52 %) · t -9.4 · 49 | -2.29 $ · 8 % (nec. 50 %) · t -5.5 · 25 | – | -4.54 $ · 6 % (nec. 82 %) · t -10.8 · 18 | -3.37 $ · 4 % (nec. 49 %) · t -11.9 · 84 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
