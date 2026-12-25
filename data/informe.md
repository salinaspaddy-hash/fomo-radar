# Prueba en papel del radar

Actualizado: 2026-12-25 21:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1794** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1794 | 12.4 % | 70 % | 14.2 % | -6327.08 $ | -6381.33 $ | -3.557 $ | -58.5 |
| Alertas de explosión | 1170 | 10.0 % | 72 % | 12.9 % | -4440.33 $ | -4474.32 $ | -3.824 $ | -55.5 |
| Momentum | 601 | 16.0 % | 68 % | 16.8 % | -1871.90 $ | -1891.82 $ | -3.148 $ | -27.0 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 121 | 18.2 % | 52 % | 21.5 % | -254.05 $ | -264.66 $ | -2.187 $ | -6.8 |
| Sin filtro ENTRAR YA | 1673 | 12.0 % | 72 % | 13.6 % | -6073.03 $ | -6116.67 $ | -3.656 $ | -60.7 |
| Anti-scam (todas) | 654 | 15.6 % | 59 % | 15.4 % | -1672.30 $ | -1715.95 $ | -2.624 $ | -23.5 |
| **Anti-scam desde 17/12 17:00** | 635 | 15.3 % | 60 % | 15.4 % | -1650.10 $ | -1692.88 $ | -2.666 $ | -23.8 |
| Rechazadas por anti-scam | 1140 | 10.6 % | 79 % | 13.4 % | -4654.78 $ | -4665.39 $ | -4.092 $ | -61.9 |
| **Anti-scam v2 desde 17/12 18:50** | 449 | 15.1 % | 60 % | 14.7 % | -1139.20 $ | -1168.91 $ | -2.603 $ | -19.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 1285 | 11.4 % | 75 % | 14.2 % | -5024.20 $ | -5046.67 $ | -3.927 $ | -59.4 |

