# Prueba en papel del radar

Actualizado: 2026-12-26 05:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1888** · abiertas: **26**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1888 | 12.1 % | 71 % | 13.9 % | -6700.11 $ | -6757.29 $ | -3.579 $ | -61.0 |
| Alertas de explosión | 1242 | 9.7 % | 72 % | 12.6 % | -4730.86 $ | -4767.03 $ | -3.838 $ | -58.0 |
| Momentum | 623 | 15.7 % | 68 % | 16.5 % | -1954.40 $ | -1975.06 $ | -3.170 $ | -27.8 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 124 | 18.5 % | 53 % | 21.8 % | -255.56 $ | -266.42 $ | -2.149 $ | -6.8 |
| Sin filtro ENTRAR YA | 1764 | 11.7 % | 73 % | 13.3 % | -6444.55 $ | -6490.87 $ | -3.680 $ | -63.4 |
| Anti-scam (todas) | 686 | 15.3 % | 60 % | 15.2 % | -1774.77 $ | -1820.71 $ | -2.654 $ | -24.6 |
| **Anti-scam desde 17/12 17:00** | 667 | 15.0 % | 60 % | 15.1 % | -1752.57 $ | -1797.64 $ | -2.695 $ | -24.8 |
| Rechazadas por anti-scam | 1202 | 10.3 % | 79 % | 13.1 % | -4925.34 $ | -4936.58 $ | -4.107 $ | -64.5 |
| **Anti-scam v2 desde 17/12 18:50** | 470 | 14.7 % | 60 % | 14.3 % | -1209.14 $ | -1240.26 $ | -2.639 $ | -20.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 1358 | 11.2 % | 76 % | 14.0 % | -5327.29 $ | -5351.28 $ | -3.941 $ | -61.9 |

