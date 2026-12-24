# Prueba en papel del radar

Actualizado: 2026-12-24 18:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1556** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1556 | 12.1 % | 71 % | 13.9 % | -5497.50 $ | -5543.82 $ | -3.563 $ | -55.2 |
| Alertas de explosión | 1008 | 9.3 % | 74 % | 12.4 % | -3880.21 $ | -3908.35 $ | -3.877 $ | -54.5 |
| Momentum | 527 | 16.3 % | 67 % | 17.1 % | -1599.21 $ | -1617.04 $ | -3.068 $ | -24.1 |
| Smart money | 21 | 42.9 % | 74 % | 4.8 % | -18.09 $ | -18.43 $ | -0.878 $ | -2.4 |
| Filtro ENTRAR YA | 99 | 18.2 % | 52 % | 20.2 % | -209.55 $ | -218.20 $ | -2.204 $ | -6.0 |
| Sin filtro ENTRAR YA | 1457 | 11.7 % | 73 % | 13.5 % | -5287.96 $ | -5325.62 $ | -3.655 $ | -57.6 |
| Anti-scam (todas) | 578 | 15.7 % | 61 % | 15.1 % | -1490.73 $ | -1528.44 $ | -2.644 $ | -22.4 |
| **Anti-scam desde 17/12 17:00** | 559 | 15.4 % | 61 % | 15.0 % | -1468.53 $ | -1505.37 $ | -2.693 $ | -22.7 |
| Rechazadas por anti-scam | 978 | 10.0 % | 79 % | 13.2 % | -4006.77 $ | -4015.38 $ | -4.106 $ | -58.8 |
| **Anti-scam v2 desde 17/12 18:50** | 395 | 15.7 % | 61 % | 14.4 % | -998.68 $ | -1024.50 $ | -2.594 $ | -18.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 1101 | 10.8 % | 76 % | 14.0 % | -4335.15 $ | -4353.56 $ | -3.954 $ | -56.9 |

