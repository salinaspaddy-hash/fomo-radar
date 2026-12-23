# Prueba en papel del radar

Actualizado: 2026-12-23 04:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1236** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1236 | 10.9 % | 71 % | 12.9 % | -4463.06 $ | -4499.78 $ | -3.641 $ | -51.2 |
| Alertas de explosión | 808 | 8.8 % | 73 % | 11.6 % | -3142.81 $ | -3164.65 $ | -3.917 $ | -49.9 |
| Momentum | 416 | 14.7 % | 67 % | 15.9 % | -1304.01 $ | -1318.68 $ | -3.170 $ | -22.5 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 77 | 18.2 % | 50 % | 19.5 % | -162.18 $ | -168.93 $ | -2.194 $ | -4.9 |
| Sin filtro ENTRAR YA | 1159 | 10.4 % | 73 % | 12.5 % | -4300.89 $ | -4330.85 $ | -3.737 $ | -54.3 |
| Anti-scam (todas) | 468 | 14.1 % | 61 % | 13.7 % | -1270.25 $ | -1300.12 $ | -2.778 $ | -21.3 |
| **Anti-scam desde 17/12 17:00** | 449 | 13.6 % | 62 % | 13.6 % | -1248.05 $ | -1277.05 $ | -2.844 $ | -21.8 |
| Rechazadas por anti-scam | 768 | 9.0 % | 79 % | 12.5 % | -3192.81 $ | -3199.66 $ | -4.166 $ | -54.5 |
| **Anti-scam v2 desde 17/12 18:50** | 313 | 13.7 % | 60 % | 13.1 % | -841.55 $ | -862.03 $ | -2.754 $ | -17.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 863 | 9.7 % | 76 % | 13.2 % | -3457.84 $ | -3472.00 $ | -4.023 $ | -53.0 |

