# Prueba en papel del radar

Actualizado: 2026-12-24 11:47 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1492** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1492 | 12.1 % | 71 % | 13.7 % | -5272.70 $ | -5317.82 $ | -3.564 $ | -54.2 |
| Alertas de explosión | 966 | 9.4 % | 73 % | 12.3 % | -3704.39 $ | -3731.73 $ | -3.863 $ | -52.8 |
| Momentum | 508 | 16.3 % | 67 % | 16.9 % | -1550.07 $ | -1567.52 $ | -3.086 $ | -23.9 |
| Smart money | 18 | 38.9 % | 76 % | 0.0 % | -18.24 $ | -18.58 $ | -1.032 $ | -2.6 |
| Filtro ENTRAR YA | 94 | 18.1 % | 50 % | 19.1 % | -198.10 $ | -206.37 $ | -2.195 $ | -5.7 |
| Sin filtro ENTRAR YA | 1398 | 11.7 % | 74 % | 13.4 % | -5074.59 $ | -5111.45 $ | -3.656 $ | -56.6 |
| Anti-scam (todas) | 562 | 15.7 % | 60 % | 14.8 % | -1450.34 $ | -1487.15 $ | -2.646 $ | -22.0 |
| **Anti-scam desde 17/12 17:00** | 543 | 15.3 % | 61 % | 14.7 % | -1428.14 $ | -1464.08 $ | -2.696 $ | -22.2 |
| Rechazadas por anti-scam | 930 | 10.0 % | 80 % | 13.1 % | -3822.35 $ | -3830.68 $ | -4.119 $ | -58.4 |
| **Anti-scam v2 desde 17/12 18:50** | 381 | 15.5 % | 60 % | 13.9 % | -967.89 $ | -992.89 $ | -2.606 $ | -17.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 1051 | 10.8 % | 77 % | 14.0 % | -4141.13 $ | -4159.18 $ | -3.957 $ | -56.1 |

