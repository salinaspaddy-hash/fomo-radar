# Prueba en papel del radar

Actualizado: 2026-12-26 08:47 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1916** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1916 | 12.4 % | 71 % | 14.1 % | -6779.09 $ | -6837.10 $ | -3.568 $ | -61.2 |
| Alertas de explosión | 1263 | 9.8 % | 72 % | 12.7 % | -4809.03 $ | -4845.69 $ | -3.837 $ | -58.5 |
| Momentum | 630 | 16.3 % | 69 % | 17.0 % | -1955.20 $ | -1976.21 $ | -3.137 $ | -27.6 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 124 | 18.5 % | 53 % | 21.8 % | -255.56 $ | -266.42 $ | -2.149 $ | -6.8 |
| Sin filtro ENTRAR YA | 1792 | 11.9 % | 73 % | 13.6 % | -6523.53 $ | -6570.68 $ | -3.667 $ | -63.5 |
| Anti-scam (todas) | 694 | 15.6 % | 60 % | 15.4 % | -1778.93 $ | -1825.70 $ | -2.631 $ | -24.5 |
| **Anti-scam desde 17/12 17:00** | 675 | 15.3 % | 60 % | 15.4 % | -1756.73 $ | -1802.64 $ | -2.671 $ | -24.8 |
| Rechazadas por anti-scam | 1222 | 10.6 % | 79 % | 13.3 % | -5000.16 $ | -5011.40 $ | -4.101 $ | -64.8 |
| **Anti-scam v2 desde 17/12 18:50** | 474 | 14.8 % | 60 % | 14.3 % | -1211.91 $ | -1243.36 $ | -2.623 $ | -20.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 1382 | 11.5 % | 76 % | 14.3 % | -5403.50 $ | -5427.99 $ | -3.928 $ | -62.0 |

