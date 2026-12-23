# Prueba en papel del radar

Actualizado: 2026-12-23 19:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1350** · abiertas: **15**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1350 | 11.6 % | 70 % | 13.5 % | -4795.81 $ | -4836.19 $ | -3.582 $ | -51.7 |
| Alertas de explosión | 877 | 9.0 % | 73 % | 12.1 % | -3382.02 $ | -3406.23 $ | -3.884 $ | -50.7 |
| Momentum | 460 | 15.9 % | 66 % | 16.5 % | -1398.38 $ | -1414.34 $ | -3.075 $ | -22.6 |
| Smart money | 13 | 30.8 % | 72 % | 0.0 % | -15.41 $ | -15.62 $ | -1.201 $ | -2.4 |
| Filtro ENTRAR YA | 87 | 17.2 % | 50 % | 18.4 % | -189.52 $ | -197.10 $ | -2.266 $ | -5.5 |
| Sin filtro ENTRAR YA | 1263 | 11.2 % | 72 % | 13.1 % | -4606.29 $ | -4639.08 $ | -3.673 $ | -54.1 |
| Anti-scam (todas) | 512 | 15.2 % | 59 % | 14.5 % | -1326.83 $ | -1360.00 $ | -2.656 $ | -20.8 |
| **Anti-scam desde 17/12 17:00** | 493 | 14.8 % | 60 % | 14.4 % | -1304.63 $ | -1336.93 $ | -2.712 $ | -21.1 |
| Rechazadas por anti-scam | 838 | 9.3 % | 80 % | 12.9 % | -3468.97 $ | -3476.18 $ | -4.148 $ | -56.5 |
| **Anti-scam v2 desde 17/12 18:50** | 350 | 15.4 % | 60 % | 14.0 % | -891.07 $ | -914.04 $ | -2.612 $ | -16.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 940 | 10.0 % | 76 % | 13.6 % | -3741.06 $ | -3756.39 $ | -3.996 $ | -54.2 |

