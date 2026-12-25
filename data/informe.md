# Prueba en papel del radar

Actualizado: 2026-12-25 02:35 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1638** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1638 | 12.1 % | 70 % | 13.9 % | -5760.22 $ | -5810.25 $ | -3.547 $ | -55.5 |
| Alertas de explosión | 1064 | 9.6 % | 72 % | 12.6 % | -4054.82 $ | -4085.78 $ | -3.840 $ | -53.4 |
| Momentum | 551 | 15.8 % | 66 % | 16.7 % | -1690.55 $ | -1709.28 $ | -3.102 $ | -25.1 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 113 | 18.6 % | 51 % | 21.2 % | -232.29 $ | -242.16 $ | -2.143 $ | -6.3 |
| Sin filtro ENTRAR YA | 1525 | 11.7 % | 72 % | 13.4 % | -5527.93 $ | -5568.10 $ | -3.651 $ | -57.8 |
| Anti-scam (todas) | 616 | 15.6 % | 60 % | 15.3 % | -1583.47 $ | -1624.10 $ | -2.637 $ | -22.9 |
| **Anti-scam desde 17/12 17:00** | 597 | 15.2 % | 60 % | 15.2 % | -1561.28 $ | -1601.04 $ | -2.682 $ | -23.2 |
| Rechazadas por anti-scam | 1022 | 10.1 % | 77 % | 13.1 % | -4176.75 $ | -4186.15 $ | -4.096 $ | -58.4 |
| **Anti-scam v2 desde 17/12 18:50** | 419 | 15.3 % | 60 % | 14.6 % | -1057.58 $ | -1085.03 $ | -2.590 $ | -18.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 1159 | 11.0 % | 74 % | 14.0 % | -4538.97 $ | -4559.46 $ | -3.934 $ | -56.4 |

