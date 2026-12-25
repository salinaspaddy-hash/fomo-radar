# Prueba en papel del radar

Actualizado: 2026-12-25 08:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1691** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1691 | 12.4 % | 70 % | 14.2 % | -5933.95 $ | -5986.00 $ | -3.540 $ | -56.2 |
| Alertas de explosión | 1100 | 9.8 % | 72 % | 12.9 % | -4167.27 $ | -4199.77 $ | -3.818 $ | -53.7 |
| Momentum | 568 | 16.0 % | 67 % | 16.9 % | -1751.82 $ | -1771.04 $ | -3.118 $ | -25.7 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 117 | 18.8 % | 52 % | 22.2 % | -236.37 $ | -246.70 $ | -2.109 $ | -6.4 |
| Sin filtro ENTRAR YA | 1574 | 11.9 % | 72 % | 13.6 % | -5697.58 $ | -5739.31 $ | -3.646 $ | -58.5 |
| Anti-scam (todas) | 630 | 15.6 % | 60 % | 15.4 % | -1614.11 $ | -1656.14 $ | -2.629 $ | -23.1 |
| **Anti-scam desde 17/12 17:00** | 611 | 15.2 % | 60 % | 15.4 % | -1591.91 $ | -1633.07 $ | -2.673 $ | -23.4 |
| Rechazadas por anti-scam | 1061 | 10.5 % | 78 % | 13.5 % | -4319.84 $ | -4329.86 $ | -4.081 $ | -59.1 |
| **Anti-scam v2 desde 17/12 18:50** | 430 | 14.9 % | 60 % | 14.4 % | -1094.31 $ | -1122.70 $ | -2.611 $ | -19.2 |
| Rechazadas por v2 (desde 17/12 18:50) | 1201 | 11.4 % | 74 % | 14.4 % | -4675.96 $ | -4697.54 $ | -3.911 $ | -56.6 |

