# Prueba en papel del radar

Actualizado: 2026-12-24 17:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1549** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1549 | 12.1 % | 71 % | 13.9 % | -5467.59 $ | -5513.65 $ | -3.559 $ | -55.0 |
| Alertas de explosión | 1002 | 9.3 % | 74 % | 12.4 % | -3855.39 $ | -3883.27 $ | -3.876 $ | -54.2 |
| Momentum | 526 | 16.3 % | 67 % | 17.1 % | -1594.11 $ | -1611.94 $ | -3.065 $ | -24.0 |
| Smart money | 21 | 42.9 % | 74 % | 4.8 % | -18.09 $ | -18.43 $ | -0.878 $ | -2.4 |
| Filtro ENTRAR YA | 97 | 17.5 % | 50 % | 19.6 % | -205.13 $ | -213.59 $ | -2.202 $ | -5.9 |
| Sin filtro ENTRAR YA | 1452 | 11.8 % | 73 % | 13.5 % | -5262.46 $ | -5300.06 $ | -3.650 $ | -57.3 |
| Anti-scam (todas) | 576 | 15.6 % | 61 % | 14.9 % | -1486.32 $ | -1523.82 $ | -2.646 $ | -22.4 |
| **Anti-scam desde 17/12 17:00** | 557 | 15.3 % | 61 % | 14.9 % | -1464.12 $ | -1500.76 $ | -2.694 $ | -22.7 |
| Rechazadas por anti-scam | 973 | 10.1 % | 79 % | 13.3 % | -3981.27 $ | -3989.82 $ | -4.101 $ | -58.5 |
| **Anti-scam v2 desde 17/12 18:50** | 393 | 15.5 % | 61 % | 14.2 % | -994.26 $ | -1019.89 $ | -2.595 $ | -18.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 1096 | 10.9 % | 76 % | 14.1 % | -4309.65 $ | -4328.00 $ | -3.949 $ | -56.6 |