Cierres: liquidez desaparecida (rug): 933, stop -30 %: 308, TP hecho; resto al stop: 56, cierre a las 24h: 53

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 159 | 15.1 % | 69 % | -484.90 $ | -496.61 $ | -3.123 $ | -14.7 |
| Azar + anti-scam v1 · plan | 142 | 16.9 % | 68 % | -403.23 $ | -414.45 $ | -2.919 $ | -12.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 629 | 19.1 % | 64 % | -1729.93 $ | -1748.72 $ | -2.780 $ | -20.6 |
| 20 holders + anti-scam v2 · plan | 252 | 17.5 % | 50 % | -527.87 $ | -542.33 $ | -2.152 $ | -9.9 |
| Control sin filtro · plan | 367 | 0.3 % | 97 % | -1503.09 $ | -1523.82 $ | -4.152 $ | -41.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 5 · confluencia 127

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 106 | 24.5 % | 36 % | -60.30 $ | -69.06 $ | -0.652 $ | -1.9 |
| Copia top semanal · espejo | 103 | 21.4 % | 37 % | -77.15 $ | -85.44 $ | -0.830 $ | -2.5 |
| Copia backtest+ · plan | 3 | 0.0 % | – | -3.20 $ | -3.54 $ | -1.179 $ | -2.1 |
| Copia backtest+ · espejo | 3 | 0.0 % | – | -1.18 $ | -1.55 $ | -0.515 $ | -2.4 |
| Copia resto del top · espejo | 100 | 22.0 % | 38 % | -75.97 $ | -83.90 $ | -0.839 $ | -2.5 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 93 | 23.7 % | 37 % | -61.61 $ | -68.82 $ | -0.740 $ | -2.4 |
| Copia anti-scam v2 · espejo | 91 | 19.8 % | 39 % | -81.47 $ | -88.30 $ | -0.970 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 1626 | 15.6 % | 33 % | -2208.98 $ | -2332.75 $ | -1.435 $ | -13.8 |
| Confluencia (3+ top) · plan | 1913 | 15.2 % | 34 % | -2746.16 $ | -2890.72 $ | -1.511 $ | -15.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 6. Con backtest positivo (copia a 60 s, 7 días): TermiApes (+36 %)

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
| plan actual (−30 %, mitad a 2x) | -3.37 $ · 6 % (nec. 67 %) · t -39.2 · 792 | -1.77 $ · 19 % (nec. 58 %) · t -9.8 · 218 | -2.68 $ · 8 % (nec. 57 %) · t -16.0 · 272 | -0.99 $ · 18 % (nec. 37 %) · t -10.7 · 900 | -0.99 $ · 20 % (nec. 44 %) · t -4.5 · 84 | -2.98 $ · 12 % (nec. 70 %) · t -13.1 · 120 | -2.64 $ · 8 % (nec. 64 %) · t -23.5 · 491 | -0.52 $ · 5 % (nec. 37 %) · t -3.3 · 37 |
| todo a +20 %, stop −30 % | -1.33 $ · 59 % (nec. 87 %) · t -14.7 · 792 | -0.86 $ · 56 % (nec. 83 %) · t -6.9 · 218 | -0.88 $ · 64 % (nec. 85 %) · t -6.5 · 272 | -0.76 $ · 48 % (nec. 78 %) · t -15.7 · 900 | -0.74 $ · 46 % (nec. 77 %) · t -5.2 · 84 | -0.94 $ · 66 % (nec. 88 %) · t -4.6 · 120 | -1.61 $ · 45 % (nec. 85 %) · t -14.4 · 491 | -0.50 $ · 8 % (nec. 59 %) · t -3.5 · 37 |
| todo a +30 %, stop −20 % | -1.57 $ · 46 % (nec. 78 %) · t -15.8 · 792 | -0.89 $ · 41 % (nec. 69 %) · t -6.5 · 218 | -0.96 $ · 51 % (nec. 74 %) · t -6.3 · 272 | -0.80 $ · 29 % (nec. 60 %) · t -17.0 · 900 | -0.69 $ · 30 % (nec. 58 %) · t -5.3 · 84 | -1.03 $ · 55 % (nec. 78 %) · t -4.4 · 120 | -1.57 $ · 38 % (nec. 75 %) · t -13.3 · 491 | -0.53 $ · 5 % (nec. 50 %) · t -3.6 · 37 |
| todo a +50 %, stop −30 % | -2.04 $ · 35 % (nec. 67 %) · t -17.8 · 792 | -0.98 $ · 37 % (nec. 58 %) · t -5.7 · 218 | -1.25 $ · 43 % (nec. 64 %) · t -6.6 · 272 | -0.87 $ · 28 % (nec. 50 %) · t -13.8 · 900 | -0.78 $ · 30 % (nec. 52 %) · t -4.2 · 84 | -1.42 $ · 43 % (nec. 69 %) · t -5.1 · 120 | -1.74 $ · 33 % (nec. 65 %) · t -12.8 · 491 | -0.52 $ · 5 % (nec. 36 %) · t -3.3 · 37 |
| mitad a +30 %, resto a 2x o a 0 % | -2.11 $ · 29 % (nec. 70 %) · t -21.3 · 792 | -1.11 $ · 42 % (nec. 72 %) · t -7.3 · 218 | -1.32 $ · 38 % (nec. 65 %) · t -7.8 · 272 | -0.83 $ · 38 % (nec. 66 %) · t -14.1 · 900 | -0.80 $ · 39 % (nec. 70 %) · t -4.8 · 84 | -1.78 $ · 32 % (nec. 72 %) · t -7.8 · 120 | -1.67 $ · 31 % (nec. 63 %) · t -12.7 · 491 | -0.50 $ · 5 % (nec. 30 %) · t -3.0 · 37 |
| salir a los 30 min (stop −30 %) | -3.87 $ · 5 % (nec. 54 %) · t -41.7 · 792 | -1.66 $ · 14 % (nec. 40 %) · t -6.9 · 218 | -3.38 $ · 6 % (nec. 44 %) · t -17.0 · 272 | -0.74 $ · 17 % (nec. 30 %) · t -5.9 · 900 | -0.56 $ · 27 % (nec. 49 %) · t -3.2 · 84 | -3.39 $ · 8 % (nec. 82 %) · t -16.1 · 120 | -3.50 $ · 6 % (nec. 71 %) · t -34.0 · 491 | -0.48 $ · 0 % · t -3.6 · 37 |
| mitad a 2x, resto trailing 40 % | -3.11 $ · 9 % (nec. 49 %) · t -29.1 · 792 | -1.37 $ · 20 % (nec. 42 %) · t -6.5 · 218 | -2.38 $ · 12 % (nec. 44 %) · t -12.4 · 272 | -0.89 $ · 18 % (nec. 33 %) · t -9.5 · 900 | -0.95 $ · 20 % (nec. 42 %) · t -4.4 · 84 | -2.96 $ · 12 % (nec. 68 %) · t -12.9 · 120 | -2.47 $ · 10 % (nec. 50 %) · t -19.2 · 491 | -0.50 $ · 5 % (nec. 32 %) · t -3.1 · 37 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
