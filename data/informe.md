# Prueba en papel del radar

Actualizado: 2026-12-29 19:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2453** · abiertas: **14**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2453 | 13.7 % | 69 % | 16.3 % | -8300.69 $ | -8373.93 $ | -3.414 $ | -59.3 |
| Alertas de explosión | 1611 | 11.2 % | 70 % | 14.8 % | -5916.10 $ | -5962.58 $ | -3.701 $ | -55.5 |
| Momentum | 805 | 17.9 % | 66 % | 19.5 % | -2363.40 $ | -2389.70 $ | -2.969 $ | -27.3 |
| Smart money | 37 | 35.1 % | 58 % | 8.1 % | -21.19 $ | -21.66 $ | -0.585 $ | -2.0 |
| Filtro ENTRAR YA | 156 | 17.3 % | 52 % | 20.5 % | -328.43 $ | -342.24 $ | -2.194 $ | -8.2 |
| Sin filtro ENTRAR YA | 2297 | 13.5 % | 70 % | 16.0 % | -7972.25 $ | -8031.69 $ | -3.497 $ | -60.0 |
| Anti-scam (todas) | 819 | 16.7 % | 54 % | 16.5 % | -1889.24 $ | -1947.05 $ | -2.377 $ | -20.2 |
| **Anti-scam desde 17/12 17:00** | 800 | 16.5 % | 54 % | 16.5 % | -1867.04 $ | -1923.98 $ | -2.405 $ | -20.2 |
| Rechazadas por anti-scam | 1634 | 12.2 % | 79 % | 16.2 % | -6411.45 $ | -6426.89 $ | -3.933 $ | -66.7 |
| **Anti-scam v2 desde 17/12 18:50** | 562 | 16.0 % | 51 % | 15.1 % | -1250.12 $ | -1289.18 $ | -2.294 $ | -15.2 |
| Rechazadas por v2 (desde 17/12 18:50) | 1831 | 13.1 % | 76 % | 16.9 % | -6886.89 $ | -6919.00 $ | -3.779 $ | -65.2 |

