# Prueba en papel del radar

Actualizado: 2026-12-24 16:20 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1538** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1538 | 12.2 % | 71 % | 13.8 % | -5431.18 $ | -5476.95 $ | -3.561 $ | -54.8 |
| Alertas de explosión | 995 | 9.3 % | 74 % | 12.4 % | -3824.65 $ | -3852.34 $ | -3.872 $ | -53.9 |
| Momentum | 524 | 16.4 % | 67 % | 17.2 % | -1590.28 $ | -1608.01 $ | -3.069 $ | -24.0 |
| Smart money | 19 | 42.1 % | 72 % | 0.0 % | -16.26 $ | -16.60 $ | -0.874 $ | -2.2 |
| Filtro ENTRAR YA | 96 | 17.7 % | 50 % | 19.8 % | -203.25 $ | -211.71 $ | -2.205 $ | -5.8 |
| Sin filtro ENTRAR YA | 1442 | 11.8 % | 73 % | 13.5 % | -5227.93 $ | -5265.24 $ | -3.651 $ | -57.1 |
| Anti-scam (todas) | 570 | 15.6 % | 60 % | 14.9 % | -1470.46 $ | -1507.73 $ | -2.645 $ | -22.2 |
| **Anti-scam desde 17/12 17:00** | 551 | 15.2 % | 61 % | 14.9 % | -1448.26 $ | -1484.67 $ | -2.694 $ | -22.5 |
| Rechazadas por anti-scam | 968 | 10.1 % | 79 % | 13.2 % | -3960.73 $ | -3969.21 $ | -4.100 $ | -58.3 |
| **Anti-scam v2 desde 17/12 18:50** | 387 | 15.5 % | 60 % | 14.2 % | -978.40 $ | -1003.80 $ | -2.594 $ | -17.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 1091 | 10.9 % | 76 % | 14.0 % | -4289.10 $ | -4307.39 $ | -3.948 $ | -56.4 |

