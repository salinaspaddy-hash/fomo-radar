# Prueba en papel del radar

Actualizado: 2026-12-24 15:32 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1530** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1530 | 12.1 % | 71 % | 13.8 % | -5414.09 $ | -5459.52 $ | -3.568 $ | -54.8 |
| Alertas de explosión | 991 | 9.4 % | 74 % | 12.3 % | -3812.39 $ | -3839.85 $ | -3.875 $ | -53.9 |
| Momentum | 521 | 16.3 % | 66 % | 17.1 % | -1583.46 $ | -1601.09 $ | -3.073 $ | -23.9 |
| Smart money | 18 | 38.9 % | 76 % | 0.0 % | -18.24 $ | -18.58 $ | -1.032 $ | -2.6 |
| Filtro ENTRAR YA | 95 | 17.9 % | 50 % | 18.9 % | -203.20 $ | -211.53 $ | -2.227 $ | -5.8 |
| Sin filtro ENTRAR YA | 1435 | 11.7 % | 73 % | 13.4 % | -5210.89 $ | -5247.99 $ | -3.657 $ | -57.1 |
| Anti-scam (todas) | 567 | 15.5 % | 60 % | 14.6 % | -1468.70 $ | -1505.74 $ | -2.656 $ | -22.2 |
| **Anti-scam desde 17/12 17:00** | 548 | 15.1 % | 61 % | 14.6 % | -1446.50 $ | -1482.67 $ | -2.706 $ | -22.5 |
| Rechazadas por anti-scam | 963 | 10.1 % | 79 % | 13.3 % | -3945.40 $ | -3953.78 $ | -4.106 $ | -58.3 |
| **Anti-scam v2 desde 17/12 18:50** | 384 | 15.4 % | 60 % | 13.8 % | -976.64 $ | -1001.81 $ | -2.609 $ | -17.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 1086 | 10.9 % | 76 % | 14.1 % | -4273.77 $ | -4291.96 $ | -3.952 $ | -56.4 |

