# Prueba en papel del radar

Actualizado: 2026-12-28 14:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2275** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2275 | 13.4 % | 71 % | 15.6 % | -7855.96 $ | -7922.76 $ | -3.483 $ | -62.4 |
| Alertas de explosión | 1510 | 10.7 % | 73 % | 14.1 % | -5660.86 $ | -5702.97 $ | -3.777 $ | -61.9 |
| Momentum | 737 | 17.9 % | 67 % | 19.0 % | -2179.29 $ | -2203.51 $ | -2.990 $ | -26.3 |
| Smart money | 28 | 39.3 % | 60 % | 7.1 % | -15.81 $ | -16.28 $ | -0.581 $ | -1.6 |
| Filtro ENTRAR YA | 140 | 17.9 % | 53 % | 20.7 % | -289.95 $ | -302.20 $ | -2.159 $ | -7.6 |
| Sin filtro ENTRAR YA | 2135 | 13.1 % | 72 % | 15.3 % | -7566.01 $ | -7620.56 $ | -3.569 $ | -63.7 |
| Anti-scam (todas) | 773 | 16.4 % | 58 % | 16.3 % | -1868.61 $ | -1922.10 $ | -2.487 $ | -23.4 |
| **Anti-scam desde 17/12 17:00** | 754 | 16.2 % | 58 % | 16.3 % | -1846.41 $ | -1899.04 $ | -2.519 $ | -23.5 |
| Rechazadas por anti-scam | 1502 | 11.9 % | 79 % | 15.2 % | -5987.35 $ | -6000.66 $ | -3.995 $ | -66.2 |
| **Anti-scam v2 desde 17/12 18:50** | 527 | 15.6 % | 56 % | 14.8 % | -1255.64 $ | -1291.34 $ | -2.450 $ | -18.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 1688 | 12.7 % | 76 % | 16.1 % | -6436.64 $ | -6465.67 $ | -3.830 $ | -64.2 |