Cierres: liquidez desaparecida (rug): 1334, stop -30 %: 430, TP hecho; resto al stop: 80, cierre a las 24h: 72

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 236 | 13.1 % | 71 % | -756.27 $ | -773.54 $ | -3.278 $ | -20.1 |
| Azar + anti-scam v1 · plan | 214 | 14.5 % | 71 % | -654.06 $ | -670.58 $ | -3.134 $ | -18.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 864 | 18.5 % | 66 % | -2354.03 $ | -2382.12 $ | -2.757 $ | -25.2 |
| 20 holders + anti-scam v2 · plan | 361 | 15.8 % | 51 % | -772.79 $ | -794.49 $ | -2.201 $ | -12.8 |
| Control sin filtro · plan | 605 | 0.7 % | 37 % | -2475.64 $ | -2507.98 $ | -4.145 $ | -45.3 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 20 · confluencia 90

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 149 | 23.5 % | 38 % | -109.60 $ | -121.38 $ | -0.815 $ | -3.2 |
| Copia top semanal · espejo | 148 | 22.3 % | 38 % | -114.07 $ | -125.34 $ | -0.847 $ | -3.1 |
| Copia backtest+ · plan | 9 | 11.1 % | 47 % | -10.92 $ | -11.68 $ | -1.298 $ | -2.5 |
| Copia backtest+ · espejo | 8 | 12.5 % | 38 % | -7.03 $ | -7.69 $ | -0.961 $ | -1.4 |
| Copia resto del top · espejo | 140 | 22.9 % | 38 % | -107.05 $ | -117.65 $ | -0.840 $ | -2.9 |
| Copia con 2+ traders vigilados · plan | 4 | 75.0 % | 31 % | +10.32 $ | +10.01 $ | +2.504 $ | +1.2 |
| Copia anti-scam v2 · plan | 131 | 22.1 % | 40 % | -111.94 $ | -121.71 $ | -0.929 $ | -3.9 |
| Copia anti-scam v2 · espejo | 130 | 21.5 % | 42 % | -115.63 $ | -124.96 $ | -0.961 $ | -3.9 |
| Confluencia anti-scam v2 · plan | 2365 | 15.3 % | 33 % | -3145.94 $ | -3327.87 $ | -1.407 $ | -16.6 |
| Confluencia (3+ top) · plan | 2816 | 15.2 % | 12 % | +1910.11 $ | +1621.60 $ | +0.576 $ | +0.3 |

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
| plan actual (−30 %, mitad a 2x) | -3.23 $ · 7 % (nec. 68 %) · t -48.5 · 1292 | -1.73 $ · 18 % (nec. 58 %) · t -14.3 · 384 | -2.58 $ · 9 % (nec. 57 %) · t -19.9 · 419 | -1.02 $ · 17 % (nec. 36 %) · t -15.5 · 1670 | -0.99 $ · 22 % (nec. 48 %) · t -5.9 · 120 | -2.97 $ · 12 % (nec. 72 %) · t -17.1 · 186 | -2.51 $ · 9 % (nec. 64 %) · t -26.2 · 683 | -0.47 $ · 9 % (nec. 33 %) · t -3.3 · 58 |
| todo a +20 %, stop −30 % | -1.18 $ · 61 % (nec. 87 %) · t -17.3 · 1292 | -0.78 $ · 57 % (nec. 82 %) · t -8.6 · 384 | -0.89 $ · 63 % (nec. 85 %) · t -8.2 · 419 | -0.80 $ · 45 % (nec. 77 %) · t -23.0 · 1670 | -0.80 $ · 43 % (nec. 77 %) · t -7.0 · 120 | -0.95 $ · 66 % (nec. 88 %) · t -5.7 · 186 | -1.54 $ · 45 % (nec. 84 %) · t -16.4 · 683 | -0.49 $ · 12 % (nec. 56 %) · t -3.8 · 58 |
| todo a +30 %, stop −20 % | -1.44 $ · 47 % (nec. 77 %) · t -19.0 · 1292 | -0.81 $ · 41 % (nec. 67 %) · t -8.4 · 384 | -0.95 $ · 51 % (nec. 74 %) · t -7.9 · 419 | -0.78 $ · 29 % (nec. 59 %) · t -23.2 · 1670 | -0.71 $ · 28 % (nec. 58 %) · t -6.8 · 120 | -1.08 $ · 52 % (nec. 77 %) · t -5.9 · 186 | -1.50 $ · 38 % (nec. 75 %) · t -15.2 · 683 | -0.49 $ · 10 % (nec. 47 %) · t -3.7 · 58 |
| todo a +50 %, stop −30 % | -1.96 $ · 35 % (nec. 67 %) · t -22.1 · 1292 | -0.90 $ · 37 % (nec. 57 %) · t -7.2 · 384 | -1.26 $ · 42 % (nec. 64 %) · t -8.4 · 419 | -0.88 $ · 26 % (nec. 49 %) · t -19.5 · 1670 | -0.72 $ · 31 % (nec. 51 %) · t -4.6 · 120 | -1.42 $ · 41 % (nec. 67 %) · t -6.5 · 186 | -1.67 $ · 33 % (nec. 65 %) · t -14.7 · 683 | -0.44 $ · 10 % (nec. 32 %) · t -2.9 · 58 |
| mitad a +30 %, resto a 2x o a 0 % | -1.97 $ · 30 % (nec. 69 %) · t -25.9 · 1292 | -1.01 $ · 42 % (nec. 71 %) · t -9.1 · 384 | -1.27 $ · 39 % (nec. 65 %) · t -9.4 · 419 | -0.86 $ · 36 % (nec. 66 %) · t -20.8 · 1670 | -0.77 $ · 38 % (nec. 65 %) · t -5.4 · 120 | -1.83 $ · 31 % (nec. 75 %) · t -10.4 · 186 | -1.58 $ · 31 % (nec. 62 %) · t -14.4 · 683 | -0.43 $ · 10 % (nec. 32 %) · t -2.8 · 58 |
| salir a los 30 min (stop −30 %) | -3.71 $ · 6 % (nec. 56 %) · t -51.5 · 1292 | -1.66 $ · 15 % (nec. 42 %) · t -10.1 · 384 | -3.34 $ · 7 % (nec. 51 %) · t -22.8 · 419 | -0.77 $ · 17 % (nec. 31 %) · t -9.4 · 1670 | -0.38 $ · 28 % (nec. 39 %) · t -1.9 · 120 | -3.16 $ · 10 % (nec. 82 %) · t -18.2 · 186 | -3.34 $ · 7 % (nec. 72 %) · t -37.0 · 683 | -0.53 $ · 0 % · t -4.5 · 58 |
| mitad a 2x, resto trailing 40 % | -2.97 $ · 10 % (nec. 50 %) · t -36.0 · 1292 | -1.33 $ · 19 % (nec. 40 %) · t -8.9 · 384 | -2.26 $ · 13 % (nec. 45 %) · t -15.0 · 419 | -0.92 $ · 17 % (nec. 32 %) · t -14.1 · 1670 | -0.79 $ · 22 % (nec. 40 %) · t -4.1 · 120 | -2.92 $ · 12 % (nec. 66 %) · t -16.1 · 186 | -2.37 $ · 10 % (nec. 51 %) · t -21.8 · 683 | -0.42 $ · 9 % (nec. 25 %) · t -2.5 · 58 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
