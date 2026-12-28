# Prueba en papel del radar

Actualizado: 2026-12-28 20:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2305** · abiertas: **28**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2305 | 13.5 % | 71 % | 15.8 % | -7936.66 $ | -8004.54 $ | -3.473 $ | -62.6 |
| Alertas de explosión | 1526 | 10.9 % | 74 % | 14.4 % | -5705.44 $ | -5747.96 $ | -3.767 $ | -61.9 |
| Momentum | 750 | 17.9 % | 67 % | 19.1 % | -2213.66 $ | -2238.56 $ | -2.985 $ | -26.6 |
| Smart money | 29 | 37.9 % | 60 % | 6.9 % | -17.56 $ | -18.03 $ | -0.622 $ | -1.8 |
| Filtro ENTRAR YA | 140 | 17.9 % | 53 % | 20.7 % | -289.95 $ | -302.20 $ | -2.159 $ | -7.6 |
| Sin filtro ENTRAR YA | 2165 | 13.2 % | 72 % | 15.5 % | -7646.72 $ | -7702.34 $ | -3.558 $ | -64.0 |
| Anti-scam (todas) | 781 | 16.4 % | 58 % | 16.3 % | -1885.50 $ | -1939.49 $ | -2.483 $ | -23.6 |
| **Anti-scam desde 17/12 17:00** | 762 | 16.1 % | 58 % | 16.3 % | -1863.30 $ | -1916.42 $ | -2.515 $ | -23.7 |
| Rechazadas por anti-scam | 1524 | 12.0 % | 79 % | 15.6 % | -6051.17 $ | -6065.05 $ | -3.980 $ | -66.2 |
| **Anti-scam v2 desde 17/12 18:50** | 533 | 15.6 % | 56 % | 14.8 % | -1265.72 $ | -1301.75 $ | -2.442 $ | -18.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 1712 | 12.9 % | 77 % | 16.4 % | -6507.27 $ | -6537.04 $ | -3.818 $ | -64.4 |

