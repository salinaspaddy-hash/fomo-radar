# Prueba en papel del radar

Actualizado: 2026-12-22 15:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1134** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1134 | 10.7 % | 70 % | 12.5 % | -4128.23 $ | -4160.86 $ | -3.669 $ | -49.4 |
| Alertas de explosión | 746 | 8.2 % | 73 % | 11.0 % | -2956.80 $ | -2975.37 $ | -3.988 $ | -49.7 |
| Momentum | 376 | 15.2 % | 66 % | 16.0 % | -1155.19 $ | -1169.04 $ | -3.109 $ | -20.6 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 66 | 16.7 % | 47 % | 18.2 % | -145.29 $ | -150.86 $ | -2.286 $ | -4.5 |
| Sin filtro ENTRAR YA | 1068 | 10.3 % | 73 % | 12.2 % | -3982.94 $ | -4010.00 $ | -3.755 $ | -52.5 |
| Anti-scam (todas) | 423 | 13.9 % | 60 % | 13.2 % | -1156.96 $ | -1183.62 $ | -2.798 $ | -20.1 |
| **Anti-scam desde 17/12 17:00** | 404 | 13.4 % | 61 % | 13.1 % | -1134.76 $ | -1160.55 $ | -2.873 $ | -20.6 |
| Rechazadas por anti-scam | 711 | 8.7 % | 79 % | 12.1 % | -2971.28 $ | -2977.24 $ | -4.187 $ | -53.1 |
| **Anti-scam v2 desde 17/12 18:50** | 283 | 13.4 % | 60 % | 12.4 % | -778.28 $ | -796.51 $ | -2.815 $ | -16.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 791 | 9.5 % | 76 % | 12.9 % | -3186.27 $ | -3198.59 $ | -4.044 $ | -51.2 |