Cierres: liquidez desaparecida (rug): 1314, stop -30 %: 426, TP hecho; resto al stop: 77, cierre a las 24h: 71

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 231 | 13.0 % | 72 % | -739.95 $ | -756.85 $ | -3.276 $ | -20.1 |
| Azar + anti-scam v1 · plan | 210 | 14.3 % | 71 % | -642.84 $ | -658.99 $ | -3.138 $ | -18.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 856 | 18.7 % | 66 % | -2328.73 $ | -2356.55 $ | -2.753 $ | -25.0 |
| 20 holders + anti-scam v2 · plan | 358 | 15.9 % | 51 % | -763.25 $ | -784.69 $ | -2.192 $ | -12.7 |
| Control sin filtro · plan | 593 | 0.7 % | 37 % | -2428.44 $ | -2460.35 $ | -4.149 $ | -44.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 20 · confluencia 84

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 148 | 23.6 % | 38 % | -107.74 $ | -119.52 $ | -0.808 $ | -3.1 |
| Copia top semanal · espejo | 148 | 22.3 % | 38 % | -114.07 $ | -125.34 $ | -0.847 $ | -3.1 |
| Copia backtest+ · plan | 9 | 11.1 % | 47 % | -10.92 $ | -11.68 $ | -1.298 $ | -2.5 |
| Copia backtest+ · espejo | 8 | 12.5 % | 38 % | -7.03 $ | -7.69 $ | -0.961 $ | -1.4 |
| Copia resto del top · espejo | 140 | 22.9 % | 38 % | -107.05 $ | -117.65 $ | -0.840 $ | -2.9 |
| Copia con 2+ traders vigilados · plan | 4 | 75.0 % | 31 % | +10.32 $ | +10.01 $ | +2.504 $ | +1.2 |
| Copia anti-scam v2 · plan | 130 | 22.3 % | 40 % | -110.07 $ | -119.85 $ | -0.922 $ | -3.9 |
| Copia anti-scam v2 · espejo | 130 | 21.5 % | 42 % | -115.63 $ | -124.96 $ | -0.961 $ | -3.9 |
| Confluencia anti-scam v2 · plan | 2336 | 15.3 % | 32 % | -3103.57 $ | -3283.21 $ | -1.405 $ | -16.4 |
| Confluencia (3+ top) · plan | 2779 | 15.1 % | 12 % | +1970.75 $ | +1685.21 $ | +0.606 $ | +0.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 19. Con backtest positivo (copia a 60 s, 7 días): MINHxDYNASTY (+6 %)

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
| plan actual (−30 %, mitad a 2x) | -3.23 $ · 7 % (nec. 67 %) · t -48.1 · 1271 | -1.74 $ · 18 % (nec. 58 %) · t -14.3 · 381 | -2.60 $ · 9 % (nec. 57 %) · t -19.9 · 414 | -1.01 $ · 17 % (nec. 36 %) · t -15.1 · 1640 | -1.02 $ · 21 % (nec. 48 %) · t -6.1 · 119 | -2.97 $ · 12 % (nec. 72 %) · t -16.9 · 184 | -2.52 $ · 9 % (nec. 64 %) · t -26.0 · 675 | -0.47 $ · 9 % (nec. 33 %) · t -3.1 · 56 |
| todo a +20 %, stop −30 % | -1.20 $ · 61 % (nec. 87 %) · t -17.3 · 1271 | -0.78 $ · 57 % (nec. 82 %) · t -8.6 · 381 | -0.90 $ · 63 % (nec. 85 %) · t -8.2 · 414 | -0.80 $ · 45 % (nec. 77 %) · t -22.7 · 1640 | -0.81 $ · 43 % (nec. 77 %) · t -7.0 · 119 | -0.96 $ · 66 % (nec. 88 %) · t -5.7 · 184 | -1.54 $ · 45 % (nec. 84 %) · t -16.4 · 675 | -0.49 $ · 12 % (nec. 56 %) · t -3.7 · 56 |
| todo a +30 %, stop −20 % | -1.44 $ · 46 % (nec. 77 %) · t -18.9 · 1271 | -0.82 $ · 40 % (nec. 67 %) · t -8.5 · 381 | -0.97 $ · 50 % (nec. 74 %) · t -8.0 · 414 | -0.78 $ · 29 % (nec. 59 %) · t -23.0 · 1640 | -0.71 $ · 29 % (nec. 58 %) · t -6.7 · 119 | -1.09 $ · 52 % (nec. 77 %) · t -5.9 · 184 | -1.51 $ · 38 % (nec. 75 %) · t -15.1 · 675 | -0.49 $ · 11 % (nec. 47 %) · t -3.6 · 56 |
| todo a +50 %, stop −30 % | -1.96 $ · 35 % (nec. 67 %) · t -22.0 · 1271 | -0.90 $ · 37 % (nec. 57 %) · t -7.1 · 381 | -1.28 $ · 42 % (nec. 64 %) · t -8.4 · 414 | -0.88 $ · 26 % (nec. 49 %) · t -19.2 · 1640 | -0.74 $ · 30 % (nec. 51 %) · t -4.7 · 119 | -1.43 $ · 41 % (nec. 68 %) · t -6.5 · 184 | -1.68 $ · 33 % (nec. 65 %) · t -14.6 · 675 | -0.43 $ · 11 % (nec. 32 %) · t -2.8 · 56 |
| mitad a +30 %, resto a 2x o a 0 % | -1.98 $ · 30 % (nec. 69 %) · t -25.9 · 1271 | -1.02 $ · 42 % (nec. 71 %) · t -9.2 · 381 | -1.30 $ · 38 % (nec. 65 %) · t -9.6 · 414 | -0.86 $ · 36 % (nec. 66 %) · t -20.5 · 1640 | -0.78 $ · 37 % (nec. 65 %) · t -5.4 · 119 | -1.83 $ · 32 % (nec. 75 %) · t -10.3 · 184 | -1.58 $ · 31 % (nec. 62 %) · t -14.2 · 675 | -0.43 $ · 11 % (nec. 32 %) · t -2.7 · 56 |
| salir a los 30 min (stop −30 %) | -3.71 $ · 6 % (nec. 56 %) · t -50.8 · 1271 | -1.68 $ · 14 % (nec. 42 %) · t -10.1 · 381 | -3.34 $ · 7 % (nec. 52 %) · t -22.6 · 414 | -0.77 $ · 17 % (nec. 31 %) · t -9.1 · 1640 | -0.38 $ · 28 % (nec. 39 %) · t -1.9 · 119 | -3.16 $ · 10 % (nec. 82 %) · t -18.0 · 184 | -3.35 $ · 7 % (nec. 71 %) · t -36.9 · 675 | -0.54 $ · 0 % · t -4.4 · 56 |
| mitad a 2x, resto trailing 40 % | -2.97 $ · 10 % (nec. 50 %) · t -35.8 · 1271 | -1.34 $ · 19 % (nec. 40 %) · t -8.9 · 381 | -2.29 $ · 13 % (nec. 45 %) · t -15.1 · 414 | -0.90 $ · 17 % (nec. 32 %) · t -13.7 · 1640 | -0.82 $ · 22 % (nec. 40 %) · t -4.2 · 119 | -2.91 $ · 12 % (nec. 66 %) · t -15.9 · 184 | -2.37 $ · 10 % (nec. 51 %) · t -21.6 · 675 | -0.41 $ · 9 % (nec. 25 %) · t -2.4 · 56 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
