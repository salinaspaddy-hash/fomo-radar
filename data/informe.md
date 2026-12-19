# Prueba en papel del radar

Actualizado: 2026-12-19 23:49 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **551** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 551 | 8.2 % | 72 % | 8.5 % | -2078.90 $ | -2095.91 $ | -3.804 $ | -40.1 |
| Alertas de explosión | 366 | 7.1 % | 74 % | 8.2 % | -1479.79 $ | -1488.98 $ | -4.068 $ | -37.8 |
| Momentum | 176 | 9.7 % | 66 % | 9.7 % | -587.15 $ | -594.76 $ | -3.379 $ | -18.2 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 38 | 7.9 % | 74 % | 7.9 % | -117.97 $ | -120.84 $ | -3.180 $ | -9.9 |
| Sin filtro ENTRAR YA | 513 | 8.2 % | 71 % | 8.6 % | -1960.93 $ | -1975.07 $ | -3.850 $ | -38.9 |
| Anti-scam (todas) | 250 | 11.6 % | 65 % | 10.8 % | -737.04 $ | -751.57 $ | -3.006 $ | -19.3 |
| **Anti-scam desde 17/12 17:00** | 231 | 10.4 % | 68 % | 10.4 % | -714.85 $ | -728.50 $ | -3.154 $ | -20.7 |
| Rechazadas por anti-scam | 301 | 5.3 % | 80 % | 6.6 % | -1341.86 $ | -1344.34 $ | -4.466 $ | -44.2 |
| **Anti-scam v2 desde 17/12 18:50** | 150 | 10.7 % | 70 % | 9.3 % | -472.15 $ | -481.43 $ | -3.210 $ | -17.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 341 | 6.2 % | 74 % | 8.2 % | -1443.08 $ | -1448.72 $ | -4.248 $ | -39.7 |

