# Prueba en papel del radar

Actualizado: 2026-12-23 02:47 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1218** · abiertas: **26**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1218 | 11.0 % | 71 % | 13.0 % | -4394.18 $ | -4430.22 $ | -3.637 $ | -50.7 |
| Alertas de explosión | 798 | 8.9 % | 73 % | 11.7 % | -3105.39 $ | -3126.75 $ | -3.918 $ | -49.5 |
| Momentum | 408 | 14.7 % | 67 % | 15.9 % | -1272.55 $ | -1287.02 $ | -3.154 $ | -22.1 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 76 | 18.4 % | 50 % | 19.7 % | -160.02 $ | -166.68 $ | -2.193 $ | -4.8 |
| Sin filtro ENTRAR YA | 1142 | 10.5 % | 73 % | 12.5 % | -4234.16 $ | -4263.54 $ | -3.733 $ | -53.7 |
| Anti-scam (todas) | 461 | 14.3 % | 61 % | 13.9 % | -1243.08 $ | -1272.40 $ | -2.760 $ | -20.9 |
| **Anti-scam desde 17/12 17:00** | 442 | 13.8 % | 61 % | 13.8 % | -1220.88 $ | -1249.33 $ | -2.827 $ | -21.3 |
| Rechazadas por anti-scam | 757 | 9.0 % | 79 % | 12.4 % | -3151.09 $ | -3157.82 $ | -4.171 $ | -54.2 |
| **Anti-scam v2 desde 17/12 18:50** | 310 | 13.9 % | 60 % | 13.2 % | -832.11 $ | -852.32 $ | -2.749 $ | -16.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 848 | 9.8 % | 76 % | 13.2 % | -3398.39 $ | -3412.14 $ | -4.024 $ | -52.4 |