Cierres: liquidez desaparecida (rug): 1595, stop -30 %: 489, TP hecho; resto al stop: 101, cierre a las 24h: 90

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 305 | 12.5 % | 71 % | -987.68 $ | -1010.06 $ | -3.312 $ | -23.7 |
| Azar + anti-scam v1 · plan | 280 | 13.6 % | 71 % | -870.17 $ | -891.67 $ | -3.185 $ | -21.5 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1026 | 19.7 % | 61 % | -2602.22 $ | -2638.21 $ | -2.571 $ | -23.4 |
| 20 holders + anti-scam v2 · plan | 434 | 16.4 % | 46 % | -863.85 $ | -891.19 $ | -2.053 $ | -12.0 |
| Control sin filtro · plan | 816 | 0.6 % | 34 % | -3391.72 $ | -3434.42 $ | -4.209 $ | -54.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 16 · confluencia 75

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 233 | 23.2 % | 38 % | -187.70 $ | -203.94 $ | -0.875 $ | -4.2 |
| Copia top semanal · espejo | 225 | 24.0 % | 38 % | -164.05 $ | -179.92 $ | -0.800 $ | -3.3 |
| Copia backtest+ · plan | 26 | 23.1 % | 25 % | -1.83 $ | -3.87 $ | -0.149 $ | -0.2 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 199 | 24.6 % | 43 % | -170.77 $ | -184.42 $ | -0.927 $ | -4.1 |
| Copia con 2+ traders vigilados · plan | 12 | 33.3 % | 39 % | -3.39 $ | -3.94 $ | -0.328 $ | -0.3 |
| Copia anti-scam v2 · plan | 205 | 23.4 % | 39 % | -158.47 $ | -172.29 $ | -0.840 $ | -4.1 |
| Copia anti-scam v2 · espejo | 199 | 24.6 % | 39 % | -139.40 $ | -153.08 $ | -0.769 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 2891 | 15.2 % | 33 % | -3867.33 $ | -4092.30 $ | -1.416 $ | -18.7 |
| Confluencia (3+ top) · plan | 3455 | 15.1 % | 34 % | -4857.80 $ | -5123.56 $ | -1.483 $ | -21.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 15. Con backtest positivo (copia a 60 s, 7 días): nftimm (+13 %)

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
| plan actual (−30 %, mitad a 2x) | -3.08 $ · 9 % (nec. 65 %) · t -50.0 · 1660 | -1.58 $ · 18 % (nec. 55 %) · t -14.3 · 477 | -2.41 $ · 10 % (nec. 53 %) · t -19.7 · 515 | -1.04 $ · 16 % (nec. 37 %) · t -18.6 · 2176 | -0.86 $ · 24 % (nec. 45 %) · t -5.3 · 189 | -2.95 $ · 11 % (nec. 71 %) · t -20.2 · 252 | -2.32 $ · 9 % (nec. 55 %) · t -24.9 · 837 | -0.49 $ · 7 % (nec. 33 %) · t -3.9 · 68 |
| todo a +20 %, stop −30 % | -1.03 $ · 63 % (nec. 86 %) · t -17.7 · 1660 | -0.71 $ · 58 % (nec. 82 %) · t -9.0 · 477 | -0.82 $ · 64 % (nec. 85 %) · t -8.6 · 515 | -0.79 $ · 45 % (nec. 77 %) · t -26.0 · 2176 | -0.67 $ · 49 % (nec. 77 %) · t -6.8 · 189 | -1.08 $ · 61 % (nec. 87 %) · t -7.6 · 252 | -1.36 $ · 48 % (nec. 84 %) · t -16.6 · 837 | -0.50 $ · 10 % (nec. 56 %) · t -4.5 · 68 |
| todo a +30 %, stop −20 % | -1.28 $ · 49 % (nec. 76 %) · t -19.5 · 1660 | -0.74 $ · 41 % (nec. 66 %) · t -9.0 · 477 | -0.87 $ · 51 % (nec. 73 %) · t -8.2 · 515 | -0.75 $ · 30 % (nec. 59 %) · t -25.7 · 2176 | -0.69 $ · 29 % (nec. 58 %) · t -8.1 · 189 | -1.25 $ · 46 % (nec. 76 %) · t -8.0 · 252 | -1.34 $ · 40 % (nec. 74 %) · t -15.3 · 837 | -0.50 $ · 9 % (nec. 46 %) · t -4.4 · 68 |
| todo a +50 %, stop −30 % | -1.82 $ · 37 % (nec. 67 %) · t -23.3 · 1660 | -0.78 $ · 38 % (nec. 56 %) · t -7.1 · 477 | -1.19 $ · 42 % (nec. 64 %) · t -8.8 · 515 | -0.86 $ · 27 % (nec. 49 %) · t -21.7 · 2176 | -0.61 $ · 34 % (nec. 51 %) · t -4.5 · 189 | -1.59 $ · 37 % (nec. 66 %) · t -8.7 · 252 | -1.47 $ · 35 % (nec. 64 %) · t -14.4 · 837 | -0.46 $ · 9 % (nec. 32 %) · t -3.5 · 68 |
| mitad a +30 %, resto a 2x o a 0 % | -1.81 $ · 31 % (nec. 68 %) · t -27.1 · 1660 | -0.89 $ · 44 % (nec. 70 %) · t -9.2 · 477 | -1.15 $ · 40 % (nec. 64 %) · t -9.5 · 515 | -0.85 $ · 36 % (nec. 67 %) · t -23.8 · 2176 | -0.73 $ · 40 % (nec. 66 %) · t -6.1 · 189 | -1.92 $ · 29 % (nec. 75 %) · t -12.8 · 252 | -1.41 $ · 34 % (nec. 63 %) · t -14.2 · 837 | -0.45 $ · 9 % (nec. 31 %) · t -3.4 · 68 |
| salir a los 30 min (stop −30 %) | -3.24 $ · 8 % (nec. 36 %) · t -9.5 · 1660 | -1.50 $ · 16 % (nec. 42 %) · t -10.5 · 477 | -3.21 $ · 8 % (nec. 49 %) · t -22.9 · 515 | -0.83 $ · 16 % (nec. 32 %) · t -12.1 · 2176 | -0.55 $ · 25 % (nec. 45 %) · t -4.1 · 189 | -3.04 $ · 10 % (nec. 82 %) · t -20.5 · 252 | -3.16 $ · 8 % (nec. 61 %) · t -34.3 · 837 | -0.50 $ · 1 % (nec. 74 %) · t -4.9 · 68 |
| mitad a 2x, resto trailing 40 % | -2.65 $ · 12 % (nec. 42 %) · t -14.4 · 1660 | -1.22 $ · 19 % (nec. 39 %) · t -9.3 · 477 | -2.10 $ · 14 % (nec. 44 %) · t -15.1 · 515 | -0.93 $ · 16 % (nec. 32 %) · t -17.0 · 2176 | -0.75 $ · 24 % (nec. 41 %) · t -4.7 · 189 | -2.86 $ · 11 % (nec. 62 %) · t -18.2 · 252 | -2.10 $ · 11 % (nec. 43 %) · t -18.2 · 837 | -0.44 $ · 7 % (nec. 25 %) · t -3.1 · 68 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
