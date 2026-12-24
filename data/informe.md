# Prueba en papel del radar

Actualizado: 2026-12-24 18:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1560** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1560 | 12.1 % | 71 % | 13.8 % | -5514.82 $ | -5561.26 $ | -3.565 $ | -55.4 |
| Alertas de explosión | 1010 | 9.3 % | 74 % | 12.4 % | -3887.32 $ | -3915.52 $ | -3.877 $ | -54.5 |
| Momentum | 529 | 16.3 % | 67 % | 17.0 % | -1609.41 $ | -1627.30 $ | -3.076 $ | -24.2 |
| Smart money | 21 | 42.9 % | 74 % | 4.8 % | -18.09 $ | -18.43 $ | -0.878 $ | -2.4 |
| Filtro ENTRAR YA | 99 | 18.2 % | 52 % | 20.2 % | -209.55 $ | -218.20 $ | -2.204 $ | -6.0 |
| Sin filtro ENTRAR YA | 1461 | 11.7 % | 73 % | 13.4 % | -5305.27 $ | -5343.06 $ | -3.657 $ | -57.7 |
| Anti-scam (todas) | 581 | 15.7 % | 61 % | 15.0 % | -1502.94 $ | -1540.77 $ | -2.652 $ | -22.6 |
| **Anti-scam desde 17/12 17:00** | 562 | 15.3 % | 61 % | 14.9 % | -1480.75 $ | -1517.71 $ | -2.701 $ | -22.9 |
| Rechazadas por anti-scam | 979 | 10.0 % | 79 % | 13.2 % | -4011.87 $ | -4020.48 $ | -4.107 $ | -58.9 |
| **Anti-scam v2 desde 17/12 18:50** | 398 | 15.6 % | 61 % | 14.3 % | -1010.89 $ | -1036.84 $ | -2.605 $ | -18.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 1102 | 10.8 % | 76 % | 14.0 % | -4340.25 $ | -4358.66 $ | -3.955 $ | -56.9 |

