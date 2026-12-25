# Prueba en papel del radar

Actualizado: 2026-12-25 09:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1699** · abiertas: **24**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1699 | 12.4 % | 70 % | 14.2 % | -5968.79 $ | -6020.92 $ | -3.544 $ | -56.5 |
| Alertas de explosión | 1104 | 9.8 % | 72 % | 12.9 % | -4187.67 $ | -4220.17 $ | -3.823 $ | -53.9 |
| Momentum | 572 | 16.1 % | 67 % | 17.0 % | -1766.27 $ | -1785.55 $ | -3.122 $ | -25.9 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 117 | 18.8 % | 52 % | 22.2 % | -236.37 $ | -246.70 $ | -2.109 $ | -6.4 |
| Sin filtro ENTRAR YA | 1582 | 11.9 % | 72 % | 13.6 % | -5732.42 $ | -5774.22 $ | -3.650 $ | -58.8 |
| Anti-scam (todas) | 632 | 15.5 % | 60 % | 15.3 % | -1623.77 $ | -1665.87 $ | -2.636 $ | -23.2 |
| **Anti-scam desde 17/12 17:00** | 613 | 15.2 % | 60 % | 15.3 % | -1601.57 $ | -1642.80 $ | -2.680 $ | -23.5 |
| Rechazadas por anti-scam | 1067 | 10.5 % | 78 % | 13.5 % | -4345.02 $ | -4355.04 $ | -4.082 $ | -59.3 |
| **Anti-scam v2 desde 17/12 18:50** | 431 | 14.8 % | 60 % | 14.4 % | -1098.88 $ | -1127.34 $ | -2.616 $ | -19.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 1208 | 11.4 % | 75 % | 14.4 % | -4706.24 $ | -4727.82 $ | -3.914 $ | -56.8 |