Cierres: liquidez desaparecida (rug): 1715, stop -30 %: 527, TP hecho; resto al stop: 110, cierre a las 24h: 101

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 334 | 11.7 % | 70 % | -1077.68 $ | -1102.20 $ | -3.300 $ | -24.8 |
| Azar + anti-scam v1 · plan | 308 | 12.7 % | 69 % | -955.07 $ | -978.72 $ | -3.178 $ | -22.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1125 | 19.9 % | 58 % | -2714.00 $ | -2755.81 $ | -2.450 $ | -18.7 |
| 20 holders + anti-scam v2 · plan | 483 | 16.4 % | 47 % | -940.07 $ | -971.43 $ | -2.011 $ | -12.7 |
| Control sin filtro · plan | 922 | 0.5 % | 33 % | -3831.20 $ | -3878.71 $ | -4.207 $ | -59.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 12 · confluencia 88

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 253 | 22.5 % | 40 % | -223.65 $ | -241.16 $ | -0.953 $ | -4.9 |
| Copia top semanal · espejo | 247 | 23.1 % | 40 % | -222.12 $ | -239.16 $ | -0.968 $ | -4.3 |
| Copia backtest+ · plan | 26 | 23.1 % | 25 % | -1.83 $ | -3.87 $ | -0.149 $ | -0.2 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 221 | 23.5 % | 46 % | -228.84 $ | -243.67 $ | -1.103 $ | -5.2 |
| Copia con 2+ traders vigilados · plan | 14 | 28.6 % | 38 % | -7.32 $ | -7.86 $ | -0.561 $ | -0.7 |
| Copia anti-scam v2 · plan | 224 | 22.8 % | 40 % | -193.89 $ | -208.86 $ | -0.932 $ | -4.9 |
| Copia anti-scam v2 · espejo | 218 | 23.9 % | 42 % | -187.23 $ | -201.84 $ | -0.926 $ | -4.1 |
| Confluencia anti-scam v2 · plan | 3147 | 15.2 % | 33 % | -4239.70 $ | -4483.47 $ | -1.425 $ | -19.9 |
| Confluencia (3+ top) · plan | 3760 | 15.0 % | 34 % | -5365.88 $ | -5653.32 $ | -1.504 $ | -23.5 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 20. Con backtest positivo (copia a 60 s, 7 días): nftimm (+11 %), Deestar (+11 %), Preshhz (+1 %)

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
| plan actual (−30 %, mitad a 2x) | -2.86 $ · 10 % (nec. 56 %) · t -33.5 · 1859 | -1.45 $ · 18 % (nec. 48 %) · t -10.6 · 519 | -2.13 $ · 11 % (nec. 40 %) · t -10.2 · 585 | -1.05 $ · 16 % (nec. 37 %) · t -20.4 · 2421 | -0.92 $ · 22 % (nec. 45 %) · t -6.3 · 210 | -2.89 $ · 11 % (nec. 70 %) · t -20.7 · 282 | -2.23 $ · 10 % (nec. 56 %) · t -26.0 · 964 | -0.56 $ · 6 % (nec. 35 %) · t -4.5 · 80 |
| todo a +20 %, stop −30 % | -0.96 $ · 64 % (nec. 86 %) · t -17.7 · 1859 | -0.67 $ · 59 % (nec. 81 %) · t -9.1 · 519 | -0.77 $ · 65 % (nec. 85 %) · t -8.6 · 585 | -0.78 $ · 45 % (nec. 77 %) · t -27.7 · 2421 | -0.72 $ · 47 % (nec. 77 %) · t -7.9 · 210 | -1.10 $ · 60 % (nec. 87 %) · t -8.1 · 282 | -1.28 $ · 49 % (nec. 84 %) · t -17.0 · 964 | -0.57 $ · 9 % (nec. 58 %) · t -5.1 · 80 |
| todo a +30 %, stop −20 % | -1.19 $ · 50 % (nec. 76 %) · t -19.5 · 1859 | -0.70 $ · 41 % (nec. 65 %) · t -9.0 · 519 | -0.79 $ · 52 % (nec. 72 %) · t -8.1 · 585 | -0.75 $ · 30 % (nec. 59 %) · t -27.2 · 2421 | -0.73 $ · 27 % (nec. 58 %) · t -9.3 · 210 | -1.26 $ · 46 % (nec. 76 %) · t -8.5 · 282 | -1.26 $ · 41 % (nec. 73 %) · t -15.7 · 964 | -0.56 $ · 8 % (nec. 48 %) · t -4.9 · 80 |
| todo a +50 %, stop −30 % | -1.68 $ · 39 % (nec. 67 %) · t -22.8 · 1859 | -0.76 $ · 38 % (nec. 55 %) · t -7.2 · 519 | -1.06 $ · 44 % (nec. 63 %) · t -8.4 · 585 | -0.84 $ · 27 % (nec. 49 %) · t -22.7 · 2421 | -0.67 $ · 32 % (nec. 51 %) · t -5.3 · 210 | -1.59 $ · 36 % (nec. 66 %) · t -9.2 · 282 | -1.36 $ · 37 % (nec. 63 %) · t -14.4 · 964 | -0.53 $ · 8 % (nec. 34 %) · t -4.2 · 80 |
| mitad a +30 %, resto a 2x o a 0 % | -1.69 $ · 33 % (nec. 68 %) · t -26.6 · 1859 | -0.85 $ · 45 % (nec. 70 %) · t -9.4 · 519 | -1.04 $ · 42 % (nec. 64 %) · t -9.1 · 585 | -0.85 $ · 36 % (nec. 67 %) · t -25.3 · 2421 | -0.79 $ · 38 % (nec. 66 %) · t -7.2 · 210 | -1.86 $ · 30 % (nec. 74 %) · t -12.8 · 282 | -1.31 $ · 35 % (nec. 62 %) · t -14.4 · 964 | -0.53 $ · 8 % (nec. 33 %) · t -4.1 · 80 |
| salir a los 30 min (stop −30 %) | +16.36 $ · 9 % (nec. 2 %) · t +0.9 · 1859 | -1.47 $ · 16 % (nec. 42 %) · t -10.8 · 519 | +55.05 $ · 9 % (nec. 1 %) · t +1.0 · 585 | -0.83 $ · 16 % (nec. 32 %) · t -13.0 · 2421 | -0.58 $ · 24 % (nec. 45 %) · t -4.7 · 210 | -2.92 $ · 11 % (nec. 77 %) · t -20.0 · 282 | -3.01 $ · 9 % (nec. 61 %) · t -34.6 · 964 | -0.56 $ · 1 % (nec. 76 %) · t -5.2 · 80 |
| mitad a 2x, resto trailing 40 % | +3.63 $ · 13 % (nec. 6 %) · t +0.7 · 1859 | -1.20 $ · 19 % (nec. 39 %) · t -9.7 · 519 | +14.98 $ · 15 % (nec. 3 %) · t +0.9 · 585 | -0.93 $ · 16 % (nec. 33 %) · t -18.2 · 2421 | -0.83 $ · 22 % (nec. 41 %) · t -5.7 · 210 | -2.80 $ · 11 % (nec. 60 %) · t -18.6 · 282 | +27.34 $ · 12 % (nec. 1 %) · t +0.9 · 964 | -0.52 $ · 6 % (nec. 26 %) · t -3.8 · 80 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