Cierres: liquidez desaparecida (rug): 1068, stop -30 %: 356, TP hecho; resto al stop: 64, cierre a las 24h: 61

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 182 | 13.7 % | 69 % | -567.99 $ | -581.23 $ | -3.194 $ | -16.8 |
| Azar + anti-scam v1 · plan | 164 | 15.2 % | 69 % | -481.22 $ | -493.97 $ | -3.012 $ | -14.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 717 | 18.7 % | 64 % | -1936.44 $ | -1959.88 $ | -2.733 $ | -22.1 |
| 20 holders + anti-scam v2 · plan | 295 | 16.6 % | 49 % | -603.75 $ | -621.92 $ | -2.108 $ | -10.7 |
| Control sin filtro · plan | 451 | 0.7 % | 31 % | -1799.34 $ | -1824.66 $ | -4.046 $ | -35.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 151

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 126 | 23.8 % | 38 % | -88.86 $ | -99.25 $ | -0.788 $ | -2.7 |
| Copia top semanal · espejo | 118 | 21.2 % | 39 % | -101.10 $ | -110.86 $ | -0.940 $ | -3.1 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 4 | 0.0 % | – | -1.45 $ | -1.94 $ | -0.485 $ | -3.1 |
| Copia resto del top · espejo | 114 | 21.9 % | 40 % | -99.65 $ | -108.92 $ | -0.955 $ | -3.1 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 110 | 22.7 % | 38 % | -85.77 $ | -94.27 $ | -0.857 $ | -3.2 |
| Copia anti-scam v2 · espejo | 104 | 20.2 % | 41 % | -100.40 $ | -108.51 $ | -1.043 $ | -3.8 |
| Confluencia anti-scam v2 · plan | 1944 | 15.3 % | 33 % | -2653.02 $ | -2800.15 $ | -1.440 $ | -15.3 |
| Confluencia (3+ top) · plan | 2291 | 14.8 % | 34 % | -3310.12 $ | -3481.78 $ | -1.520 $ | -17.7 |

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
| plan actual (−30 %, mitad a 2x) | -3.29 $ · 7 % (nec. 67 %) · t -42.4 · 965 | -1.77 $ · 18 % (nec. 59 %) · t -11.8 · 275 | -2.57 $ · 9 % (nec. 56 %) · t -17.0 · 327 | -0.97 $ · 18 % (nec. 36 %) · t -12.1 · 1170 | -1.03 $ · 19 % (nec. 44 %) · t -5.0 · 90 | -2.99 $ · 11 % (nec. 70 %) · t -14.7 · 141 | -2.52 $ · 9 % (nec. 63 %) · t -23.6 · 561 | -0.44 $ · 8 % (nec. 36 %) · t -3.4 · 49 |
| todo a +20 %, stop −30 % | -1.24 $ · 60 % (nec. 87 %) · t -15.4 · 965 | -0.82 $ · 56 % (nec. 82 %) · t -7.6 · 275 | -0.87 $ · 64 % (nec. 85 %) · t -7.1 · 327 | -0.75 $ · 47 % (nec. 77 %) · t -18.1 · 1170 | -0.73 $ · 47 % (nec. 77 %) · t -5.4 · 90 | -0.96 $ · 66 % (nec. 88 %) · t -5.0 · 141 | -1.58 $ · 44 % (nec. 85 %) · t -15.2 · 561 | -0.42 $ · 12 % (nec. 53 %) · t -3.7 · 49 |
| todo a +30 %, stop −20 % | -1.50 $ · 47 % (nec. 77 %) · t -16.8 · 965 | -0.88 $ · 40 % (nec. 68 %) · t -7.4 · 275 | -0.95 $ · 51 % (nec. 74 %) · t -6.9 · 327 | -0.75 $ · 30 % (nec. 60 %) · t -18.6 · 1170 | -0.71 $ · 29 % (nec. 58 %) · t -5.7 · 90 | -1.06 $ · 53 % (nec. 77 %) · t -5.0 · 141 | -1.51 $ · 38 % (nec. 75 %) · t -13.8 · 561 | -0.43 $ · 10 % (nec. 46 %) · t -3.6 · 49 |
| todo a +50 %, stop −30 % | -1.94 $ · 36 % (nec. 67 %) · t -18.7 · 965 | -0.95 $ · 36 % (nec. 57 %) · t -6.4 · 275 | -1.19 $ · 43 % (nec. 64 %) · t -7.0 · 327 | -0.83 $ · 28 % (nec. 50 %) · t -15.2 · 1170 | -0.77 $ · 30 % (nec. 52 %) · t -4.3 · 90 | -1.51 $ · 41 % (nec. 68 %) · t -5.9 · 141 | -1.67 $ · 33 % (nec. 65 %) · t -13.2 · 561 | -0.39 $ · 10 % (nec. 32 %) · t -2.8 · 49 |
| mitad a +30 %, resto a 2x o a 0 % | -2.02 $ · 30 % (nec. 69 %) · t -22.6 · 965 | -1.07 $ · 42 % (nec. 71 %) · t -8.0 · 275 | -1.26 $ · 39 % (nec. 65 %) · t -8.1 · 327 | -0.81 $ · 38 % (nec. 66 %) · t -16.2 · 1170 | -0.80 $ · 39 % (nec. 69 %) · t -5.0 · 90 | -1.80 $ · 32 % (nec. 73 %) · t -8.5 · 141 | -1.59 $ · 31 % (nec. 62 %) · t -13.0 · 561 | -0.40 $ · 10 % (nec. 33 %) · t -2.8 · 49 |
| salir a los 30 min (stop −30 %) | -3.81 $ · 6 % (nec. 57 %) · t -46.4 · 965 | -1.69 $ · 15 % (nec. 43 %) · t -8.3 · 275 | -3.33 $ · 7 % (nec. 49 %) · t -19.0 · 327 | -0.74 $ · 17 % (nec. 31 %) · t -7.1 · 1170 | -0.63 $ · 27 % (nec. 51 %) · t -3.6 · 90 | -3.25 $ · 11 % (nec. 83 %) · t -16.2 · 141 | -3.38 $ · 6 % (nec. 74 %) · t -34.7 · 561 | -0.46 $ · 0 % · t -4.5 · 49 |
| mitad a 2x, resto trailing 40 % | -3.03 $ · 10 % (nec. 50 %) · t -31.7 · 965 | -1.36 $ · 20 % (nec. 42 %) · t -7.6 · 275 | -2.24 $ · 13 % (nec. 44 %) · t -12.7 · 327 | -0.87 $ · 18 % (nec. 33 %) · t -10.8 · 1170 | -0.97 $ · 20 % (nec. 42 %) · t -4.7 · 90 | -2.96 $ · 11 % (nec. 66 %) · t -14.3 · 141 | -2.37 $ · 11 % (nec. 51 %) · t -19.7 · 561 | -0.41 $ · 8 % (nec. 29 %) · t -2.9 · 49 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