Cierres: liquidez desaparecida (rug): 1075, stop -30 %: 356, TP hecho; resto al stop: 64, cierre a las 24h: 61

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 183 | 13.7 % | 69 % | -569.96 $ | -583.31 $ | -3.187 $ | -16.8 |
| Azar + anti-scam v1 · plan | 165 | 15.2 % | 69 % | -483.19 $ | -496.04 $ | -3.006 $ | -14.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 720 | 18.6 % | 64 % | -1946.96 $ | -1970.40 $ | -2.737 $ | -22.2 |
| 20 holders + anti-scam v2 · plan | 296 | 16.6 % | 49 % | -604.07 $ | -622.24 $ | -2.102 $ | -10.7 |
| Control sin filtro · plan | 453 | 0.7 % | 31 % | -1809.54 $ | -1834.92 $ | -4.051 $ | -36.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 153

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 126 | 23.8 % | 38 % | -88.86 $ | -99.25 $ | -0.788 $ | -2.7 |
| Copia top semanal · espejo | 119 | 21.0 % | 39 % | -101.48 $ | -111.24 $ | -0.935 $ | -3.1 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 4 | 0.0 % | – | -1.45 $ | -1.94 $ | -0.485 $ | -3.1 |
| Copia resto del top · espejo | 115 | 21.7 % | 40 % | -100.03 $ | -109.30 $ | -0.950 $ | -3.1 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 110 | 22.7 % | 38 % | -85.77 $ | -94.27 $ | -0.857 $ | -3.2 |
| Copia anti-scam v2 · espejo | 105 | 20.0 % | 41 % | -100.78 $ | -108.88 $ | -1.037 $ | -3.8 |
| Confluencia anti-scam v2 · plan | 1952 | 15.3 % | 33 % | -2652.75 $ | -2800.10 $ | -1.434 $ | -15.2 |
| Confluencia (3+ top) · plan | 2302 | 14.9 % | 33 % | -3308.42 $ | -3480.60 $ | -1.512 $ | -17.6 |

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
| plan actual (−30 %, mitad a 2x) | -3.28 $ · 7 % (nec. 68 %) · t -42.6 · 975 | -1.77 $ · 18 % (nec. 59 %) · t -12.0 · 280 | -2.57 $ · 9 % (nec. 56 %) · t -17.1 · 329 | -0.98 $ · 18 % (nec. 36 %) · t -12.3 · 1184 | -1.03 $ · 19 % (nec. 44 %) · t -5.0 · 90 | -2.99 $ · 11 % (nec. 70 %) · t -14.7 · 141 | -2.52 $ · 9 % (nec. 63 %) · t -23.7 · 563 | -0.44 $ · 8 % (nec. 36 %) · t -3.4 · 49 |
| todo a +20 %, stop −30 % | -1.24 $ · 60 % (nec. 87 %) · t -15.5 · 975 | -0.83 $ · 56 % (nec. 82 %) · t -7.7 · 280 | -0.87 $ · 64 % (nec. 85 %) · t -7.1 · 329 | -0.76 $ · 47 % (nec. 77 %) · t -18.2 · 1184 | -0.73 $ · 47 % (nec. 77 %) · t -5.4 · 90 | -0.96 $ · 66 % (nec. 88 %) · t -5.0 · 141 | -1.58 $ · 44 % (nec. 85 %) · t -15.2 · 563 | -0.42 $ · 12 % (nec. 53 %) · t -3.7 · 49 |
| todo a +30 %, stop −20 % | -1.50 $ · 46 % (nec. 77 %) · t -17.0 · 975 | -0.89 $ · 40 % (nec. 68 %) · t -7.6 · 280 | -0.96 $ · 51 % (nec. 74 %) · t -7.0 · 329 | -0.76 $ · 30 % (nec. 60 %) · t -18.8 · 1184 | -0.71 $ · 29 % (nec. 58 %) · t -5.7 · 90 | -1.06 $ · 53 % (nec. 77 %) · t -5.0 · 141 | -1.51 $ · 38 % (nec. 75 %) · t -13.8 · 563 | -0.43 $ · 10 % (nec. 46 %) · t -3.6 · 49 |
| todo a +50 %, stop −30 % | -1.93 $ · 36 % (nec. 67 %) · t -18.8 · 975 | -0.96 $ · 36 % (nec. 57 %) · t -6.5 · 280 | -1.20 $ · 43 % (nec. 64 %) · t -7.0 · 329 | -0.83 $ · 28 % (nec. 50 %) · t -15.2 · 1184 | -0.77 $ · 30 % (nec. 52 %) · t -4.3 · 90 | -1.51 $ · 41 % (nec. 68 %) · t -5.9 · 141 | -1.67 $ · 33 % (nec. 65 %) · t -13.2 · 563 | -0.39 $ · 10 % (nec. 32 %) · t -2.8 · 49 |
| mitad a +30 %, resto a 2x o a 0 % | -2.02 $ · 30 % (nec. 69 %) · t -22.8 · 975 | -1.08 $ · 41 % (nec. 71 %) · t -8.2 · 280 | -1.26 $ · 39 % (nec. 65 %) · t -8.2 · 329 | -0.81 $ · 38 % (nec. 65 %) · t -16.2 · 1184 | -0.80 $ · 39 % (nec. 69 %) · t -5.0 · 90 | -1.80 $ · 32 % (nec. 73 %) · t -8.5 · 141 | -1.59 $ · 31 % (nec. 62 %) · t -13.0 · 563 | -0.40 $ · 10 % (nec. 33 %) · t -2.8 · 49 |
| salir a los 30 min (stop −30 %) | -3.80 $ · 6 % (nec. 57 %) · t -46.4 · 975 | -1.69 $ · 15 % (nec. 43 %) · t -8.5 · 280 | -3.32 $ · 7 % (nec. 49 %) · t -19.0 · 329 | -0.73 $ · 17 % (nec. 31 %) · t -7.0 · 1184 | -0.63 $ · 27 % (nec. 51 %) · t -3.6 · 90 | -3.25 $ · 11 % (nec. 83 %) · t -16.2 · 141 | -3.39 $ · 6 % (nec. 74 %) · t -34.9 · 563 | -0.46 $ · 0 % · t -4.5 · 49 |
| mitad a 2x, resto trailing 40 % | -3.03 $ · 10 % (nec. 50 %) · t -31.9 · 975 | -1.37 $ · 19 % (nec. 41 %) · t -7.8 · 280 | -2.24 $ · 13 % (nec. 44 %) · t -12.8 · 329 | -0.87 $ · 18 % (nec. 33 %) · t -10.9 · 1184 | -0.97 $ · 20 % (nec. 42 %) · t -4.7 · 90 | -2.96 $ · 11 % (nec. 66 %) · t -14.3 · 141 | -2.37 $ · 10 % (nec. 51 %) · t -19.8 · 563 | -0.41 $ · 8 % (nec. 29 %) · t -2.9 · 49 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