Cierres: liquidez desaparecida (rug): 1614, stop -30 %: 497, TP hecho; resto al stop: 104, cierre a las 24h: 90

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 309 | 12.3 % | 71 % | -1001.63 $ | -1024.24 $ | -3.315 $ | -24.0 |
| Azar + anti-scam v1 · plan | 284 | 13.4 % | 71 % | -884.12 $ | -905.85 $ | -3.190 $ | -21.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1049 | 19.4 % | 61 % | -2662.60 $ | -2699.50 $ | -2.573 $ | -23.9 |
| 20 holders + anti-scam v2 · plan | 445 | 16.0 % | 46 % | -890.82 $ | -919.00 $ | -2.065 $ | -12.3 |
| Control sin filtro · plan | 837 | 0.6 % | 34 % | -3480.29 $ | -3523.92 $ | -4.210 $ | -55.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 20 · confluencia 97

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 234 | 23.1 % | 39 % | -190.74 $ | -207.07 $ | -0.885 $ | -4.3 |
| Copia top semanal · espejo | 230 | 23.9 % | 39 % | -176.08 $ | -192.23 $ | -0.836 $ | -3.5 |
| Copia backtest+ · plan | 26 | 23.1 % | 25 % | -1.83 $ | -3.87 $ | -0.149 $ | -0.2 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 204 | 24.5 % | 44 % | -182.80 $ | -196.74 $ | -0.964 $ | -4.4 |
| Copia con 2+ traders vigilados · plan | 12 | 33.3 % | 39 % | -3.39 $ | -3.94 $ | -0.328 $ | -0.3 |
| Copia anti-scam v2 · plan | 206 | 23.3 % | 39 % | -161.51 $ | -175.42 $ | -0.852 $ | -4.2 |
| Copia anti-scam v2 · espejo | 203 | 24.6 % | 40 % | -146.32 $ | -160.23 $ | -0.789 $ | -3.3 |
| Confluencia anti-scam v2 · plan | 2944 | 15.1 % | 33 % | -3974.38 $ | -4202.48 $ | -1.427 $ | -19.1 |
| Confluencia (3+ top) · plan | 3515 | 15.0 % | 34 % | -4984.99 $ | -5254.15 $ | -1.495 $ | -22.3 |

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
| plan actual (−30 %, mitad a 2x) | -3.04 $ · 9 % (nec. 66 %) · t -49.8 · 1692 | -1.58 $ · 18 % (nec. 55 %) · t -14.4 · 483 | -2.40 $ · 10 % (nec. 54 %) · t -19.8 · 524 | -1.04 $ · 16 % (nec. 37 %) · t -18.9 · 2216 | -0.88 $ · 23 % (nec. 45 %) · t -5.5 · 192 | -2.95 $ · 11 % (nec. 71 %) · t -20.5 · 256 | -2.30 $ · 10 % (nec. 56 %) · t -25.2 · 863 | -0.49 $ · 7 % (nec. 33 %) · t -3.9 · 68 |
| todo a +20 %, stop −30 % | -1.02 $ · 63 % (nec. 86 %) · t -17.8 · 1692 | -0.70 $ · 58 % (nec. 82 %) · t -9.0 · 483 | -0.82 $ · 64 % (nec. 85 %) · t -8.7 · 524 | -0.79 $ · 45 % (nec. 77 %) · t -26.3 · 2216 | -0.68 $ · 49 % (nec. 77 %) · t -7.0 · 192 | -1.10 $ · 60 % (nec. 87 %) · t -7.7 · 256 | -1.35 $ · 48 % (nec. 84 %) · t -16.7 · 863 | -0.50 $ · 10 % (nec. 56 %) · t -4.5 · 68 |
| todo a +30 %, stop −20 % | -1.26 $ · 49 % (nec. 76 %) · t -19.5 · 1692 | -0.73 $ · 41 % (nec. 66 %) · t -9.0 · 483 | -0.86 $ · 51 % (nec. 73 %) · t -8.3 · 524 | -0.75 $ · 30 % (nec. 59 %) · t -26.0 · 2216 | -0.69 $ · 29 % (nec. 58 %) · t -8.1 · 192 | -1.26 $ · 46 % (nec. 76 %) · t -8.1 · 256 | -1.33 $ · 40 % (nec. 74 %) · t -15.5 · 863 | -0.50 $ · 9 % (nec. 46 %) · t -4.4 · 68 |
| todo a +50 %, stop −30 % | -1.78 $ · 37 % (nec. 67 %) · t -23.1 · 1692 | -0.76 $ · 38 % (nec. 55 %) · t -7.0 · 483 | -1.18 $ · 43 % (nec. 64 %) · t -8.9 · 524 | -0.85 $ · 27 % (nec. 49 %) · t -21.9 · 2216 | -0.61 $ · 34 % (nec. 51 %) · t -4.5 · 192 | -1.62 $ · 36 % (nec. 66 %) · t -8.9 · 256 | -1.46 $ · 35 % (nec. 64 %) · t -14.5 · 863 | -0.46 $ · 9 % (nec. 32 %) · t -3.5 · 68 |
| mitad a +30 %, resto a 2x o a 0 % | -1.79 $ · 32 % (nec. 68 %) · t -26.9 · 1692 | -0.88 $ · 45 % (nec. 70 %) · t -9.2 · 483 | -1.14 $ · 41 % (nec. 64 %) · t -9.5 · 524 | -0.85 $ · 36 % (nec. 67 %) · t -24.1 · 2216 | -0.73 $ · 40 % (nec. 66 %) · t -6.2 · 192 | -1.94 $ · 29 % (nec. 75 %) · t -13.1 · 256 | -1.39 $ · 34 % (nec. 62 %) · t -14.3 · 863 | -0.45 $ · 9 % (nec. 31 %) · t -3.4 · 68 |
| salir a los 30 min (stop −30 %) | +16.76 $ · 8 % (nec. 2 %) · t +0.8 · 1692 | -1.51 $ · 16 % (nec. 42 %) · t -10.7 · 483 | +61.33 $ · 8 % (nec. 0 %) · t +1.0 · 524 | -0.82 $ · 16 % (nec. 32 %) · t -12.0 · 2216 | -0.56 $ · 26 % (nec. 45 %) · t -4.2 · 192 | -3.03 $ · 9 % (nec. 82 %) · t -20.6 · 256 | -3.14 $ · 8 % (nec. 62 %) · t -34.7 · 863 | -0.50 $ · 1 % (nec. 74 %) · t -4.9 · 68 |
| mitad a 2x, resto trailing 40 % | +3.20 $ · 12 % (nec. 6 %) · t +0.5 · 1692 | -1.22 $ · 19 % (nec. 39 %) · t -9.4 · 483 | +16.69 $ · 15 % (nec. 2 %) · t +0.9 · 524 | -0.93 $ · 16 % (nec. 32 %) · t -17.0 · 2216 | -0.77 $ · 24 % (nec. 41 %) · t -4.9 · 192 | -2.88 $ · 11 % (nec. 62 %) · t -18.5 · 256 | -2.09 $ · 11 % (nec. 43 %) · t -18.5 · 863 | -0.44 $ · 7 % (nec. 25 %) · t -3.1 · 68 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