Cierres: liquidez desaparecida (rug): 1025, stop -30 %: 346, TP hecho; resto al stop: 62, cierre a las 24h: 59

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 174 | 13.8 % | 68 % | -538.76 $ | -551.54 $ | -3.170 $ | -16.1 |
| Azar + anti-scam v1 · plan | 157 | 15.3 % | 68 % | -457.09 $ | -469.38 $ | -2.990 $ | -14.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 699 | 18.9 % | 64 % | -1895.37 $ | -1917.75 $ | -2.744 $ | -21.9 |
| 20 holders + anti-scam v2 · plan | 286 | 16.8 % | 50 % | -596.03 $ | -613.28 $ | -2.144 $ | -10.8 |
| Control sin filtro · plan | 428 | 0.7 % | 31 % | -1706.29 $ | -1730.50 $ | -4.043 $ | -34.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 162

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 120 | 24.2 % | 37 % | -80.85 $ | -90.94 $ | -0.758 $ | -2.5 |
| Copia top semanal · espejo | 116 | 21.6 % | 39 % | -98.05 $ | -107.60 $ | -0.928 $ | -3.0 |
| Copia backtest+ · plan | 5 | 0.0 % | – | -6.31 $ | -6.87 $ | -1.373 $ | -2.6 |
| Copia backtest+ · espejo | 4 | 0.0 % | – | -1.45 $ | -1.94 $ | -0.485 $ | -3.1 |
| Copia resto del top · espejo | 112 | 22.3 % | 40 % | -96.60 $ | -105.66 $ | -0.943 $ | -3.0 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 104 | 23.1 % | 38 % | -77.75 $ | -85.96 $ | -0.827 $ | -2.9 |
| Copia anti-scam v2 · espejo | 102 | 20.6 % | 42 % | -97.35 $ | -105.24 $ | -1.032 $ | -3.7 |
| Confluencia anti-scam v2 · plan | 1885 | 15.2 % | 33 % | -2576.26 $ | -2719.43 $ | -1.443 $ | -14.9 |
| Confluencia (3+ top) · plan | 2215 | 14.8 % | 33 % | -3190.70 $ | -3357.29 $ | -1.516 $ | -17.2 |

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
| plan actual (−30 %, mitad a 2x) | -3.30 $ · 7 % (nec. 68 %) · t -41.4 · 911 | -1.78 $ · 17 % (nec. 58 %) · t -11.5 · 263 | -2.62 $ · 8 % (nec. 56 %) · t -17.0 · 309 | -0.97 $ · 17 % (nec. 36 %) · t -11.8 · 1115 | -1.02 $ · 19 % (nec. 44 %) · t -4.9 · 89 | -2.99 $ · 12 % (nec. 70 %) · t -14.1 · 134 | -2.55 $ · 9 % (nec. 64 %) · t -23.8 · 545 | -0.45 $ · 9 % (nec. 37 %) · t -3.3 · 47 |
| todo a +20 %, stop −30 % | -1.25 $ · 60 % (nec. 87 %) · t -15.1 · 911 | -0.82 $ · 56 % (nec. 82 %) · t -7.3 · 263 | -0.83 $ · 65 % (nec. 85 %) · t -6.6 · 309 | -0.76 $ · 47 % (nec. 77 %) · t -17.6 · 1115 | -0.72 $ · 47 % (nec. 77 %) · t -5.3 · 89 | -0.99 $ · 65 % (nec. 88 %) · t -5.0 · 134 | -1.57 $ · 45 % (nec. 85 %) · t -14.9 · 545 | -0.43 $ · 13 % (nec. 53 %) · t -3.6 · 47 |
| todo a +30 %, stop −20 % | -1.49 $ · 47 % (nec. 78 %) · t -16.3 · 911 | -0.88 $ · 41 % (nec. 68 %) · t -7.2 · 263 | -0.92 $ · 52 % (nec. 74 %) · t -6.6 · 309 | -0.76 $ · 30 % (nec. 60 %) · t -18.2 · 1115 | -0.70 $ · 29 % (nec. 58 %) · t -5.6 · 89 | -1.10 $ · 52 % (nec. 77 %) · t -5.0 · 134 | -1.51 $ · 39 % (nec. 75 %) · t -13.6 · 545 | -0.44 $ · 11 % (nec. 46 %) · t -3.5 · 47 |
| todo a +50 %, stop −30 % | -1.96 $ · 36 % (nec. 67 %) · t -18.5 · 911 | -0.99 $ · 36 % (nec. 57 %) · t -6.4 · 263 | -1.19 $ · 43 % (nec. 64 %) · t -6.8 · 309 | -0.83 $ · 28 % (nec. 50 %) · t -14.7 · 1115 | -0.76 $ · 30 % (nec. 52 %) · t -4.2 · 89 | -1.47 $ · 42 % (nec. 68 %) · t -5.6 · 134 | -1.68 $ · 33 % (nec. 65 %) · t -13.1 · 545 | -0.39 $ · 11 % (nec. 32 %) · t -2.7 · 47 |
| mitad a +30 %, resto a 2x o a 0 % | -2.02 $ · 30 % (nec. 69 %) · t -22.0 · 911 | -1.09 $ · 41 % (nec. 72 %) · t -8.0 · 263 | -1.26 $ · 39 % (nec. 65 %) · t -8.0 · 309 | -0.82 $ · 38 % (nec. 66 %) · t -15.8 · 1115 | -0.79 $ · 39 % (nec. 69 %) · t -4.8 · 89 | -1.84 $ · 31 % (nec. 73 %) · t -8.5 · 134 | -1.60 $ · 31 % (nec. 63 %) · t -12.9 · 545 | -0.40 $ · 11 % (nec. 34 %) · t -2.7 · 47 |
| salir a los 30 min (stop −30 %) | -3.82 $ · 5 % (nec. 57 %) · t -45.0 · 911 | -1.71 $ · 14 % (nec. 43 %) · t -8.2 · 263 | -3.37 $ · 6 % (nec. 49 %) · t -18.7 · 309 | -0.75 $ · 17 % (nec. 31 %) · t -6.9 · 1115 | -0.63 $ · 27 % (nec. 51 %) · t -3.6 · 89 | -3.27 $ · 10 % (nec. 82 %) · t -16.1 · 134 | -3.41 $ · 6 % (nec. 74 %) · t -34.7 · 545 | -0.47 $ · 0 % · t -4.4 · 47 |
| mitad a 2x, resto trailing 40 % | -3.04 $ · 10 % (nec. 50 %) · t -30.9 · 911 | -1.39 $ · 19 % (nec. 42 %) · t -7.6 · 263 | -2.31 $ · 12 % (nec. 44 %) · t -13.0 · 309 | -0.87 $ · 18 % (nec. 33 %) · t -10.5 · 1115 | -0.96 $ · 20 % (nec. 42 %) · t -4.6 · 89 | -2.96 $ · 12 % (nec. 67 %) · t -13.8 · 134 | -2.39 $ · 10 % (nec. 51 %) · t -19.7 · 545 | -0.41 $ · 9 % (nec. 30 %) · t -2.8 · 47 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