Cierres: liquidez desaparecida (rug): 1128, stop -30 %: 376, TP hecho; resto al stop: 69, cierre a las 24h: 65

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 195 | 13.8 % | 70 % | -605.91 $ | -620.15 $ | -3.180 $ | -17.3 |
| Azar + anti-scam v1 · plan | 175 | 15.4 % | 69 % | -513.91 $ | -527.45 $ | -3.014 $ | -15.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 747 | 19.0 % | 64 % | -1997.83 $ | -2022.30 $ | -2.707 $ | -22.4 |
| 20 holders + anti-scam v2 · plan | 306 | 16.7 % | 49 % | -619.49 $ | -638.38 $ | -2.086 $ | -10.8 |
| Control sin filtro · plan | 487 | 0.6 % | 31 % | -1971.86 $ | -1998.83 $ | -4.104 $ | -38.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 14 · confluencia 104

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 130 | 23.8 % | 38 % | -92.47 $ | -103.22 $ | -0.794 $ | -2.8 |
| Copia top semanal · espejo | 126 | 22.2 % | 38 % | -98.36 $ | -108.42 $ | -0.860 $ | -2.9 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 6 | 16.7 % | 30 % | -2.26 $ | -2.84 $ | -0.473 $ | -0.6 |
| Copia resto del top · espejo | 120 | 22.5 % | 39 % | -96.10 $ | -105.58 $ | -0.880 $ | -2.8 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 114 | 22.8 % | 38 % | -89.37 $ | -98.25 $ | -0.862 $ | -3.3 |
| Copia anti-scam v2 · espejo | 109 | 21.1 % | 42 % | -100.24 $ | -108.48 $ | -0.995 $ | -3.8 |
| Confluencia anti-scam v2 · plan | 2083 | 15.7 % | 32 % | -2728.84 $ | -2887.78 $ | -1.386 $ | -14.9 |
| Confluencia (3+ top) · plan | 2459 | 15.1 % | 11 % | +2416.18 $ | +2156.59 $ | +0.877 $ | +0.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 11. Con backtest positivo (copia a 60 s, 7 días): Crypton_on_x (+7 %), StereoxxxX (+1 %)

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
| plan actual (−30 %, mitad a 2x) | -3.24 $ · 7 % (nec. 67 %) · t -43.2 · 1051 | -1.75 $ · 18 % (nec. 58 %) · t -12.6 · 314 | -2.58 $ · 9 % (nec. 56 %) · t -17.9 · 357 | -0.98 $ · 17 % (nec. 36 %) · t -12.9 · 1357 | -1.05 $ · 19 % (nec. 45 %) · t -5.5 · 99 | -2.93 $ · 12 % (nec. 71 %) · t -14.8 · 153 | -2.52 $ · 9 % (nec. 63 %) · t -24.3 · 587 | -0.44 $ · 8 % (nec. 36 %) · t -3.4 · 49 |
| todo a +20 %, stop −30 % | -1.21 $ · 60 % (nec. 87 %) · t -15.9 · 1051 | -0.81 $ · 56 % (nec. 82 %) · t -8.0 · 314 | -0.92 $ · 62 % (nec. 85 %) · t -7.8 · 357 | -0.79 $ · 46 % (nec. 77 %) · t -20.3 · 1357 | -0.79 $ · 44 % (nec. 77 %) · t -6.1 · 99 | -0.95 $ · 65 % (nec. 87 %) · t -5.2 · 153 | -1.58 $ · 44 % (nec. 85 %) · t -15.6 · 587 | -0.42 $ · 12 % (nec. 53 %) · t -3.7 · 49 |
| todo a +30 %, stop −20 % | -1.46 $ · 46 % (nec. 77 %) · t -17.3 · 1051 | -0.86 $ · 40 % (nec. 67 %) · t -7.9 · 314 | -0.97 $ · 50 % (nec. 74 %) · t -7.4 · 357 | -0.78 $ · 29 % (nec. 60 %) · t -20.7 · 1357 | -0.75 $ · 27 % (nec. 58 %) · t -6.4 · 99 | -1.02 $ · 54 % (nec. 77 %) · t -5.0 · 153 | -1.53 $ · 38 % (nec. 75 %) · t -14.3 · 587 | -0.43 $ · 10 % (nec. 46 %) · t -3.6 · 49 |
| todo a +50 %, stop −30 % | -1.93 $ · 36 % (nec. 67 %) · t -19.6 · 1051 | -0.92 $ · 37 % (nec. 57 %) · t -6.6 · 314 | -1.24 $ · 42 % (nec. 64 %) · t -7.6 · 357 | -0.87 $ · 27 % (nec. 50 %) · t -17.3 · 1357 | -0.80 $ · 29 % (nec. 52 %) · t -4.6 · 99 | -1.45 $ · 42 % (nec. 68 %) · t -5.9 · 153 | -1.68 $ · 33 % (nec. 64 %) · t -13.6 · 587 | -0.39 $ · 10 % (nec. 32 %) · t -2.8 · 49 |
| mitad a +30 %, resto a 2x o a 0 % | -1.98 $ · 30 % (nec. 69 %) · t -23.3 · 1051 | -1.04 $ · 42 % (nec. 71 %) · t -8.4 · 314 | -1.31 $ · 38 % (nec. 65 %) · t -9.0 · 357 | -0.84 $ · 36 % (nec. 66 %) · t -18.1 · 1357 | -0.83 $ · 37 % (nec. 68 %) · t -5.4 · 99 | -1.76 $ · 32 % (nec. 72 %) · t -8.7 · 153 | -1.59 $ · 31 % (nec. 62 %) · t -13.2 · 587 | -0.40 $ · 10 % (nec. 33 %) · t -2.8 · 49 |
| salir a los 30 min (stop −30 %) | -3.73 $ · 6 % (nec. 57 %) · t -46.7 · 1051 | -1.72 $ · 15 % (nec. 44 %) · t -9.3 · 314 | -3.28 $ · 8 % (nec. 50 %) · t -19.7 · 357 | -0.73 $ · 17 % (nec. 30 %) · t -7.5 · 1357 | -0.55 $ · 26 % (nec. 45 %) · t -2.9 · 99 | -3.22 $ · 10 % (nec. 83 %) · t -16.8 · 153 | -3.38 $ · 6 % (nec. 74 %) · t -35.6 · 587 | -0.46 $ · 0 % · t -4.5 · 49 |
| mitad a 2x, resto trailing 40 % | -2.99 $ · 10 % (nec. 50 %) · t -32.6 · 1051 | -1.37 $ · 19 % (nec. 41 %) · t -8.2 · 314 | -2.26 $ · 13 % (nec. 44 %) · t -13.5 · 357 | -0.89 $ · 17 % (nec. 33 %) · t -12.2 · 1357 | -0.93 $ · 20 % (nec. 41 %) · t -4.6 · 99 | -2.88 $ · 12 % (nec. 65 %) · t -13.9 · 153 | -2.37 $ · 10 % (nec. 51 %) · t -20.4 · 587 | -0.41 $ · 8 % (nec. 29 %) · t -2.9 · 49 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