Cierres: liquidez desaparecida (rug): 1166, stop -30 %: 386, TP hecho; resto al stop: 74, cierre a las 24h: 65

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 202 | 13.4 % | 70 % | -634.41 $ | -649.18 $ | -3.214 $ | -17.9 |
| Azar + anti-scam v1 · plan | 181 | 14.9 % | 69 % | -537.30 $ | -551.32 $ | -3.046 $ | -15.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 775 | 19.0 % | 65 % | -2077.10 $ | -2102.30 $ | -2.713 $ | -23.1 |
| 20 holders + anti-scam v2 · plan | 320 | 16.9 % | 50 % | -647.23 $ | -666.49 $ | -2.083 $ | -11.2 |
| Control sin filtro · plan | 511 | 0.6 % | 31 % | -2074.38 $ | -2102.28 $ | -4.114 $ | -40.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 15 · confluencia 88

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 130 | 23.8 % | 38 % | -92.47 $ | -103.22 $ | -0.794 $ | -2.8 |
| Copia top semanal · espejo | 128 | 21.9 % | 38 % | -101.03 $ | -111.31 $ | -0.870 $ | -3.0 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 6 | 16.7 % | 30 % | -2.26 $ | -2.84 $ | -0.473 $ | -0.6 |
| Copia resto del top · espejo | 122 | 22.1 % | 38 % | -98.77 $ | -108.47 $ | -0.889 $ | -2.9 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 114 | 22.8 % | 38 % | -89.37 $ | -98.25 $ | -0.862 $ | -3.3 |
| Copia anti-scam v2 · espejo | 111 | 20.7 % | 42 % | -102.91 $ | -111.37 $ | -1.003 $ | -3.9 |
| Confluencia anti-scam v2 · plan | 2142 | 15.7 % | 32 % | -2738.46 $ | -2903.08 $ | -1.355 $ | -14.7 |
| Confluencia (3+ top) · plan | 2529 | 15.2 % | 12 % | +2394.46 $ | +2128.38 $ | +0.842 $ | +0.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 11. Con backtest positivo (copia a 60 s, 7 días): Crypton_on_x (+7 %), StereoxxxX (+1 %)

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
| plan actual (−30 %, mitad a 2x) | -3.24 $ · 7 % (nec. 67 %) · t -44.3 · 1097 | -1.75 $ · 18 % (nec. 59 %) · t -12.9 · 327 | -2.60 $ · 9 % (nec. 57 %) · t -18.5 · 370 | -0.96 $ · 17 % (nec. 35 %) · t -13.0 · 1442 | -1.06 $ · 19 % (nec. 45 %) · t -5.7 · 101 | -2.93 $ · 12 % (nec. 70 %) · t -15.3 · 160 | -2.50 $ · 9 % (nec. 64 %) · t -24.7 · 611 | -0.44 $ · 8 % (nec. 36 %) · t -3.5 · 50 |
| todo a +20 %, stop −30 % | -1.21 $ · 60 % (nec. 86 %) · t -16.2 · 1097 | -0.82 $ · 56 % (nec. 82 %) · t -8.3 · 327 | -0.93 $ · 62 % (nec. 85 %) · t -8.0 · 370 | -0.78 $ · 46 % (nec. 77 %) · t -20.8 · 1442 | -0.81 $ · 44 % (nec. 77 %) · t -6.4 · 101 | -0.93 $ · 66 % (nec. 87 %) · t -5.2 · 160 | -1.58 $ · 44 % (nec. 85 %) · t -15.9 · 611 | -0.42 $ · 12 % (nec. 53 %) · t -3.7 · 50 |
| todo a +30 %, stop −20 % | -1.46 $ · 46 % (nec. 77 %) · t -17.7 · 1097 | -0.89 $ · 39 % (nec. 67 %) · t -8.3 · 327 | -0.98 $ · 50 % (nec. 74 %) · t -7.6 · 370 | -0.77 $ · 29 % (nec. 59 %) · t -21.2 · 1442 | -0.76 $ · 27 % (nec. 58 %) · t -6.7 · 101 | -1.01 $ · 53 % (nec. 77 %) · t -5.1 · 160 | -1.52 $ · 37 % (nec. 75 %) · t -14.6 · 611 | -0.43 $ · 10 % (nec. 45 %) · t -3.7 · 50 |
| todo a +50 %, stop −30 % | -1.94 $ · 35 % (nec. 67 %) · t -20.1 · 1097 | -0.93 $ · 36 % (nec. 57 %) · t -6.8 · 327 | -1.29 $ · 41 % (nec. 64 %) · t -8.0 · 370 | -0.85 $ · 27 % (nec. 49 %) · t -17.6 · 1442 | -0.82 $ · 29 % (nec. 52 %) · t -4.8 · 101 | -1.44 $ · 41 % (nec. 67 %) · t -6.1 · 160 | -1.67 $ · 33 % (nec. 65 %) · t -13.9 · 611 | -0.39 $ · 10 % (nec. 31 %) · t -2.8 · 50 |
| mitad a +30 %, resto a 2x o a 0 % | -1.98 $ · 30 % (nec. 69 %) · t -23.9 · 1097 | -1.06 $ · 42 % (nec. 71 %) · t -8.8 · 327 | -1.32 $ · 38 % (nec. 65 %) · t -9.2 · 370 | -0.83 $ · 37 % (nec. 65 %) · t -18.6 · 1442 | -0.85 $ · 37 % (nec. 68 %) · t -5.6 · 101 | -1.75 $ · 32 % (nec. 73 %) · t -9.0 · 160 | -1.59 $ · 31 % (nec. 62 %) · t -13.6 · 611 | -0.40 $ · 10 % (nec. 33 %) · t -2.8 · 50 |
| salir a los 30 min (stop −30 %) | -3.74 $ · 6 % (nec. 56 %) · t -47.9 · 1097 | -1.71 $ · 15 % (nec. 43 %) · t -9.5 · 327 | -3.31 $ · 7 % (nec. 50 %) · t -20.5 · 370 | -0.73 $ · 17 % (nec. 30 %) · t -7.9 · 1442 | -0.55 $ · 26 % (nec. 44 %) · t -3.0 · 101 | -3.17 $ · 10 % (nec. 82 %) · t -16.9 · 160 | -3.33 $ · 7 % (nec. 74 %) · t -35.4 · 611 | -0.46 $ · 0 % · t -4.6 · 50 |
| mitad a 2x, resto trailing 40 % | -2.98 $ · 10 % (nec. 50 %) · t -33.3 · 1097 | -1.34 $ · 20 % (nec. 41 %) · t -8.2 · 327 | -2.28 $ · 13 % (nec. 45 %) · t -13.9 · 370 | -0.88 $ · 17 % (nec. 32 %) · t -12.6 · 1442 | -0.95 $ · 20 % (nec. 41 %) · t -4.7 · 101 | -2.88 $ · 12 % (nec. 65 %) · t -14.4 · 160 | -2.35 $ · 11 % (nec. 52 %) · t -20.7 · 611 | -0.41 $ · 8 % (nec. 29 %) · t -2.9 · 50 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
