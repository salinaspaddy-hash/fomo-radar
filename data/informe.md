# Prueba en papel del radar

Actualizado: 2026-12-22 10:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1092** · abiertas: **16**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1092 | 10.9 % | 70 % | 12.8 % | -3960.31 $ | -3992.39 $ | -3.656 $ | -47.9 |
| Alertas de explosión | 724 | 8.4 % | 73 % | 11.2 % | -2862.40 $ | -2880.70 $ | -3.979 $ | -48.5 |
| Momentum | 357 | 15.7 % | 66 % | 16.5 % | -1080.46 $ | -1094.03 $ | -3.065 $ | -19.5 |
| Smart money | 11 | 18.2 % | 76 % | 0.0 % | -17.45 $ | -17.66 $ | -1.605 $ | -3.2 |
| Filtro ENTRAR YA | 65 | 16.9 % | 47 % | 18.5 % | -143.50 $ | -148.96 $ | -2.292 $ | -4.4 |
| Sin filtro ENTRAR YA | 1027 | 10.5 % | 73 % | 12.5 % | -3816.81 $ | -3843.43 $ | -3.742 $ | -50.9 |
| Anti-scam (todas) | 412 | 14.3 % | 60 % | 13.6 % | -1126.32 $ | -1152.50 $ | -2.797 $ | -19.7 |
| **Anti-scam desde 17/12 17:00** | 393 | 13.7 % | 61 % | 13.5 % | -1104.13 $ | -1129.44 $ | -2.874 $ | -20.1 |
| Rechazadas por anti-scam | 680 | 8.8 % | 78 % | 12.4 % | -2833.98 $ | -2839.89 $ | -4.176 $ | -51.5 |
| **Anti-scam v2 desde 17/12 18:50** | 276 | 13.8 % | 60 % | 12.7 % | -761.94 $ | -779.95 $ | -2.826 $ | -16.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 756 | 9.7 % | 76 % | 13.2 % | -3034.69 $ | -3046.69 $ | -4.030 $ | -49.5 |

