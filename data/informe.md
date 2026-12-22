# Prueba en papel del radar

Actualizado: 2026-12-22 14:35 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1120** · abiertas: **18**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1120 | 10.8 % | 70 % | 12.7 % | -4066.63 $ | -4098.99 $ | -3.660 $ | -48.8 |
| Alertas de explosión | 739 | 8.3 % | 73 % | 11.1 % | -2923.91 $ | -2942.38 $ | -3.982 $ | -49.2 |
| Momentum | 369 | 15.4 % | 66 % | 16.3 % | -1126.48 $ | -1140.16 $ | -3.090 $ | -20.1 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 66 | 16.7 % | 47 % | 18.2 % | -145.29 $ | -150.86 $ | -2.286 $ | -4.5 |
| Sin filtro ENTRAR YA | 1054 | 10.4 % | 73 % | 12.3 % | -3921.34 $ | -3948.13 $ | -3.746 $ | -51.8 |
| Anti-scam (todas) | 418 | 14.1 % | 60 % | 13.4 % | -1141.26 $ | -1167.65 $ | -2.793 $ | -19.9 |
| **Anti-scam desde 17/12 17:00** | 399 | 13.5 % | 61 % | 13.3 % | -1119.06 $ | -1144.58 $ | -2.869 $ | -20.3 |
| Rechazadas por anti-scam | 702 | 8.8 % | 78 % | 12.3 % | -2925.38 $ | -2931.34 $ | -4.176 $ | -52.4 |
| **Anti-scam v2 desde 17/12 18:50** | 281 | 13.5 % | 60 % | 12.5 % | -775.07 $ | -793.19 $ | -2.823 $ | -16.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 779 | 9.6 % | 76 % | 13.1 % | -3127.88 $ | -3140.04 $ | -4.031 $ | -50.3 |