Cierres: liquidez desaparecida (rug): 358, stop -30 %: 152, cierre a las 24h: 24, TP hecho; resto al stop: 17

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), MISANTHROPIC (+4.52 $, momentum), LAURA (+4.44 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 45 | 20.0 % | 68 % | -119.64 $ | -123.30 $ | -2.740 $ | -6.5 |
| Azar + anti-scam v1 · plan | 38 | 23.7 % | 66 % | -83.94 $ | -87.35 $ | -2.299 $ | -5.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 148 | 20.3 % | 68 % | -448.12 $ | -451.74 $ | -3.052 $ | -9.6 |
| 20 holders + anti-scam v2 · plan | 55 | 14.5 % | 59 % | -163.30 $ | -166.38 $ | -3.025 $ | -6.7 |
| Control sin filtro · plan | 22 | 0.0 % | – | -73.91 $ | -75.21 $ | -3.419 $ | -6.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 13 · confluencia 104

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 16 | 6.2 % | 85 % | -27.31 $ | -28.33 $ | -1.771 $ | -4.6 |
| Copia top semanal · espejo | 15 | 26.7 % | 63 % | -14.00 $ | -14.73 $ | -0.982 $ | -1.9 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 13 | 30.8 % | 66 % | -12.95 $ | -13.45 $ | -1.034 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 14 | 7.1 % | 86 % | -26.46 $ | -27.37 $ | -1.955 $ | -4.8 |
| Copia anti-scam v2 · espejo | 13 | 30.8 % | 66 % | -13.15 $ | -13.77 $ | -1.059 $ | -1.8 |
| Confluencia anti-scam v2 · plan | 568 | 11.8 % | 32 % | -948.26 $ | -992.76 $ | -1.748 $ | -10.2 |
| Confluencia (3+ top) · plan | 664 | 11.9 % | 32 % | -1117.77 $ | -1169.43 $ | -1.761 $ | -10.6 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.04 $ · 9 % (nec. 70 %) · t -22.9 · 296 | -2.05 $ · 14 % (nec. 62 %) · t -12.1 · 167 | -2.46 $ · 10 % (nec. 57 %) · t -9.2 · 81 | -1.12 $ · 15 % (nec. 38 %) · t -9.6 · 374 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.89 $ · 38 % (nec. 57 %) · t -1.4 · 21 | -1.29 $ · 18 % (nec. 41 %) · t -2.0 · 28 | -0.76 $ · 0 % · t -2.3 · 5 |
| todo a +20 %, stop −30 % | -1.10 $ · 60 % (nec. 86 %) · t -8.1 · 296 | -0.51 $ · 66 % (nec. 82 %) · t -3.8 · 167 | -0.82 $ · 59 % (nec. 83 %) · t -3.7 · 81 | -0.78 $ · 45 % (nec. 77 %) · t -10.9 · 374 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.36 $ · 76 % (nec. 86 %) · t -0.9 · 21 | -1.18 $ · 57 % (nec. 86 %) · t -2.5 · 28 | -0.76 $ · 0 % · t -2.3 · 5 |
| todo a +30 %, stop −20 % | -1.47 $ · 41 % (nec. 75 %) · t -9.9 · 296 | -0.70 $ · 44 % (nec. 67 %) · t -4.7 · 167 | -1.08 $ · 38 % (nec. 70 %) · t -4.5 · 81 | -0.70 $ · 31 % (nec. 59 %) · t -10.1 · 374 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.17 $ · 67 % (nec. 72 %) · t -0.4 · 21 | -1.38 $ · 36 % (nec. 73 %) · t -3.0 · 28 | -0.67 $ · 0 % · t -2.6 · 5 |
| todo a +50 %, stop −30 % | -1.99 $ · 29 % (nec. 65 %) · t -11.7 · 296 | -1.08 $ · 34 % (nec. 58 %) · t -5.6 · 167 | -1.67 $ · 27 % (nec. 62 %) · t -5.7 · 81 | -0.83 $ · 27 % (nec. 49 %) · t -8.8 · 374 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.14 $ · 57 % (nec. 60 %) · t -0.3 · 21 | -0.72 $ · 50 % (nec. 64 %) · t -1.3 · 28 | -0.76 $ · 0 % · t -2.3 · 5 |
| mitad a +30 %, resto a 2x o a 0 % | -1.97 $ · 31 % (nec. 77 %) · t -13.6 · 296 | -0.97 $ · 46 % (nec. 75 %) · t -5.9 · 167 | -1.61 $ · 32 % (nec. 77 %) · t -6.6 · 81 | -0.88 $ · 36 % (nec. 69 %) · t -10.7 · 374 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.25 $ · 57 % (nec. 63 %) · t -0.5 · 21 | -0.61 $ · 50 % (nec. 62 %) · t -1.0 · 28 | -0.76 $ · 0 % · t -2.3 · 5 |
| salir a los 30 min (stop −30 %) | -3.15 $ · 9 % (nec. 70 %) · t -22.2 · 296 | -2.07 $ · 14 % (nec. 60 %) · t -10.7 · 167 | -2.46 $ · 7 % (nec. 52 %) · t -8.8 · 81 | -0.63 $ · 15 % (nec. 24 %) · t -2.0 · 374 | -0.10 $ · 0 % · t – · 2 | -1.72 $ · 14 % (nec. 87 %) · t -3.4 · 21 | -2.49 $ · 14 % (nec. 44 %) · t -2.8 · 28 | -0.76 $ · 0 % · t -2.5 · 5 |
| mitad a 2x, resto trailing 40 % | -2.81 $ · 11 % (nec. 54 %) · t -17.6 · 296 | -1.71 $ · 17 % (nec. 45 %) · t -7.9 · 167 | -2.36 $ · 11 % (nec. 52 %) · t -8.4 · 81 | -1.05 $ · 15 % (nec. 35 %) · t -9.4 · 374 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.75 $ · 38 % (nec. 53 %) · t -1.1 · 21 | -1.49 $ · 18 % (nec. 51 %) · t -2.8 · 28 | -0.76 $ · 0 % · t -2.3 · 5 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.36 $ · 1 % (nec. 79 %) · t -30.8 · 138 | -3.64 $ · 0 % · t -7.5 · 14 | -3.87 $ · 0 % · t -13.0 · 43 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.15 $ · 0 % · t -696.6 · 15 | -3.61 $ · 1 % (nec. 74 %) · t -14.3 · 81 | – |
| todo a +20 %, stop −30 % | -1.49 $ · 61 % (nec. 88 %) · t -6.4 · 138 | -2.42 $ · 36 % (nec. 88 %) · t -3.5 · 14 | -1.46 $ · 58 % (nec. 87 %) · t -3.6 · 43 | -5.14 $ · 0 % · t -335.6 · 5 | – | -1.35 $ · 67 % (nec. 90 %) · t -1.9 · 15 | -2.41 $ · 47 % (nec. 89 %) · t -7.5 · 81 | – |
| todo a +30 %, stop −20 % | -2.09 $ · 43 % (nec. 80 %) · t -8.2 · 138 | -2.84 $ · 7 % (nec. 76 %) · t -4.9 · 14 | -1.75 $ · 44 % (nec. 78 %) · t -4.0 · 43 | -5.14 $ · 0 % · t -335.6 · 5 | – | -1.85 $ · 53 % (nec. 83 %) · t -2.3 · 15 | -2.40 $ · 42 % (nec. 81 %) · t -7.0 · 81 | – |
| todo a +50 %, stop −30 % | -2.78 $ · 30 % (nec. 70 %) · t -10.0 · 138 | -2.97 $ · 14 % (nec. 66 %) · t -4.3 · 14 | -2.06 $ · 37 % (nec. 68 %) · t -4.0 · 43 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.72 $ · 20 % (nec. 73 %) · t -4.9 · 15 | -2.26 $ · 40 % (nec. 71 %) · t -5.7 · 81 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.96 $ · 17 % (nec. 70 %) · t -13.6 · 138 | -3.22 $ · 14 % (nec. 96 %) · t -5.7 · 14 | -2.43 $ · 23 % (nec. 65 %) · t -5.5 · 43 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.52 $ · 0 % · t -8.7 · 15 | -2.30 $ · 33 % (nec. 66 %) · t -5.9 · 81 | – |
| salir a los 30 min (stop −30 %) | -4.92 $ · 0 % · t -75.8 · 138 | -4.22 $ · 0 % · t -10.4 · 14 | -4.73 $ · 0 % · t -29.3 · 43 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.15 $ · 0 % · t -696.6 · 15 | -5.07 $ · 0 % · t -124.0 · 81 | – |
| mitad a 2x, resto trailing 40 % | -4.19 $ · 5 % (nec. 57 %) · t -22.2 · 138 | -3.40 $ · 7 % (nec. 57 %) · t -5.3 · 14 | -3.60 $ · 7 % (nec. 53 %) · t -9.0 · 43 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.15 $ · 0 % · t -696.6 · 15 | -3.48 $ · 4 % (nec. 50 %) · t -12.2 · 81 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