Cierres: liquidez desaparecida (rug): 799, stop -30 %: 252, cierre a las 24h: 44, TP hecho; resto al stop: 39

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 125 | 16.0 % | 69 % | -380.42 $ | -389.70 $ | -3.118 $ | -12.8 |
| Azar + anti-scam v1 · plan | 109 | 18.3 % | 68 % | -303.85 $ | -312.63 $ | -2.868 $ | -10.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 482 | 18.0 % | 66 % | -1408.35 $ | -1422.43 $ | -2.951 $ | -19.5 |
| 20 holders + anti-scam v2 · plan | 191 | 17.3 % | 54 % | -442.65 $ | -453.60 $ | -2.375 $ | -9.7 |
| Control sin filtro · plan | 263 | 0.0 % | – | -1062.63 $ | -1077.38 $ | -4.096 $ | -34.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 30 · confluencia 100

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 81 | 14.8 % | 50 % | -118.88 $ | -124.87 $ | -1.542 $ | -6.3 |
| Copia top semanal · espejo | 90 | 24.4 % | 36 % | -50.39 $ | -57.67 $ | -0.641 $ | -1.7 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 88 | 25.0 % | 37 % | -49.34 $ | -56.38 $ | -0.641 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 1 | 100.0 % | – | +1.56 $ | +1.41 $ | +1.410 $ | – |
| Copia anti-scam v2 · plan | 71 | 12.7 % | 44 % | -105.48 $ | -110.50 $ | -1.556 $ | -5.7 |
| Copia anti-scam v2 · espejo | 80 | 22.5 % | 38 % | -57.04 $ | -63.08 $ | -0.788 $ | -2.4 |
| Confluencia anti-scam v2 · plan | 1265 | 15.0 % | 32 % | -1716.99 $ | -1816.37 $ | -1.436 $ | -11.5 |
| Confluencia (3+ top) · plan | 1474 | 14.4 % | 32 % | -2124.06 $ | -2239.28 $ | -1.519 $ | -13.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.46 $ · 6 % (nec. 65 %) · t -35.5 · 630 | -1.75 $ · 20 % (nec. 56 %) · t -7.4 · 154 | -2.76 $ · 8 % (nec. 53 %) · t -13.8 · 208 | -1.00 $ · 17 % (nec. 35 %) · t -8.1 · 617 | -1.22 $ · 17 % (nec. 46 %) · t -3.7 · 36 | -3.18 $ · 9 % (nec. 69 %) · t -12.6 · 90 | -2.85 $ · 8 % (nec. 72 %) · t -22.1 · 347 | -0.54 $ · 7 % (nec. 39 %) · t -2.6 · 28 |
| todo a +20 %, stop −30 % | -1.39 $ · 59 % (nec. 87 %) · t -13.5 · 630 | -0.82 $ · 58 % (nec. 83 %) · t -5.4 · 154 | -0.94 $ · 64 % (nec. 86 %) · t -5.9 · 208 | -0.82 $ · 47 % (nec. 79 %) · t -13.4 · 617 | -0.82 $ · 44 % (nec. 77 %) · t -3.5 · 36 | -1.02 $ · 64 % (nec. 88 %) · t -4.2 · 90 | -1.66 $ · 46 % (nec. 86 %) · t -12.2 · 347 | -0.59 $ · 7 % (nec. 65 %) · t -3.2 · 28 |
| todo a +30 %, stop −20 % | -1.67 $ · 45 % (nec. 78 %) · t -14.8 · 630 | -0.94 $ · 41 % (nec. 69 %) · t -5.6 · 154 | -0.99 $ · 51 % (nec. 75 %) · t -5.7 · 208 | -0.85 $ · 29 % (nec. 61 %) · t -14.3 · 617 | -0.71 $ · 31 % (nec. 59 %) · t -3.2 · 36 | -1.15 $ · 52 % (nec. 78 %) · t -4.2 · 90 | -1.67 $ · 38 % (nec. 76 %) · t -11.7 · 347 | -0.55 $ · 7 % (nec. 52 %) · t -2.9 · 28 |
| todo a +50 %, stop −30 % | -2.11 $ · 35 % (nec. 68 %) · t -16.3 · 630 | -1.01 $ · 37 % (nec. 58 %) · t -4.8 · 154 | -1.25 $ · 44 % (nec. 65 %) · t -5.7 · 208 | -0.97 $ · 26 % (nec. 51 %) · t -12.5 · 617 | -0.76 $ · 33 % (nec. 55 %) · t -2.5 · 36 | -1.75 $ · 38 % (nec. 69 %) · t -5.5 · 90 | -1.91 $ · 33 % (nec. 67 %) · t -11.7 · 347 | -0.53 $ · 7 % (nec. 38 %) · t -2.6 · 28 |
| mitad a +30 %, resto a 2x o a 0 % | -2.23 $ · 28 % (nec. 71 %) · t -20.0 · 630 | -1.15 $ · 42 % (nec. 73 %) · t -6.3 · 154 | -1.39 $ · 38 % (nec. 66 %) · t -7.2 · 208 | -0.91 $ · 37 % (nec. 67 %) · t -12.6 · 617 | -0.96 $ · 42 % (nec. 82 %) · t -4.1 · 36 | -2.00 $ · 28 % (nec. 73 %) · t -7.8 · 90 | -1.81 $ · 30 % (nec. 65 %) · t -11.5 · 347 | -0.51 $ · 7 % (nec. 32 %) · t -2.3 · 28 |
| salir a los 30 min (stop −30 %) | -3.98 $ · 5 % (nec. 52 %) · t -37.4 · 630 | -1.61 $ · 16 % (nec. 38 %) · t -5.0 · 154 | -3.48 $ · 6 % (nec. 42 %) · t -14.2 · 208 | -0.72 $ · 18 % (nec. 30 %) · t -4.1 · 617 | -0.59 $ · 28 % (nec. 66 %) · t -3.0 · 36 | -3.53 $ · 6 % (nec. 83 %) · t -15.0 · 90 | -3.68 $ · 5 % (nec. 79 %) · t -32.3 · 347 | -0.51 $ · 0 % · t -2.9 · 28 |
| mitad a 2x, resto trailing 40 % | -3.20 $ · 9 % (nec. 48 %) · t -26.4 · 630 | -1.31 $ · 21 % (nec. 40 %) · t -4.9 · 154 | -2.47 $ · 11 % (nec. 43 %) · t -11.1 · 208 | -0.90 $ · 17 % (nec. 31 %) · t -7.4 · 617 | -1.32 $ · 17 % (nec. 53 %) · t -4.9 · 36 | -3.23 $ · 9 % (nec. 75 %) · t -13.6 · 90 | -2.70 $ · 9 % (nec. 55 %) · t -18.1 · 347 | -0.52 $ · 7 % (nec. 33 %) · t -2.4 · 28 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