Cierres: liquidez desaparecida (rug): 1062, stop -30 %: 352, TP hecho; resto al stop: 63, cierre a las 24h: 61

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 179 | 13.4 % | 69 % | -561.93 $ | -574.99 $ | -3.212 $ | -16.7 |
| Azar + anti-scam v1 · plan | 161 | 14.9 % | 68 % | -475.16 $ | -487.72 $ | -3.029 $ | -14.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 711 | 18.7 % | 64 % | -1917.99 $ | -1941.08 $ | -2.730 $ | -21.9 |
| 20 holders + anti-scam v2 · plan | 293 | 16.7 % | 49 % | -600.09 $ | -618.05 $ | -2.109 $ | -10.7 |
| Control sin filtro · plan | 446 | 0.7 % | 31 % | -1778.65 $ | -1803.79 $ | -4.044 $ | -35.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 155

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
| Confluencia anti-scam v2 · plan | 1929 | 15.4 % | 33 % | -2615.13 $ | -2761.70 $ | -1.432 $ | -15.1 |
| Confluencia (3+ top) · plan | 2273 | 14.9 % | 34 % | -3264.28 $ | -3435.09 $ | -1.511 $ | -17.5 |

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
| plan actual (−30 %, mitad a 2x) | -3.29 $ · 7 % (nec. 67 %) · t -42.3 · 960 | -1.77 $ · 18 % (nec. 59 %) · t -11.7 · 273 | -2.57 $ · 9 % (nec. 56 %) · t -17.0 · 327 | -0.97 $ · 18 % (nec. 36 %) · t -12.0 · 1154 | -1.03 $ · 19 % (nec. 44 %) · t -5.0 · 90 | -3.02 $ · 12 % (nec. 70 %) · t -14.7 · 139 | -2.52 $ · 9 % (nec. 63 %) · t -23.4 · 555 | -0.45 $ · 8 % (nec. 37 %) · t -3.4 · 48 |
| todo a +20 %, stop −30 % | -1.25 $ · 60 % (nec. 87 %) · t -15.5 · 960 | -0.83 $ · 56 % (nec. 82 %) · t -7.5 · 273 | -0.87 $ · 64 % (nec. 85 %) · t -7.1 · 327 | -0.76 $ · 47 % (nec. 77 %) · t -18.0 · 1154 | -0.73 $ · 47 % (nec. 77 %) · t -5.4 · 90 | -0.98 $ · 65 % (nec. 88 %) · t -5.0 · 139 | -1.56 $ · 45 % (nec. 85 %) · t -15.0 · 555 | -0.43 $ · 12 % (nec. 53 %) · t -3.6 · 48 |
| todo a +30 %, stop −20 % | -1.51 $ · 47 % (nec. 78 %) · t -16.9 · 960 | -0.88 $ · 41 % (nec. 68 %) · t -7.3 · 273 | -0.95 $ · 51 % (nec. 74 %) · t -6.9 · 327 | -0.76 $ · 30 % (nec. 60 %) · t -18.5 · 1154 | -0.71 $ · 29 % (nec. 58 %) · t -5.7 · 90 | -1.09 $ · 53 % (nec. 77 %) · t -5.0 · 139 | -1.50 $ · 39 % (nec. 75 %) · t -13.6 · 555 | -0.44 $ · 10 % (nec. 46 %) · t -3.6 · 48 |
| todo a +50 %, stop −30 % | -1.95 $ · 36 % (nec. 67 %) · t -18.8 · 960 | -0.96 $ · 36 % (nec. 57 %) · t -6.4 · 273 | -1.19 $ · 43 % (nec. 64 %) · t -7.0 · 327 | -0.83 $ · 28 % (nec. 50 %) · t -15.0 · 1154 | -0.77 $ · 30 % (nec. 52 %) · t -4.3 · 90 | -1.56 $ · 40 % (nec. 68 %) · t -6.1 · 139 | -1.65 $ · 34 % (nec. 65 %) · t -13.0 · 555 | -0.39 $ · 10 % (nec. 32 %) · t -2.7 · 48 |
| mitad a +30 %, resto a 2x o a 0 % | -2.03 $ · 30 % (nec. 70 %) · t -22.7 · 960 | -1.07 $ · 42 % (nec. 71 %) · t -8.0 · 273 | -1.26 $ · 39 % (nec. 65 %) · t -8.1 · 327 | -0.81 $ · 38 % (nec. 65 %) · t -16.0 · 1154 | -0.80 $ · 39 % (nec. 69 %) · t -5.0 · 90 | -1.85 $ · 31 % (nec. 73 %) · t -8.8 · 139 | -1.58 $ · 31 % (nec. 62 %) · t -12.8 · 555 | -0.40 $ · 10 % (nec. 34 %) · t -2.7 · 48 |
| salir a los 30 min (stop −30 %) | -3.82 $ · 6 % (nec. 57 %) · t -46.3 · 960 | -1.70 $ · 15 % (nec. 43 %) · t -8.3 · 273 | -3.33 $ · 7 % (nec. 49 %) · t -19.0 · 327 | -0.74 $ · 17 % (nec. 31 %) · t -7.0 · 1154 | -0.63 $ · 27 % (nec. 51 %) · t -3.6 · 90 | -3.26 $ · 10 % (nec. 83 %) · t -16.3 · 139 | -3.38 $ · 6 % (nec. 74 %) · t -34.6 · 555 | -0.47 $ · 0 % · t -4.5 · 48 |
| mitad a 2x, resto trailing 40 % | -3.04 $ · 10 % (nec. 50 %) · t -31.6 · 960 | -1.36 $ · 20 % (nec. 42 %) · t -7.5 · 273 | -2.24 $ · 13 % (nec. 44 %) · t -12.7 · 327 | -0.87 $ · 18 % (nec. 33 %) · t -10.7 · 1154 | -0.97 $ · 20 % (nec. 42 %) · t -4.7 · 90 | -2.99 $ · 12 % (nec. 67 %) · t -14.3 · 139 | -2.36 $ · 11 % (nec. 51 %) · t -19.5 · 555 | -0.41 $ · 8 % (nec. 29 %) · t -2.8 · 48 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