Cierres: liquidez desaparecida (rug): 1078, stop -30 %: 357, TP hecho; resto al stop: 64, cierre a las 24h: 61

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 184 | 14.1 % | 69 % | -567.98 $ | -581.48 $ | -3.160 $ | -16.6 |
| Azar + anti-scam v1 · plan | 166 | 15.7 % | 69 % | -481.21 $ | -494.21 $ | -2.977 $ | -14.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 720 | 18.6 % | 64 % | -1946.96 $ | -1970.40 $ | -2.737 $ | -22.2 |
| 20 holders + anti-scam v2 · plan | 296 | 16.6 % | 49 % | -604.07 $ | -622.24 $ | -2.102 $ | -10.7 |
| Control sin filtro · plan | 453 | 0.7 % | 31 % | -1809.54 $ | -1834.92 $ | -4.051 $ | -36.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 153

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 127 | 24.4 % | 38 % | -86.93 $ | -97.47 $ | -0.767 $ | -2.6 |
| Copia top semanal · espejo | 119 | 21.0 % | 39 % | -101.48 $ | -111.24 $ | -0.935 $ | -3.1 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 4 | 0.0 % | – | -1.45 $ | -1.94 $ | -0.485 $ | -3.1 |
| Copia resto del top · espejo | 115 | 21.7 % | 40 % | -100.03 $ | -109.30 $ | -0.950 $ | -3.1 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 111 | 23.4 % | 38 % | -83.83 $ | -92.49 $ | -0.833 $ | -3.1 |
| Copia anti-scam v2 · espejo | 105 | 20.0 % | 41 % | -100.78 $ | -108.88 $ | -1.037 $ | -3.8 |
| Confluencia anti-scam v2 · plan | 1955 | 15.3 % | 33 % | -2657.40 $ | -2805.01 $ | -1.435 $ | -15.2 |
| Confluencia (3+ top) · plan | 2307 | 14.9 % | 33 % | -3315.20 $ | -3487.76 $ | -1.512 $ | -17.6 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 15. Con backtest positivo (copia a 60 s, 7 días): Crypton_on_x (+5 %), Js2112 (+11 %), TermiApes (+10 %)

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
| plan actual (−30 %, mitad a 2x) | -3.29 $ · 7 % (nec. 68 %) · t -42.7 · 977 | -1.79 $ · 17 % (nec. 59 %) · t -12.1 · 281 | -2.58 $ · 9 % (nec. 56 %) · t -17.3 · 331 | -0.98 $ · 18 % (nec. 36 %) · t -12.4 · 1193 | -1.03 $ · 19 % (nec. 44 %) · t -5.0 · 90 | -2.96 $ · 12 % (nec. 70 %) · t -14.4 · 142 | -2.52 $ · 9 % (nec. 63 %) · t -23.7 · 564 | -0.44 $ · 8 % (nec. 36 %) · t -3.4 · 49 |
| todo a +20 %, stop −30 % | -1.24 $ · 60 % (nec. 87 %) · t -15.6 · 977 | -0.82 $ · 56 % (nec. 82 %) · t -7.6 · 281 | -0.88 $ · 63 % (nec. 85 %) · t -7.2 · 331 | -0.76 $ · 47 % (nec. 77 %) · t -18.3 · 1193 | -0.73 $ · 47 % (nec. 77 %) · t -5.4 · 90 | -0.95 $ · 66 % (nec. 88 %) · t -4.9 · 142 | -1.58 $ · 44 % (nec. 84 %) · t -15.2 · 564 | -0.42 $ · 12 % (nec. 53 %) · t -3.7 · 49 |
| todo a +30 %, stop −20 % | -1.51 $ · 46 % (nec. 77 %) · t -17.0 · 977 | -0.88 $ · 40 % (nec. 68 %) · t -7.6 · 281 | -0.96 $ · 51 % (nec. 74 %) · t -7.0 · 331 | -0.75 $ · 30 % (nec. 60 %) · t -18.8 · 1193 | -0.71 $ · 29 % (nec. 58 %) · t -5.7 · 90 | -1.04 $ · 54 % (nec. 77 %) · t -4.9 · 142 | -1.51 $ · 38 % (nec. 75 %) · t -13.8 · 564 | -0.43 $ · 10 % (nec. 46 %) · t -3.6 · 49 |
| todo a +50 %, stop −30 % | -1.93 $ · 36 % (nec. 67 %) · t -18.8 · 977 | -0.95 $ · 36 % (nec. 57 %) · t -6.4 · 281 | -1.20 $ · 43 % (nec. 64 %) · t -7.0 · 331 | -0.83 $ · 28 % (nec. 50 %) · t -15.3 · 1193 | -0.77 $ · 30 % (nec. 52 %) · t -4.3 · 90 | -1.48 $ · 42 % (nec. 68 %) · t -5.8 · 142 | -1.66 $ · 33 % (nec. 64 %) · t -13.2 · 564 | -0.39 $ · 10 % (nec. 32 %) · t -2.8 · 49 |
| mitad a +30 %, resto a 2x o a 0 % | -2.03 $ · 30 % (nec. 69 %) · t -22.9 · 977 | -1.08 $ · 41 % (nec. 71 %) · t -8.3 · 281 | -1.28 $ · 39 % (nec. 65 %) · t -8.3 · 331 | -0.81 $ · 38 % (nec. 66 %) · t -16.3 · 1193 | -0.80 $ · 39 % (nec. 69 %) · t -5.0 · 90 | -1.78 $ · 32 % (nec. 73 %) · t -8.4 · 142 | -1.59 $ · 31 % (nec. 62 %) · t -13.0 · 564 | -0.40 $ · 10 % (nec. 33 %) · t -2.8 · 49 |
| salir a los 30 min (stop −30 %) | -3.81 $ · 6 % (nec. 57 %) · t -46.6 · 977 | -1.71 $ · 15 % (nec. 43 %) · t -8.6 · 281 | -3.33 $ · 7 % (nec. 49 %) · t -19.2 · 331 | -0.74 $ · 17 % (nec. 31 %) · t -7.1 · 1193 | -0.63 $ · 27 % (nec. 51 %) · t -3.6 · 90 | -3.23 $ · 11 % (nec. 83 %) · t -16.2 · 142 | -3.38 $ · 6 % (nec. 74 %) · t -34.8 · 564 | -0.46 $ · 0 % · t -4.5 · 49 |
| mitad a 2x, resto trailing 40 % | -3.04 $ · 10 % (nec. 50 %) · t -32.0 · 977 | -1.39 $ · 19 % (nec. 41 %) · t -7.9 · 281 | -2.25 $ · 13 % (nec. 44 %) · t -12.9 · 331 | -0.87 $ · 18 % (nec. 33 %) · t -11.0 · 1193 | -0.97 $ · 20 % (nec. 42 %) · t -4.7 · 90 | -2.93 $ · 12 % (nec. 66 %) · t -14.0 · 142 | -2.36 $ · 10 % (nec. 51 %) · t -19.7 · 564 | -0.41 $ · 8 % (nec. 29 %) · t -2.9 · 49 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
