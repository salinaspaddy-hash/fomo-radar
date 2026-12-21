# Prueba en papel del radar

Actualizado: 2026-12-21 21:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **982** · abiertas: **30**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 982 | 10.7 % | 71 % | 12.3 % | -3593.34 $ | -3621.65 $ | -3.688 $ | -46.5 |
| Alertas de explosión | 649 | 8.3 % | 75 % | 10.8 % | -2583.74 $ | -2599.36 $ | -4.005 $ | -47.8 |
| Momentum | 323 | 15.2 % | 66 % | 15.8 % | -997.25 $ | -1009.73 $ | -3.126 $ | -18.9 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 54 | 14.8 % | 45 % | 16.7 % | -122.48 $ | -126.80 $ | -2.348 $ | -4.0 |
| Sin filtro ENTRAR YA | 928 | 10.5 % | 74 % | 12.1 % | -3470.86 $ | -3494.85 $ | -3.766 $ | -49.5 |
| Anti-scam (todas) | 368 | 14.7 % | 61 % | 13.9 % | -1002.27 $ | -1025.50 $ | -2.787 $ | -18.4 |
| **Anti-scam desde 17/12 17:00** | 349 | 14.0 % | 62 % | 13.8 % | -980.07 $ | -1002.43 $ | -2.872 $ | -18.9 |
| Rechazadas por anti-scam | 614 | 8.3 % | 80 % | 11.4 % | -2591.07 $ | -2596.15 $ | -4.228 $ | -51.9 |
| **Anti-scam v2 desde 17/12 18:50** | 247 | 14.6 % | 61 % | 13.4 % | -675.77 $ | -692.07 $ | -2.802 $ | -14.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 675 | 9.0 % | 78 % | 12.3 % | -2753.89 $ | -2763.82 $ | -4.095 $ | -49.9 |