Cierres: liquidez desaparecida (rug): 788, stop -30 %: 250, cierre a las 24h: 43, TP hecho; resto al stop: 39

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
| 20 holders · plan | 476 | 18.3 % | 66 % | -1384.17 $ | -1398.05 $ | -2.937 $ | -19.2 |
| 20 holders + anti-scam v2 · plan | 187 | 17.6 % | 54 % | -428.68 $ | -439.42 $ | -2.350 $ | -9.4 |
| Control sin filtro · plan | 257 | 0.0 % | – | -1038.50 $ | -1052.85 $ | -4.097 $ | -33.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 32 · confluencia 101

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 79 | 13.9 % | 51 % | -121.21 $ | -126.92 $ | -1.607 $ | -6.6 |
| Copia top semanal · espejo | 90 | 24.4 % | 36 % | -50.39 $ | -57.67 $ | -0.641 $ | -1.7 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 88 | 25.0 % | 37 % | -49.34 $ | -56.38 $ | -0.641 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 1 | 100.0 % | – | +1.56 $ | +1.41 $ | +1.410 $ | – |
| Copia anti-scam v2 · plan | 69 | 11.6 % | 44 % | -107.81 $ | -112.54 $ | -1.631 $ | -6.0 |
| Copia anti-scam v2 · espejo | 80 | 22.5 % | 38 % | -57.04 $ | -63.08 $ | -0.788 $ | -2.4 |
| Confluencia anti-scam v2 · plan | 1255 | 15.0 % | 32 % | -1702.40 $ | -1801.14 $ | -1.435 $ | -11.4 |
| Confluencia (3+ top) · plan | 1462 | 14.4 % | 32 % | -2105.60 $ | -2219.98 $ | -1.518 $ | -13.2 |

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
| plan actual (−30 %, mitad a 2x) | -3.44 $ · 6 % (nec. 65 %) · t -34.8 · 621 | -1.71 $ · 20 % (nec. 56 %) · t -7.1 · 152 | -2.73 $ · 8 % (nec. 53 %) · t -13.5 · 205 | -1.00 $ · 17 % (nec. 35 %) · t -8.1 · 612 | -1.21 $ · 17 % (nec. 46 %) · t -3.6 · 35 | -3.18 $ · 9 % (nec. 69 %) · t -12.6 · 90 | -2.84 $ · 8 % (nec. 72 %) · t -21.9 · 342 | -0.54 $ · 7 % (nec. 39 %) · t -2.6 · 28 |
| todo a +20 %, stop −30 % | -1.36 $ · 59 % (nec. 87 %) · t -13.2 · 621 | -0.80 $ · 58 % (nec. 83 %) · t -5.3 · 152 | -0.90 $ · 64 % (nec. 86 %) · t -5.7 · 205 | -0.82 $ · 47 % (nec. 79 %) · t -13.3 · 612 | -0.87 $ · 43 % (nec. 77 %) · t -3.6 · 35 | -1.02 $ · 64 % (nec. 88 %) · t -4.2 · 90 | -1.65 $ · 46 % (nec. 86 %) · t -12.1 · 342 | -0.59 $ · 7 % (nec. 65 %) · t -3.2 · 28 |
| todo a +30 %, stop −20 % | -1.65 $ · 46 % (nec. 78 %) · t -14.6 · 621 | -0.92 $ · 41 % (nec. 69 %) · t -5.6 · 152 | -0.98 $ · 52 % (nec. 75 %) · t -5.6 · 205 | -0.85 $ · 29 % (nec. 61 %) · t -14.2 · 612 | -0.69 $ · 31 % (nec. 59 %) · t -3.0 · 35 | -1.15 $ · 52 % (nec. 78 %) · t -4.2 · 90 | -1.65 $ · 39 % (nec. 76 %) · t -11.5 · 342 | -0.55 $ · 7 % (nec. 52 %) · t -2.9 · 28 |
| todo a +50 %, stop −30 % | -2.08 $ · 35 % (nec. 68 %) · t -15.9 · 621 | -0.95 $ · 38 % (nec. 58 %) · t -4.6 · 152 | -1.19 $ · 44 % (nec. 65 %) · t -5.4 · 205 | -0.97 $ · 26 % (nec. 51 %) · t -12.5 · 612 | -0.73 $ · 34 % (nec. 55 %) · t -2.4 · 35 | -1.75 $ · 38 % (nec. 69 %) · t -5.5 · 90 | -1.89 $ · 33 % (nec. 67 %) · t -11.5 · 342 | -0.53 $ · 7 % (nec. 38 %) · t -2.6 · 28 |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 28 % (nec. 70 %) · t -19.6 · 621 | -1.12 $ · 42 % (nec. 73 %) · t -6.1 · 152 | -1.35 $ · 38 % (nec. 66 %) · t -6.9 · 205 | -0.91 $ · 37 % (nec. 67 %) · t -12.6 · 612 | -0.94 $ · 43 % (nec. 83 %) · t -3.9 · 35 | -2.00 $ · 28 % (nec. 73 %) · t -7.8 · 90 | -1.79 $ · 30 % (nec. 65 %) · t -11.4 · 342 | -0.51 $ · 7 % (nec. 32 %) · t -2.3 · 28 |
| salir a los 30 min (stop −30 %) | -3.96 $ · 5 % (nec. 52 %) · t -36.8 · 621 | -1.57 $ · 16 % (nec. 38 %) · t -4.9 · 152 | -3.46 $ · 6 % (nec. 42 %) · t -14.0 · 205 | -0.72 $ · 18 % (nec. 30 %) · t -4.1 · 612 | -0.61 $ · 26 % (nec. 64 %) · t -3.0 · 35 | -3.53 $ · 6 % (nec. 83 %) · t -15.0 · 90 | -3.67 $ · 5 % (nec. 79 %) · t -31.9 · 342 | -0.51 $ · 0 % · t -2.9 · 28 |
| mitad a 2x, resto trailing 40 % | -3.18 $ · 9 % (nec. 48 %) · t -25.8 · 621 | -1.26 $ · 21 % (nec. 40 %) · t -4.7 · 152 | -2.43 $ · 11 % (nec. 42 %) · t -10.8 · 205 | -0.90 $ · 17 % (nec. 31 %) · t -7.3 · 612 | -1.30 $ · 17 % (nec. 53 %) · t -4.7 · 35 | -3.23 $ · 9 % (nec. 75 %) · t -13.6 · 90 | -2.69 $ · 9 % (nec. 55 %) · t -17.9 · 342 | -0.52 $ · 7 % (nec. 33 %) · t -2.4 · 28 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