Cierres: liquidez desaparecida (rug): 848, stop -30 %: 275, TP hecho; resto al stop: 48, cierre a las 24h: 47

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
| 20 holders · plan | 548 | 17.9 % | 67 % | -1593.76 $ | -1609.99 $ | -2.938 $ | -21.3 |
| 20 holders + anti-scam v2 · plan | 221 | 15.8 % | 54 % | -516.57 $ | -529.14 $ | -2.394 $ | -11.0 |
| Control sin filtro · plan | 305 | 0.3 % | 97 % | -1239.38 $ | -1256.61 $ | -4.120 $ | -37.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 12 · confluencia 115

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 94 | 19.1 % | 38 % | -91.64 $ | -98.47 $ | -1.048 $ | -3.1 |
| Copia top semanal · espejo | 100 | 22.0 % | 37 % | -74.97 $ | -82.90 $ | -0.829 $ | -2.4 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 98 | 22.4 % | 38 % | -73.92 $ | -81.61 $ | -0.833 $ | -2.4 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 82 | 17.1 % | 40 % | -95.09 $ | -100.47 $ | -1.225 $ | -4.3 |
| Copia anti-scam v2 · espejo | 89 | 20.2 % | 40 % | -79.42 $ | -86.02 $ | -0.967 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 1436 | 15.2 % | 33 % | -1983.43 $ | -2093.53 $ | -1.458 $ | -12.8 |
| Confluencia (3+ top) · plan | 1683 | 14.6 % | 33 % | -2465.08 $ | -2592.90 $ | -1.541 $ | -14.9 |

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
| plan actual (−30 %, mitad a 2x) | -3.41 $ · 6 % (nec. 66 %) · t -37.2 · 697 | -1.80 $ · 18 % (nec. 56 %) · t -9.0 · 188 | -2.74 $ · 8 % (nec. 54 %) · t -15.1 · 238 | -1.00 $ · 18 % (nec. 36 %) · t -9.2 · 731 | -1.03 $ · 21 % (nec. 47 %) · t -4.1 · 63 | -3.06 $ · 10 % (nec. 70 %) · t -12.9 · 105 | -2.80 $ · 7 % (nec. 72 %) · t -23.6 · 404 | -0.55 $ · 6 % (nec. 39 %) · t -3.0 · 32 |
| todo a +20 %, stop −30 % | -1.37 $ · 58 % (nec. 87 %) · t -14.2 · 697 | -0.87 $ · 54 % (nec. 82 %) · t -6.5 · 188 | -0.95 $ · 62 % (nec. 85 %) · t -6.5 · 238 | -0.81 $ · 47 % (nec. 78 %) · t -14.5 · 731 | -0.75 $ · 46 % (nec. 77 %) · t -4.5 · 63 | -1.00 $ · 65 % (nec. 88 %) · t -4.5 · 105 | -1.67 $ · 45 % (nec. 85 %) · t -13.4 · 404 | -0.52 $ · 9 % (nec. 60 %) · t -3.1 · 32 |
| todo a +30 %, stop −20 % | -1.64 $ · 45 % (nec. 78 %) · t -15.4 · 697 | -0.93 $ · 39 % (nec. 68 %) · t -6.4 · 188 | -1.02 $ · 50 % (nec. 74 %) · t -6.3 · 238 | -0.83 $ · 29 % (nec. 61 %) · t -15.4 · 731 | -0.76 $ · 27 % (nec. 59 %) · t -5.1 · 63 | -1.13 $ · 53 % (nec. 78 %) · t -4.5 · 105 | -1.65 $ · 38 % (nec. 76 %) · t -12.5 · 404 | -0.55 $ · 6 % (nec. 52 %) · t -3.3 · 32 |
| todo a +50 %, stop −30 % | -2.08 $ · 34 % (nec. 67 %) · t -17.1 · 697 | -1.04 $ · 35 % (nec. 57 %) · t -5.7 · 188 | -1.28 $ · 42 % (nec. 64 %) · t -6.3 · 238 | -0.90 $ · 28 % (nec. 51 %) · t -12.6 · 731 | -0.74 $ · 32 % (nec. 53 %) · t -3.4 · 63 | -1.58 $ · 41 % (nec. 69 %) · t -5.3 · 105 | -1.86 $ · 32 % (nec. 66 %) · t -12.4 · 404 | -0.54 $ · 6 % (nec. 38 %) · t -3.0 · 32 |
| mitad a +30 %, resto a 2x o a 0 % | -2.19 $ · 28 % (nec. 71 %) · t -21.0 · 697 | -1.20 $ · 39 % (nec. 74 %) · t -7.6 · 188 | -1.42 $ · 36 % (nec. 65 %) · t -8.0 · 238 | -0.87 $ · 37 % (nec. 66 %) · t -13.2 · 731 | -0.78 $ · 40 % (nec. 68 %) · t -3.9 · 63 | -1.87 $ · 30 % (nec. 71 %) · t -7.5 · 105 | -1.78 $ · 30 % (nec. 64 %) · t -12.3 · 404 | -0.52 $ · 6 % (nec. 32 %) · t -2.7 · 32 |
| salir a los 30 min (stop −30 %) | -3.87 $ · 5 % (nec. 53 %) · t -38.2 · 697 | -1.56 $ · 15 % (nec. 39 %) · t -5.8 · 188 | -3.35 $ · 6 % (nec. 43 %) · t -15.1 · 238 | -0.73 $ · 18 % (nec. 31 %) · t -4.8 · 731 | -0.57 $ · 29 % (nec. 56 %) · t -3.1 · 63 | -3.48 $ · 7 % (nec. 81 %) · t -15.7 · 105 | -3.62 $ · 5 % (nec. 79 %) · t -34.0 · 404 | -0.52 $ · 0 % · t -3.3 · 32 |
| mitad a 2x, resto trailing 40 % | -3.17 $ · 8 % (nec. 48 %) · t -28.0 · 697 | -1.43 $ · 18 % (nec. 39 %) · t -6.3 · 188 | -2.47 $ · 11 % (nec. 43 %) · t -12.3 · 238 | -0.89 $ · 18 % (nec. 32 %) · t -8.2 · 731 | -1.01 $ · 21 % (nec. 46 %) · t -4.3 · 63 | -3.08 $ · 10 % (nec. 73 %) · t -13.5 · 105 | -2.65 $ · 9 % (nec. 54 %) · t -19.5 · 404 | -0.53 $ · 6 % (nec. 33 %) · t -2.8 · 32 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