Cierres: liquidez desaparecida (rug): 1245, stop -30 %: 406, TP hecho; resto al stop: 76, cierre a las 24h: 67

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 221 | 13.1 % | 71 % | -700.41 $ | -716.60 $ | -3.243 $ | -19.3 |
| Azar + anti-scam v1 · plan | 200 | 14.5 % | 70 % | -603.31 $ | -618.74 $ | -3.094 $ | -17.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 835 | 18.8 % | 65 % | -2266.64 $ | -2293.72 $ | -2.747 $ | -24.5 |
| 20 holders + anti-scam v2 · plan | 349 | 16.0 % | 51 % | -740.46 $ | -761.29 $ | -2.181 $ | -12.4 |
| Control sin filtro · plan | 558 | 0.5 % | 31 % | -2279.77 $ | -2309.67 $ | -4.139 $ | -43.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 16 · confluencia 80

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 139 | 23.7 % | 38 % | -101.01 $ | -112.51 $ | -0.809 $ | -3.0 |
| Copia top semanal · espejo | 141 | 21.3 % | 37 % | -112.23 $ | -123.21 $ | -0.874 $ | -3.1 |
| Copia backtest+ · plan | 8 | 0.0 % | – | -12.84 $ | -13.59 $ | -1.699 $ | -4.8 |
| Copia backtest+ · espejo | 8 | 12.5 % | 38 % | -7.03 $ | -7.69 $ | -0.961 $ | -1.4 |
| Copia resto del top · espejo | 133 | 21.8 % | 37 % | -105.20 $ | -115.52 $ | -0.869 $ | -2.9 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 121 | 22.3 % | 40 % | -103.35 $ | -112.84 $ | -0.933 $ | -3.7 |
| Copia anti-scam v2 · espejo | 123 | 20.3 % | 40 % | -113.79 $ | -122.83 $ | -0.999 $ | -3.8 |
| Confluencia anti-scam v2 · plan | 2246 | 15.5 % | 32 % | -2929.47 $ | -3101.87 $ | -1.381 $ | -15.6 |
| Confluencia (3+ top) · plan | 2665 | 15.3 % | 12 % | +2189.20 $ | +1912.59 $ | +0.718 $ | +0.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 15. Con backtest positivo (copia a 60 s, 7 días): Manmemes (+14 %), TermiApes (+14 %), MINHxDYNASTY (+6 %)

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
| plan actual (−30 %, mitad a 2x) | -3.24 $ · 7 % (nec. 67 %) · t -46.2 · 1182 | -1.73 $ · 18 % (nec. 58 %) · t -13.4 · 349 | -2.61 $ · 9 % (nec. 57 %) · t -19.4 · 394 | -0.99 $ · 17 % (nec. 36 %) · t -14.2 · 1561 | -1.03 $ · 21 % (nec. 48 %) · t -6.0 · 114 | -2.96 $ · 11 % (nec. 71 %) · t -16.5 · 175 | -2.52 $ · 9 % (nec. 63 %) · t -25.6 · 658 | -0.52 $ · 7 % (nec. 39 %) · t -3.5 · 54 |
| todo a +20 %, stop −30 % | -1.20 $ · 60 % (nec. 86 %) · t -16.7 · 1182 | -0.81 $ · 56 % (nec. 82 %) · t -8.5 · 349 | -0.96 $ · 62 % (nec. 85 %) · t -8.5 · 394 | -0.78 $ · 45 % (nec. 77 %) · t -21.7 · 1561 | -0.81 $ · 44 % (nec. 77 %) · t -6.8 · 114 | -0.94 $ · 66 % (nec. 87 %) · t -5.5 · 175 | -1.55 $ · 45 % (nec. 85 %) · t -16.3 · 658 | -0.50 $ · 11 % (nec. 56 %) · t -3.7 · 54 |
| todo a +30 %, stop −20 % | -1.44 $ · 47 % (nec. 77 %) · t -18.2 · 1182 | -0.87 $ · 39 % (nec. 67 %) · t -8.5 · 349 | -1.02 $ · 50 % (nec. 74 %) · t -8.1 · 394 | -0.77 $ · 29 % (nec. 59 %) · t -22.2 · 1561 | -0.71 $ · 29 % (nec. 59 %) · t -6.5 · 114 | -1.07 $ · 51 % (nec. 77 %) · t -5.7 · 175 | -1.53 $ · 38 % (nec. 75 %) · t -15.2 · 658 | -0.51 $ · 9 % (nec. 49 %) · t -3.7 · 54 |
| todo a +50 %, stop −30 % | -1.93 $ · 36 % (nec. 67 %) · t -20.8 · 1182 | -0.90 $ · 37 % (nec. 57 %) · t -6.8 · 349 | -1.30 $ · 41 % (nec. 64 %) · t -8.3 · 394 | -0.86 $ · 27 % (nec. 49 %) · t -18.3 · 1561 | -0.75 $ · 31 % (nec. 52 %) · t -4.6 · 114 | -1.45 $ · 41 % (nec. 67 %) · t -6.5 · 175 | -1.70 $ · 33 % (nec. 65 %) · t -14.6 · 658 | -0.47 $ · 9 % (nec. 34 %) · t -3.0 · 54 |
| mitad a +30 %, resto a 2x o a 0 % | -1.97 $ · 30 % (nec. 69 %) · t -24.7 · 1182 | -1.04 $ · 42 % (nec. 71 %) · t -8.9 · 349 | -1.34 $ · 38 % (nec. 65 %) · t -9.5 · 394 | -0.84 $ · 36 % (nec. 66 %) · t -19.6 · 1561 | -0.79 $ · 38 % (nec. 66 %) · t -5.4 · 114 | -1.81 $ · 31 % (nec. 74 %) · t -9.8 · 175 | -1.60 $ · 31 % (nec. 62 %) · t -14.2 · 658 | -0.48 $ · 9 % (nec. 36 %) · t -3.1 · 54 |
| salir a los 30 min (stop −30 %) | -3.73 $ · 6 % (nec. 56 %) · t -50.0 · 1182 | -1.66 $ · 15 % (nec. 42 %) · t -9.6 · 349 | -3.35 $ · 7 % (nec. 51 %) · t -21.9 · 394 | -0.74 $ · 17 % (nec. 30 %) · t -8.5 · 1561 | -0.43 $ · 28 % (nec. 41 %) · t -2.2 · 114 | -3.15 $ · 10 % (nec. 82 %) · t -17.5 · 175 | -3.35 $ · 7 % (nec. 71 %) · t -36.3 · 658 | -0.54 $ · 0 % · t -4.2 · 54 |
| mitad a 2x, resto trailing 40 % | -2.98 $ · 10 % (nec. 50 %) · t -34.5 · 1182 | -1.33 $ · 19 % (nec. 40 %) · t -8.5 · 349 | -2.30 $ · 13 % (nec. 45 %) · t -14.7 · 394 | -0.90 $ · 17 % (nec. 33 %) · t -13.5 · 1561 | -0.84 $ · 22 % (nec. 40 %) · t -4.2 · 114 | -2.91 $ · 11 % (nec. 66 %) · t -15.6 · 175 | -2.36 $ · 10 % (nec. 51 %) · t -21.2 · 658 | -0.49 $ · 7 % (nec. 32 %) · t -3.1 · 54 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