Cierres: liquidez desaparecida (rug): 860, stop -30 %: 279, TP hecho; resto al stop: 49, cierre a las 24h: 48

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 143 | 15.4 % | 69 % | -431.55 $ | -442.15 $ | -3.092 $ | -13.7 |
| Azar + anti-scam v1 · plan | 126 | 17.5 % | 68 % | -349.89 $ | -359.98 $ | -2.857 $ | -11.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 550 | 17.8 % | 67 % | -1599.12 $ | -1615.48 $ | -2.937 $ | -21.3 |
| 20 holders + anti-scam v2 · plan | 222 | 15.8 % | 54 % | -516.83 $ | -529.52 $ | -2.385 $ | -11.0 |
| Control sin filtro · plan | 311 | 0.3 % | 97 % | -1269.98 $ | -1287.58 $ | -4.140 $ | -37.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 108

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 95 | 20.0 % | 37 % | -84.89 $ | -91.94 $ | -0.968 $ | -2.9 |
| Copia top semanal · espejo | 101 | 21.8 % | 37 % | -76.49 $ | -84.54 $ | -0.837 $ | -2.5 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 99 | 22.2 % | 38 % | -75.45 $ | -83.25 $ | -0.841 $ | -2.4 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 83 | 18.1 % | 39 % | -88.35 $ | -93.94 $ | -1.132 $ | -3.8 |
| Copia anti-scam v2 · espejo | 90 | 20.0 % | 39 % | -80.95 $ | -87.65 $ | -0.974 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 1455 | 15.3 % | 33 % | -2006.49 $ | -2117.71 $ | -1.455 $ | -12.9 |
| Confluencia (3+ top) · plan | 1708 | 14.6 % | 33 % | -2505.07 $ | -2634.29 $ | -1.542 $ | -15.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): TermiApes (+27 %)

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
| plan actual (−30 %, mitad a 2x) | -3.40 $ · 6 % (nec. 66 %) · t -37.6 · 714 | -1.80 $ · 18 % (nec. 57 %) · t -9.2 · 195 | -2.74 $ · 8 % (nec. 56 %) · t -15.4 · 247 | -1.01 $ · 17 % (nec. 36 %) · t -9.4 · 741 | -1.08 $ · 19 % (nec. 47 %) · t -4.6 · 68 | -3.06 $ · 10 % (nec. 70 %) · t -12.9 · 105 | -2.79 $ · 8 % (nec. 72 %) · t -23.6 · 408 | -0.55 $ · 6 % (nec. 39 %) · t -3.0 · 32 |
| todo a +20 %, stop −30 % | -1.35 $ · 58 % (nec. 87 %) · t -14.2 · 714 | -0.87 $ · 54 % (nec. 82 %) · t -6.7 · 195 | -0.95 $ · 62 % (nec. 85 %) · t -6.6 · 247 | -0.80 $ · 48 % (nec. 78 %) · t -14.5 · 741 | -0.76 $ · 46 % (nec. 77 %) · t -4.8 · 68 | -1.00 $ · 65 % (nec. 88 %) · t -4.5 · 105 | -1.67 $ · 45 % (nec. 85 %) · t -13.5 · 408 | -0.52 $ · 9 % (nec. 60 %) · t -3.1 · 32 |
| todo a +30 %, stop −20 % | -1.60 $ · 46 % (nec. 78 %) · t -15.3 · 714 | -0.92 $ · 40 % (nec. 68 %) · t -6.4 · 195 | -1.00 $ · 50 % (nec. 74 %) · t -6.3 · 247 | -0.82 $ · 29 % (nec. 61 %) · t -15.4 · 741 | -0.74 $ · 28 % (nec. 59 %) · t -5.1 · 68 | -1.13 $ · 53 % (nec. 78 %) · t -4.5 · 105 | -1.65 $ · 38 % (nec. 76 %) · t -12.6 · 408 | -0.55 $ · 6 % (nec. 52 %) · t -3.3 · 32 |
| todo a +50 %, stop −30 % | -2.09 $ · 34 % (nec. 67 %) · t -17.3 · 714 | -1.01 $ · 35 % (nec. 57 %) · t -5.6 · 195 | -1.29 $ · 42 % (nec. 64 %) · t -6.5 · 247 | -0.90 $ · 28 % (nec. 51 %) · t -12.7 · 741 | -0.77 $ · 31 % (nec. 53 %) · t -3.7 · 68 | -1.58 $ · 41 % (nec. 69 %) · t -5.3 · 105 | -1.86 $ · 32 % (nec. 66 %) · t -12.4 · 408 | -0.54 $ · 6 % (nec. 38 %) · t -3.0 · 32 |
| mitad a +30 %, resto a 2x o a 0 % | -2.17 $ · 28 % (nec. 70 %) · t -21.1 · 714 | -1.17 $ · 39 % (nec. 73 %) · t -7.5 · 195 | -1.41 $ · 36 % (nec. 65 %) · t -8.1 · 247 | -0.87 $ · 38 % (nec. 67 %) · t -13.4 · 741 | -0.80 $ · 40 % (nec. 70 %) · t -4.3 · 68 | -1.87 $ · 30 % (nec. 71 %) · t -7.5 · 105 | -1.77 $ · 30 % (nec. 64 %) · t -12.3 · 408 | -0.52 $ · 6 % (nec. 32 %) · t -2.7 · 32 |
| salir a los 30 min (stop −30 %) | -3.87 $ · 5 % (nec. 53 %) · t -39.0 · 714 | -1.63 $ · 14 % (nec. 39 %) · t -6.2 · 195 | -3.37 $ · 6 % (nec. 43 %) · t -15.7 · 247 | -0.73 $ · 18 % (nec. 31 %) · t -4.9 · 741 | -0.57 $ · 28 % (nec. 55 %) · t -3.3 · 68 | -3.48 $ · 7 % (nec. 81 %) · t -15.7 · 105 | -3.61 $ · 5 % (nec. 79 %) · t -34.0 · 408 | -0.52 $ · 0 % · t -3.3 · 32 |
| mitad a 2x, resto trailing 40 % | -3.16 $ · 9 % (nec. 48 %) · t -28.2 · 714 | -1.40 $ · 19 % (nec. 40 %) · t -6.3 · 195 | -2.47 $ · 11 % (nec. 44 %) · t -12.5 · 247 | -0.90 $ · 17 % (nec. 32 %) · t -8.4 · 741 | -1.06 $ · 19 % (nec. 46 %) · t -4.9 · 68 | -3.08 $ · 10 % (nec. 73 %) · t -13.5 · 105 | -2.64 $ · 9 % (nec. 54 %) · t -19.4 · 408 | -0.53 $ · 6 % (nec. 33 %) · t -2.8 · 32 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
