# Prueba en papel del radar

Actualizado: 2026-12-27 06:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2067** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2067 | 12.9 % | 70 % | 14.7 % | -7208.65 $ | -7271.13 $ | -3.518 $ | -60.2 |
| Alertas de explosión | 1371 | 10.3 % | 73 % | 13.3 % | -5183.51 $ | -5223.02 $ | -3.810 $ | -60.0 |
| Momentum | 668 | 17.1 % | 66 % | 17.8 % | -2009.34 $ | -2031.83 $ | -3.042 $ | -25.3 |
| Smart money | 28 | 39.3 % | 60 % | 7.1 % | -15.81 $ | -16.28 $ | -0.581 $ | -1.6 |
| Filtro ENTRAR YA | 132 | 18.9 % | 53 % | 22.0 % | -267.94 $ | -279.67 $ | -2.119 $ | -7.1 |
| Sin filtro ENTRAR YA | 1935 | 12.5 % | 72 % | 14.2 % | -6940.71 $ | -6991.45 $ | -3.613 $ | -61.8 |
| Anti-scam (todas) | 730 | 16.3 % | 58 % | 16.0 % | -1804.04 $ | -1854.31 $ | -2.540 $ | -23.1 |
| **Anti-scam desde 17/12 17:00** | 711 | 16.0 % | 58 % | 16.0 % | -1781.84 $ | -1831.24 $ | -2.576 $ | -23.3 |
| Rechazadas por anti-scam | 1337 | 11.0 % | 78 % | 14.0 % | -5404.61 $ | -5416.81 $ | -4.051 $ | -64.2 |
| **Anti-scam v2 desde 17/12 18:50** | 496 | 15.1 % | 57 % | 14.5 % | -1224.87 $ | -1258.38 $ | -2.537 $ | -18.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 1511 | 12.1 % | 75 % | 15.0 % | -5820.11 $ | -5847.00 $ | -3.870 $ | -61.6 |