Cierres: liquidez desaparecida (rug): 1173, stop -30 %: 387, TP hecho; resto al stop: 74, cierre a las 24h: 65

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 204 | 13.2 % | 70 % | -641.31 $ | -656.24 $ | -3.217 $ | -18.1 |
| Azar + anti-scam v1 · plan | 183 | 14.8 % | 69 % | -544.20 $ | -558.38 $ | -3.051 $ | -16.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 782 | 18.9 % | 65 % | -2099.07 $ | -2124.45 $ | -2.717 $ | -23.2 |
| 20 holders + anti-scam v2 · plan | 325 | 16.9 % | 51 % | -659.01 $ | -678.37 $ | -2.087 $ | -11.4 |
| Control sin filtro · plan | 516 | 0.6 % | 31 % | -2084.91 $ | -2113.07 $ | -4.095 $ | -40.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 13 · confluencia 90

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 131 | 23.7 % | 38 % | -94.17 $ | -105.04 $ | -0.802 $ | -2.9 |
| Copia top semanal · espejo | 129 | 21.7 % | 38 % | -104.87 $ | -115.15 $ | -0.893 $ | -3.0 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 6 | 16.7 % | 30 % | -2.26 $ | -2.84 $ | -0.473 $ | -0.6 |
| Copia resto del top · espejo | 123 | 22.0 % | 39 % | -102.61 $ | -112.31 $ | -0.913 $ | -3.0 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 115 | 22.6 % | 38 % | -91.08 $ | -100.06 $ | -0.870 $ | -3.3 |
| Copia anti-scam v2 · espejo | 112 | 20.5 % | 42 % | -106.75 $ | -115.21 $ | -1.029 $ | -4.0 |
| Confluencia anti-scam v2 · plan | 2155 | 15.8 % | 32 % | -2762.02 $ | -2927.54 $ | -1.358 $ | -14.8 |
| Confluencia (3+ top) · plan | 2546 | 15.3 % | 12 % | +2375.29 $ | +2107.99 $ | +0.828 $ | +0.4 |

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
| plan actual (−30 %, mitad a 2x) | -3.24 $ · 8 % (nec. 67 %) · t -44.5 · 1106 | -1.76 $ · 18 % (nec. 59 %) · t -13.0 · 329 | -2.61 $ · 9 % (nec. 57 %) · t -18.7 · 374 | -0.96 $ · 17 % (nec. 35 %) · t -13.1 · 1458 | -1.06 $ · 19 % (nec. 46 %) · t -5.7 · 104 | -2.94 $ · 12 % (nec. 70 %) · t -15.4 · 161 | -2.50 $ · 9 % (nec. 64 %) · t -24.8 · 615 | -0.43 $ · 8 % (nec. 36 %) · t -3.5 · 51 |
| todo a +20 %, stop −30 % | -1.20 $ · 60 % (nec. 86 %) · t -16.3 · 1106 | -0.84 $ · 55 % (nec. 82 %) · t -8.4 · 329 | -0.95 $ · 62 % (nec. 85 %) · t -8.2 · 374 | -0.77 $ · 46 % (nec. 77 %) · t -20.8 · 1458 | -0.82 $ · 43 % (nec. 77 %) · t -6.6 · 104 | -0.96 $ · 65 % (nec. 87 %) · t -5.3 · 161 | -1.57 $ · 44 % (nec. 84 %) · t -15.9 · 615 | -0.42 $ · 12 % (nec. 52 %) · t -3.7 · 51 |
| todo a +30 %, stop −20 % | -1.45 $ · 46 % (nec. 77 %) · t -17.7 · 1106 | -0.90 $ · 39 % (nec. 67 %) · t -8.4 · 329 | -0.99 $ · 50 % (nec. 74 %) · t -7.7 · 374 | -0.76 $ · 29 % (nec. 59 %) · t -21.3 · 1458 | -0.76 $ · 27 % (nec. 58 %) · t -6.7 · 104 | -1.04 $ · 53 % (nec. 77 %) · t -5.2 · 161 | -1.52 $ · 37 % (nec. 75 %) · t -14.6 · 615 | -0.43 $ · 10 % (nec. 45 %) · t -3.7 · 51 |
| todo a +50 %, stop −30 % | -1.94 $ · 35 % (nec. 67 %) · t -20.3 · 1106 | -0.95 $ · 36 % (nec. 57 %) · t -6.9 · 329 | -1.30 $ · 41 % (nec. 64 %) · t -8.1 · 374 | -0.85 $ · 27 % (nec. 49 %) · t -17.6 · 1458 | -0.81 $ · 29 % (nec. 52 %) · t -4.8 · 104 | -1.46 $ · 41 % (nec. 68 %) · t -6.2 · 161 | -1.67 $ · 33 % (nec. 65 %) · t -14.0 · 615 | -0.38 $ · 10 % (nec. 31 %) · t -2.8 · 51 |
| mitad a +30 %, resto a 2x o a 0 % | -1.98 $ · 30 % (nec. 69 %) · t -24.1 · 1106 | -1.08 $ · 41 % (nec. 71 %) · t -8.9 · 329 | -1.33 $ · 38 % (nec. 65 %) · t -9.3 · 374 | -0.83 $ · 37 % (nec. 66 %) · t -18.7 · 1458 | -0.84 $ · 37 % (nec. 67 %) · t -5.5 · 104 | -1.77 $ · 32 % (nec. 73 %) · t -9.1 · 161 | -1.59 $ · 31 % (nec. 62 %) · t -13.7 · 615 | -0.39 $ · 10 % (nec. 33 %) · t -2.9 · 51 |
| salir a los 30 min (stop −30 %) | -3.74 $ · 6 % (nec. 56 %) · t -48.2 · 1106 | -1.72 $ · 15 % (nec. 43 %) · t -9.6 · 329 | -3.31 $ · 7 % (nec. 51 %) · t -20.8 · 374 | -0.73 $ · 17 % (nec. 31 %) · t -8.0 · 1458 | -0.51 $ · 26 % (nec. 42 %) · t -2.6 · 104 | -3.18 $ · 10 % (nec. 82 %) · t -17.0 · 161 | -3.33 $ · 7 % (nec. 74 %) · t -35.5 · 615 | -0.46 $ · 0 % · t -4.6 · 51 |
| mitad a 2x, resto trailing 40 % | -2.99 $ · 10 % (nec. 50 %) · t -33.5 · 1106 | -1.36 $ · 19 % (nec. 41 %) · t -8.3 · 329 | -2.29 $ · 13 % (nec. 45 %) · t -14.1 · 374 | -0.88 $ · 17 % (nec. 33 %) · t -12.6 · 1458 | -0.92 $ · 20 % (nec. 41 %) · t -4.6 · 104 | -2.89 $ · 12 % (nec. 65 %) · t -14.6 · 161 | -2.35 $ · 11 % (nec. 52 %) · t -20.8 · 615 | -0.40 $ · 8 % (nec. 29 %) · t -2.9 · 51 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