Cierres: liquidez desaparecida (rug): 767, stop -30 %: 244, cierre a las 24h: 42, TP hecho; resto al stop: 39

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 123 | 15.4 % | 69 % | -380.26 $ | -389.28 $ | -3.165 $ | -12.9 |
| Azar + anti-scam v1 · plan | 107 | 17.8 % | 68 % | -303.69 $ | -312.22 $ | -2.918 $ | -10.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 455 | 18.7 % | 68 % | -1328.24 $ | -1341.48 $ | -2.948 $ | -19.2 |
| 20 holders + anti-scam v2 · plan | 179 | 17.9 % | 57 % | -415.89 $ | -426.21 $ | -2.381 $ | -9.9 |
| Control sin filtro · plan | 246 | 0.0 % | – | -1003.78 $ | -1017.48 $ | -4.136 $ | -33.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 39 · confluencia 101

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 71 | 14.1 % | 52 % | -110.90 $ | -116.04 $ | -1.634 $ | -6.1 |
| Copia top semanal · espejo | 87 | 25.3 % | 36 % | -42.66 $ | -49.76 $ | -0.572 $ | -1.5 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 85 | 25.9 % | 37 % | -41.61 $ | -48.47 $ | -0.570 $ | -1.4 |
| Copia con 2+ traders vigilados · plan | 1 | 100.0 % | – | +1.56 $ | +1.41 $ | +1.410 $ | – |
| Copia anti-scam v2 · plan | 62 | 11.3 % | 44 % | -99.89 $ | -104.14 $ | -1.680 $ | -5.7 |
| Copia anti-scam v2 · espejo | 78 | 23.1 % | 38 % | -51.69 $ | -57.66 $ | -0.739 $ | -2.2 |
| Confluencia anti-scam v2 · plan | 1228 | 14.7 % | 31 % | -1682.32 $ | -1778.99 $ | -1.449 $ | -11.4 |
| Confluencia (3+ top) · plan | 1433 | 14.1 % | 32 % | -2084.64 $ | -2196.70 $ | -1.533 $ | -13.2 |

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
| plan actual (−30 %, mitad a 2x) | -3.43 $ · 6 % (nec. 65 %) · t -34.0 · 601 | -1.68 $ · 21 % (nec. 56 %) · t -6.9 · 149 | -2.70 $ · 8 % (nec. 53 %) · t -13.0 · 199 | -1.01 $ · 17 % (nec. 34 %) · t -8.0 · 587 | -1.14 $ · 19 % (nec. 46 %) · t -3.1 · 32 | -3.23 $ · 9 % (nec. 69 %) · t -12.5 · 87 | -2.85 $ · 8 % (nec. 72 %) · t -21.2 · 324 | -0.56 $ · 8 % (nec. 40 %) · t -2.6 · 26 |
| todo a +20 %, stop −30 % | -1.39 $ · 59 % (nec. 87 %) · t -13.2 · 601 | -0.81 $ · 58 % (nec. 83 %) · t -5.4 · 149 | -0.89 $ · 64 % (nec. 85 %) · t -5.6 · 199 | -0.82 $ · 47 % (nec. 78 %) · t -13.0 · 587 | -0.84 $ · 44 % (nec. 77 %) · t -3.3 · 32 | -1.04 $ · 64 % (nec. 88 %) · t -4.2 · 87 | -1.64 $ · 47 % (nec. 86 %) · t -11.7 · 324 | -0.61 $ · 8 % (nec. 66 %) · t -3.1 · 26 |
| todo a +30 %, stop −20 % | -1.64 $ · 46 % (nec. 78 %) · t -14.3 · 601 | -0.93 $ · 41 % (nec. 69 %) · t -5.5 · 149 | -0.97 $ · 52 % (nec. 74 %) · t -5.4 · 199 | -0.84 $ · 29 % (nec. 61 %) · t -13.9 · 587 | -0.70 $ · 31 % (nec. 59 %) · t -2.9 · 32 | -1.17 $ · 53 % (nec. 78 %) · t -4.2 · 87 | -1.65 $ · 39 % (nec. 76 %) · t -11.1 · 324 | -0.57 $ · 8 % (nec. 53 %) · t -2.9 · 26 |
| todo a +50 %, stop −30 % | -2.08 $ · 35 % (nec. 68 %) · t -15.6 · 601 | -0.96 $ · 38 % (nec. 58 %) · t -4.5 · 149 | -1.20 $ · 44 % (nec. 65 %) · t -5.4 · 199 | -0.97 $ · 26 % (nec. 51 %) · t -12.3 · 587 | -0.74 $ · 34 % (nec. 56 %) · t -2.3 · 32 | -1.78 $ · 38 % (nec. 69 %) · t -5.4 · 87 | -1.88 $ · 33 % (nec. 67 %) · t -11.1 · 324 | -0.56 $ · 8 % (nec. 39 %) · t -2.5 · 26 |
| mitad a +30 %, resto a 2x o a 0 % | -2.18 $ · 28 % (nec. 70 %) · t -19.2 · 601 | -1.10 $ · 43 % (nec. 73 %) · t -5.9 · 149 | -1.33 $ · 39 % (nec. 66 %) · t -6.7 · 199 | -0.92 $ · 36 % (nec. 67 %) · t -12.5 · 587 | -0.91 $ · 44 % (nec. 82 %) · t -3.6 · 32 | -2.03 $ · 28 % (nec. 73 %) · t -7.7 · 87 | -1.78 $ · 31 % (nec. 65 %) · t -11.0 · 324 | -0.53 $ · 8 % (nec. 33 %) · t -2.3 · 26 |
| salir a los 30 min (stop −30 %) | -3.96 $ · 5 % (nec. 51 %) · t -35.9 · 601 | -1.55 $ · 16 % (nec. 38 %) · t -4.7 · 149 | -3.43 $ · 7 % (nec. 42 %) · t -13.5 · 199 | -0.74 $ · 17 % (nec. 30 %) · t -4.1 · 587 | -0.61 $ · 25 % (nec. 64 %) · t -2.8 · 32 | -3.66 $ · 3 % (nec. 86 %) · t -16.1 · 87 | -3.69 $ · 5 % (nec. 80 %) · t -31.2 · 324 | -0.53 $ · 0 % · t -2.8 · 26 |
| mitad a 2x, resto trailing 40 % | -3.17 $ · 9 % (nec. 47 %) · t -25.2 · 601 | -1.23 $ · 21 % (nec. 39 %) · t -4.5 · 149 | -2.41 $ · 11 % (nec. 42 %) · t -10.5 · 199 | -0.92 $ · 17 % (nec. 31 %) · t -7.3 · 587 | -1.25 $ · 19 % (nec. 53 %) · t -4.2 · 32 | -3.27 $ · 9 % (nec. 75 %) · t -13.4 · 87 | -2.68 $ · 10 % (nec. 55 %) · t -17.2 · 324 | -0.54 $ · 8 % (nec. 34 %) · t -2.3 · 26 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