Cierres: liquidez desaparecida (rug): 689, stop -30 %: 222, cierre a las 24h: 37, TP hecho; resto al stop: 34

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), e/opt (+5.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 107 | 15.0 % | 72 % | -334.76 $ | -342.67 $ | -3.202 $ | -12.8 |
| Azar + anti-scam v1 · plan | 93 | 17.2 % | 71 % | -268.40 $ | -275.80 $ | -2.966 $ | -10.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 398 | 18.8 % | 68 % | -1189.73 $ | -1200.82 $ | -3.017 $ | -18.1 |
| 20 holders + anti-scam v2 · plan | 152 | 19.1 % | 57 % | -362.39 $ | -371.03 $ | -2.441 $ | -8.9 |
| Control sin filtro · plan | 193 | 0.0 % | – | -791.86 $ | -802.37 $ | -4.157 $ | -30.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 18 · confluencia 96

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 48 | 18.8 % | 48 % | -54.22 $ | -57.52 $ | -1.198 $ | -3.4 |
| Copia top semanal · espejo | 49 | 24.5 % | 39 % | -31.07 $ | -34.57 $ | -0.705 $ | -1.3 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 47 | 25.5 % | 40 % | -30.02 $ | -33.28 $ | -0.708 $ | -1.3 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 42 | 14.3 % | 39 % | -52.45 $ | -55.14 $ | -1.313 $ | -3.3 |
| Copia anti-scam v2 · espejo | 43 | 18.6 % | 49 % | -50.65 $ | -53.26 $ | -1.239 $ | -3.3 |
| Confluencia anti-scam v2 · plan | 1067 | 14.9 % | 30 % | -1380.90 $ | -1466.22 $ | -1.374 $ | -9.6 |
| Confluencia (3+ top) · plan | 1235 | 14.3 % | 30 % | -1725.21 $ | -1822.97 $ | -1.476 $ | -11.2 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.49 $ · 6 % (nec. 65 %) · t -31.8 · 514 | -1.66 $ · 23 % (nec. 57 %) · t -5.6 · 114 | -2.72 $ · 9 % (nec. 54 %) · t -12.0 · 177 | -0.96 $ · 17 % (nec. 33 %) · t -6.1 · 453 | -0.88 $ · 22 % (nec. 44 %) · t -2.2 · 27 | -3.36 $ · 9 % (nec. 79 %) · t -12.7 · 70 | -2.95 $ · 7 % (nec. 69 %) · t -20.6 · 285 | -0.58 $ · 10 % (nec. 42 %) · t -2.1 · 21 |
| todo a +20 %, stop −30 % | -1.37 $ · 59 % (nec. 87 %) · t -12.0 · 514 | -0.94 $ · 56 % (nec. 84 %) · t -5.1 · 114 | -0.86 $ · 66 % (nec. 86 %) · t -5.1 · 177 | -0.85 $ · 47 % (nec. 79 %) · t -11.6 · 453 | -0.62 $ · 48 % (nec. 75 %) · t -2.7 · 27 | -0.93 $ · 69 % (nec. 89 %) · t -3.3 · 70 | -1.73 $ · 47 % (nec. 86 %) · t -11.3 · 285 | -0.65 $ · 10 % (nec. 68 %) · t -2.6 · 21 |
| todo a +30 %, stop −20 % | -1.65 $ · 46 % (nec. 78 %) · t -13.1 · 514 | -1.06 $ · 39 % (nec. 70 %) · t -5.4 · 114 | -0.93 $ · 54 % (nec. 75 %) · t -4.9 · 177 | -0.86 $ · 30 % (nec. 62 %) · t -12.0 · 453 | -0.43 $ · 37 % (nec. 55 %) · t -1.9 · 27 | -1.18 $ · 54 % (nec. 79 %) · t -3.7 · 70 | -1.71 $ · 40 % (nec. 77 %) · t -10.6 · 285 | -0.60 $ · 10 % (nec. 55 %) · t -2.4 · 21 |
| todo a +50 %, stop −30 % | -2.13 $ · 35 % (nec. 68 %) · t -14.7 · 514 | -1.03 $ · 38 % (nec. 59 %) · t -4.1 · 114 | -1.26 $ · 44 % (nec. 65 %) · t -5.3 · 177 | -0.98 $ · 26 % (nec. 51 %) · t -10.7 · 453 | -0.56 $ · 37 % (nec. 54 %) · t -1.7 · 27 | -1.79 $ · 39 % (nec. 70 %) · t -4.9 · 70 | -1.90 $ · 34 % (nec. 67 %) · t -10.2 · 285 | -0.58 $ · 10 % (nec. 41 %) · t -2.1 · 21 |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 27 % (nec. 69 %) · t -17.8 · 514 | -1.15 $ · 41 % (nec. 71 %) · t -5.1 · 114 | -1.32 $ · 38 % (nec. 65 %) · t -6.3 · 177 | -0.95 $ · 36 % (nec. 68 %) · t -11.2 · 453 | -0.68 $ · 48 % (nec. 79 %) · t -2.9 · 27 | -2.03 $ · 29 % (nec. 73 %) · t -6.7 · 70 | -1.83 $ · 31 % (nec. 64 %) · t -10.3 · 285 | -0.54 $ · 10 % (nec. 35 %) · t -1.9 · 21 |
| salir a los 30 min (stop −30 %) | -4.03 $ · 4 % (nec. 49 %) · t -33.5 · 514 | -1.57 $ · 16 % (nec. 36 %) · t -3.8 · 114 | -3.43 $ · 7 % (nec. 40 %) · t -12.2 · 177 | -0.75 $ · 17 % (nec. 29 %) · t -3.4 · 453 | -0.46 $ · 26 % (nec. 57 %) · t -2.5 · 27 | -3.77 $ · 4 % (nec. 86 %) · t -14.9 · 70 | -3.87 $ · 5 % (nec. 77 %) · t -31.6 · 285 | -0.58 $ · 0 % · t -2.5 · 21 |
| mitad a 2x, resto trailing 40 % | -3.22 $ · 9 % (nec. 47 %) · t -23.3 · 514 | -1.17 $ · 24 % (nec. 41 %) · t -3.5 · 114 | -2.43 $ · 12 % (nec. 42 %) · t -9.7 · 177 | -0.93 $ · 17 % (nec. 32 %) · t -6.3 · 453 | -1.01 $ · 22 % (nec. 51 %) · t -3.2 · 27 | -3.36 $ · 9 % (nec. 79 %) · t -12.7 · 70 | -2.81 $ · 8 % (nec. 52 %) · t -16.9 · 285 | -0.55 $ · 10 % (nec. 36 %) · t -1.9 · 21 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