Cierres: liquidez desaparecida (rug): 1058, stop -30 %: 350, TP hecho; resto al stop: 62, cierre a las 24h: 60

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 177 | 13.6 % | 68 % | -551.73 $ | -564.67 $ | -3.190 $ | -16.4 |
| Azar + anti-scam v1 · plan | 159 | 15.1 % | 68 % | -464.96 $ | -477.40 $ | -3.003 $ | -14.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 709 | 18.6 % | 64 % | -1924.69 $ | -1947.44 $ | -2.747 $ | -22.1 |
| 20 holders + anti-scam v2 · plan | 291 | 16.5 % | 50 % | -606.80 $ | -624.42 $ | -2.146 $ | -10.9 |
| Control sin filtro · plan | 444 | 0.7 % | 31 % | -1773.35 $ | -1798.43 $ | -4.051 $ | -35.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 164

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 123 | 23.6 % | 37 % | -87.73 $ | -98.01 $ | -0.797 $ | -2.7 |
| Copia top semanal · espejo | 118 | 21.2 % | 39 % | -101.10 $ | -110.86 $ | -0.940 $ | -3.1 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 4 | 0.0 % | – | -1.45 $ | -1.94 $ | -0.485 $ | -3.1 |
| Copia resto del top · espejo | 114 | 21.9 % | 40 % | -99.65 $ | -108.92 $ | -0.955 $ | -3.1 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 107 | 22.4 % | 38 % | -84.63 $ | -93.03 $ | -0.869 $ | -3.1 |
| Copia anti-scam v2 · espejo | 104 | 20.2 % | 41 % | -100.40 $ | -108.51 $ | -1.043 $ | -3.8 |
| Confluencia anti-scam v2 · plan | 1918 | 15.3 % | 33 % | -2611.80 $ | -2757.22 $ | -1.438 $ | -15.1 |
| Confluencia (3+ top) · plan | 2258 | 14.8 % | 33 % | -3250.02 $ | -3419.41 $ | -1.514 $ | -17.4 |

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
| plan actual (−30 %, mitad a 2x) | -3.30 $ · 7 % (nec. 67 %) · t -42.4 · 952 | -1.79 $ · 17 % (nec. 59 %) · t -11.8 · 270 | -2.59 $ · 8 % (nec. 55 %) · t -17.1 · 324 | -0.96 $ · 18 % (nec. 36 %) · t -11.7 · 1138 | -1.03 $ · 19 % (nec. 44 %) · t -5.0 · 90 | -3.00 $ · 12 % (nec. 70 %) · t -14.3 · 136 | -2.54 $ · 9 % (nec. 64 %) · t -23.9 · 551 | -0.45 $ · 8 % (nec. 37 %) · t -3.4 · 48 |
| todo a +20 %, stop −30 % | -1.26 $ · 60 % (nec. 87 %) · t -15.5 · 952 | -0.84 $ · 56 % (nec. 82 %) · t -7.6 · 270 | -0.88 $ · 64 % (nec. 85 %) · t -7.1 · 324 | -0.75 $ · 47 % (nec. 77 %) · t -17.7 · 1138 | -0.73 $ · 47 % (nec. 77 %) · t -5.4 · 90 | -1.01 $ · 65 % (nec. 88 %) · t -5.1 · 136 | -1.57 $ · 45 % (nec. 85 %) · t -15.0 · 551 | -0.43 $ · 12 % (nec. 53 %) · t -3.6 · 48 |
| todo a +30 %, stop −20 % | -1.51 $ · 47 % (nec. 78 %) · t -16.9 · 952 | -0.90 $ · 40 % (nec. 68 %) · t -7.5 · 270 | -0.95 $ · 51 % (nec. 74 %) · t -6.9 · 324 | -0.75 $ · 30 % (nec. 60 %) · t -18.3 · 1138 | -0.71 $ · 29 % (nec. 58 %) · t -5.7 · 90 | -1.12 $ · 52 % (nec. 78 %) · t -5.1 · 136 | -1.51 $ · 38 % (nec. 75 %) · t -13.6 · 551 | -0.44 $ · 10 % (nec. 46 %) · t -3.6 · 48 |
| todo a +50 %, stop −30 % | -1.97 $ · 36 % (nec. 67 %) · t -18.9 · 952 | -1.00 $ · 36 % (nec. 57 %) · t -6.6 · 270 | -1.20 $ · 43 % (nec. 64 %) · t -7.0 · 324 | -0.82 $ · 28 % (nec. 50 %) · t -14.7 · 1138 | -0.77 $ · 30 % (nec. 52 %) · t -4.3 · 90 | -1.50 $ · 41 % (nec. 68 %) · t -5.8 · 136 | -1.67 $ · 33 % (nec. 65 %) · t -13.1 · 551 | -0.39 $ · 10 % (nec. 32 %) · t -2.7 · 48 |
| mitad a +30 %, resto a 2x o a 0 % | -2.04 $ · 29 % (nec. 69 %) · t -22.7 · 952 | -1.11 $ · 41 % (nec. 72 %) · t -8.2 · 270 | -1.27 $ · 39 % (nec. 65 %) · t -8.2 · 324 | -0.81 $ · 38 % (nec. 66 %) · t -15.8 · 1138 | -0.80 $ · 39 % (nec. 69 %) · t -5.0 · 90 | -1.85 $ · 32 % (nec. 73 %) · t -8.6 · 136 | -1.59 $ · 31 % (nec. 62 %) · t -12.9 · 551 | -0.40 $ · 10 % (nec. 34 %) · t -2.7 · 48 |
| salir a los 30 min (stop −30 %) | -3.83 $ · 5 % (nec. 57 %) · t -46.3 · 952 | -1.70 $ · 14 % (nec. 43 %) · t -8.3 · 270 | -3.34 $ · 7 % (nec. 49 %) · t -19.0 · 324 | -0.74 $ · 17 % (nec. 31 %) · t -6.9 · 1138 | -0.63 $ · 27 % (nec. 51 %) · t -3.6 · 90 | -3.26 $ · 10 % (nec. 82 %) · t -16.1 · 136 | -3.41 $ · 6 % (nec. 74 %) · t -34.9 · 551 | -0.47 $ · 0 % · t -4.5 · 48 |
| mitad a 2x, resto trailing 40 % | -3.05 $ · 10 % (nec. 50 %) · t -31.7 · 952 | -1.40 $ · 19 % (nec. 42 %) · t -7.7 · 270 | -2.27 $ · 13 % (nec. 44 %) · t -12.9 · 324 | -0.86 $ · 18 % (nec. 33 %) · t -10.5 · 1138 | -0.97 $ · 20 % (nec. 42 %) · t -4.7 · 90 | -2.97 $ · 12 % (nec. 67 %) · t -14.0 · 136 | -2.38 $ · 10 % (nec. 51 %) · t -19.7 · 551 | -0.41 $ · 8 % (nec. 29 %) · t -2.8 · 48 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