Cierres: liquidez desaparecida (rug): 1439, stop -30 %: 456, TP hecho; resto al stop: 90, cierre a las 24h: 82

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 268 | 13.1 % | 71 % | -854.46 $ | -874.15 $ | -3.262 $ | -21.4 |
| Azar + anti-scam v1 · plan | 245 | 14.3 % | 70 % | -747.16 $ | -766.09 $ | -3.127 $ | -19.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 937 | 18.8 % | 64 % | -2497.86 $ | -2528.97 $ | -2.699 $ | -24.6 |
| 20 holders + anti-scam v2 · plan | 390 | 15.6 % | 52 % | -840.70 $ | -863.99 $ | -2.215 $ | -13.7 |
| Control sin filtro · plan | 687 | 0.7 % | 33 % | -2826.36 $ | -2863.00 $ | -4.167 $ | -47.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 34 · confluencia 100

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 192 | 21.9 % | 39 % | -167.79 $ | -181.45 $ | -0.945 $ | -4.3 |
| Copia top semanal · espejo | 186 | 22.6 % | 40 % | -153.17 $ | -166.38 $ | -0.895 $ | -3.8 |
| Copia backtest+ · plan | 18 | 11.1 % | 30 % | -23.32 $ | -24.67 $ | -1.370 $ | -2.1 |
| Copia backtest+ · espejo | 18 | 11.1 % | 24 % | -14.04 $ | -15.42 $ | -0.857 $ | -1.3 |
| Copia resto del top · espejo | 168 | 23.8 % | 42 % | -139.13 $ | -150.97 $ | -0.899 $ | -3.6 |
| Copia con 2+ traders vigilados · plan | 8 | 37.5 % | 41 % | -1.48 $ | -1.87 $ | -0.233 $ | -0.2 |
| Copia anti-scam v2 · plan | 168 | 21.4 % | 40 % | -155.68 $ | -167.05 $ | -0.994 $ | -4.7 |
| Copia anti-scam v2 · espejo | 165 | 22.4 % | 43 % | -148.02 $ | -159.12 $ | -0.964 $ | -4.4 |
| Confluencia anti-scam v2 · plan | 2572 | 15.3 % | 33 % | -3462.80 $ | -3660.08 $ | -1.423 $ | -17.7 |
| Confluencia (3+ top) · plan | 3075 | 15.1 % | 34 % | -4360.92 $ | -4595.31 $ | -1.494 $ | -20.7 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 18. Con backtest positivo (copia a 60 s, 7 días): CryptoHood55 (+13 %), TermiApes (+24 %), Manmemes (+5 %)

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
| plan actual (−30 %, mitad a 2x) | -3.19 $ · 8 % (nec. 65 %) · t -48.9 · 1418 | -1.63 $ · 18 % (nec. 56 %) · t -13.6 · 422 | -2.46 $ · 10 % (nec. 52 %) · t -18.4 · 447 | -1.03 $ · 16 % (nec. 36 %) · t -16.8 · 1870 | -0.85 $ · 24 % (nec. 46 %) · t -5.0 · 142 | -2.96 $ · 12 % (nec. 71 %) · t -18.3 · 214 | -2.49 $ · 9 % (nec. 64 %) · t -26.9 · 736 | -0.49 $ · 8 % (nec. 34 %) · t -3.6 · 63 |
| todo a +20 %, stop −30 % | -1.14 $ · 61 % (nec. 86 %) · t -17.7 · 1418 | -0.77 $ · 56 % (nec. 82 %) · t -9.1 · 422 | -0.87 $ · 63 % (nec. 85 %) · t -8.3 · 447 | -0.79 $ · 45 % (nec. 77 %) · t -24.2 · 1870 | -0.76 $ · 44 % (nec. 76 %) · t -7.0 · 142 | -0.93 $ · 65 % (nec. 87 %) · t -6.1 · 214 | -1.50 $ · 46 % (nec. 84 %) · t -16.7 · 736 | -0.51 $ · 11 % (nec. 56 %) · t -4.2 · 63 |
| todo a +30 %, stop −20 % | -1.40 $ · 47 % (nec. 76 %) · t -19.5 · 1418 | -0.82 $ · 39 % (nec. 66 %) · t -9.1 · 422 | -0.94 $ · 50 % (nec. 73 %) · t -8.2 · 447 | -0.77 $ · 29 % (nec. 59 %) · t -24.2 · 1870 | -0.71 $ · 29 % (nec. 59 %) · t -7.1 · 142 | -1.11 $ · 50 % (nec. 77 %) · t -6.5 · 214 | -1.46 $ · 39 % (nec. 75 %) · t -15.4 · 736 | -0.50 $ · 10 % (nec. 47 %) · t -4.1 · 63 |
| todo a +50 %, stop −30 % | -1.94 $ · 35 % (nec. 67 %) · t -23.0 · 1418 | -0.85 $ · 37 % (nec. 56 %) · t -7.2 · 422 | -1.25 $ · 42 % (nec. 64 %) · t -8.6 · 447 | -0.87 $ · 27 % (nec. 49 %) · t -20.4 · 1870 | -0.67 $ · 32 % (nec. 51 %) · t -4.5 · 142 | -1.42 $ · 40 % (nec. 67 %) · t -7.1 · 214 | -1.63 $ · 34 % (nec. 65 %) · t -14.8 · 736 | -0.46 $ · 10 % (nec. 32 %) · t -3.3 · 63 |
| mitad a +30 %, resto a 2x o a 0 % | -1.94 $ · 29 % (nec. 69 %) · t -26.9 · 1418 | -0.97 $ · 42 % (nec. 70 %) · t -9.2 · 422 | -1.23 $ · 39 % (nec. 65 %) · t -9.4 · 447 | -0.85 $ · 36 % (nec. 66 %) · t -21.8 · 1870 | -0.74 $ · 39 % (nec. 65 %) · t -5.5 · 142 | -1.85 $ · 30 % (nec. 74 %) · t -11.3 · 214 | -1.54 $ · 31 % (nec. 62 %) · t -14.5 · 736 | -0.45 $ · 10 % (nec. 32 %) · t -3.1 · 63 |
| salir a los 30 min (stop −30 %) | -3.67 $ · 6 % (nec. 54 %) · t -51.5 · 1418 | -1.58 $ · 15 % (nec. 42 %) · t -10.3 · 422 | -3.22 $ · 7 % (nec. 47 %) · t -20.9 · 447 | -0.80 $ · 16 % (nec. 31 %) · t -10.5 · 1870 | -0.38 $ · 30 % (nec. 43 %) · t -2.3 · 142 | -3.12 $ · 10 % (nec. 81 %) · t -19.3 · 214 | -3.34 $ · 7 % (nec. 72 %) · t -38.4 · 736 | -0.51 $ · 2 % (nec. 75 %) · t -4.6 · 63 |
| mitad a 2x, resto trailing 40 % | -2.93 $ · 11 % (nec. 50 %) · t -36.9 · 1418 | -1.26 $ · 20 % (nec. 40 %) · t -8.8 · 422 | -2.16 $ · 14 % (nec. 44 %) · t -14.4 · 447 | -0.92 $ · 16 % (nec. 32 %) · t -15.2 · 1870 | -0.69 $ · 25 % (nec. 40 %) · t -3.7 · 142 | -2.89 $ · 12 % (nec. 64 %) · t -17.0 · 214 | -2.32 $ · 11 % (nec. 50 %) · t -21.9 · 736 | -0.44 $ · 8 % (nec. 25 %) · t -2.8 · 63 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
