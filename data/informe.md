# Prueba en papel del radar

Actualizado: 2026-12-26 22:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2015** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2015 | 12.7 % | 70 % | 14.4 % | -7076.52 $ | -7137.23 $ | -3.542 $ | -60.0 |
| Alertas de explosión | 1332 | 9.8 % | 72 % | 12.8 % | -5085.04 $ | -5123.21 $ | -3.846 $ | -60.4 |
| Momentum | 658 | 17.2 % | 66 % | 17.9 % | -1976.72 $ | -1998.91 $ | -3.038 $ | -25.1 |
| Smart money | 25 | 44.0 % | 64 % | 8.0 % | -14.77 $ | -15.11 $ | -0.604 $ | -1.5 |
| Filtro ENTRAR YA | 128 | 19.5 % | 53 % | 22.7 % | -256.12 $ | -267.49 $ | -2.090 $ | -6.8 |
| Sin filtro ENTRAR YA | 1887 | 12.2 % | 71 % | 13.8 % | -6820.40 $ | -6869.74 $ | -3.641 $ | -61.8 |
| Anti-scam (todas) | 712 | 16.3 % | 59 % | 16.0 % | -1774.78 $ | -1823.81 $ | -2.562 $ | -23.0 |
| **Anti-scam desde 17/12 17:00** | 693 | 16.0 % | 59 % | 16.0 % | -1752.58 $ | -1800.74 $ | -2.598 $ | -23.2 |
| Rechazadas por anti-scam | 1303 | 10.7 % | 78 % | 13.5 % | -5301.74 $ | -5313.42 $ | -4.078 $ | -64.3 |
| **Anti-scam v2 desde 17/12 18:50** | 484 | 15.3 % | 57 % | 14.7 % | -1200.01 $ | -1232.90 $ | -2.547 $ | -18.6 |
| Rechazadas por v2 (desde 17/12 18:50) | 1471 | 11.8 % | 75 % | 14.5 % | -5712.83 $ | -5738.58 $ | -3.901 $ | -61.8 |

Cierres: liquidez desaparecida (rug): 1410, stop -30 %: 442, TP hecho; resto al stop: 85, cierre a las 24h: 78

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 254 | 13.0 % | 71 % | -816.56 $ | -835.06 $ | -3.288 $ | -21.1 |
| Azar + anti-scam v1 · plan | 231 | 14.3 % | 71 % | -709.25 $ | -727.00 $ | -3.147 $ | -19.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 908 | 18.6 % | 66 % | -2461.65 $ | -2491.49 $ | -2.744 $ | -25.9 |
| 20 holders + anti-scam v2 · plan | 379 | 15.6 % | 51 % | -813.43 $ | -836.19 $ | -2.206 $ | -13.4 |
| Control sin filtro · plan | 656 | 0.8 % | 33 % | -2688.39 $ | -2723.59 $ | -4.152 $ | -45.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 34 · confluencia 104

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 176 | 22.7 % | 38 % | -141.92 $ | -155.00 $ | -0.881 $ | -3.8 |
| Copia top semanal · espejo | 165 | 23.0 % | 39 % | -125.71 $ | -138.16 $ | -0.837 $ | -3.3 |
| Copia backtest+ · plan | 17 | 11.8 % | 30 % | -21.24 $ | -22.59 $ | -1.329 $ | -1.9 |
| Copia backtest+ · espejo | 15 | 13.3 % | 26 % | -12.78 $ | -14.04 $ | -0.936 $ | -1.2 |
| Copia resto del top · espejo | 150 | 24.0 % | 40 % | -112.93 $ | -124.12 $ | -0.827 $ | -3.0 |
| Copia con 2+ traders vigilados · plan | 7 | 42.9 % | 43 % | +0.24 $ | -0.14 $ | -0.020 $ | -0.0 |
| Copia anti-scam v2 · plan | 154 | 22.1 % | 39 % | -133.30 $ | -144.19 $ | -0.936 $ | -4.2 |
| Copia anti-scam v2 · espejo | 146 | 22.6 % | 42 % | -124.05 $ | -134.48 $ | -0.921 $ | -3.9 |
| Confluencia anti-scam v2 · plan | 2488 | 15.2 % | 33 % | -3345.28 $ | -3536.36 $ | -1.421 $ | -17.3 |
| Confluencia (3+ top) · plan | 2969 | 15.0 % | 34 % | -4217.21 $ | -4443.41 $ | -1.497 $ | -20.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 18. Con backtest positivo (copia a 60 s, 7 días): CryptoHood55 (+13 %), TermiApes (+24 %), Manmemes (+5 %)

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
| plan actual (−30 %, mitad a 2x) | -3.21 $ · 8 % (nec. 65 %) · t -48.4 · 1377 | -1.65 $ · 19 % (nec. 56 %) · t -13.3 · 408 | -2.47 $ · 10 % (nec. 52 %) · t -18.2 · 438 | -1.03 $ · 16 % (nec. 36 %) · t -16.2 · 1781 | -0.86 $ · 23 % (nec. 45 %) · t -5.0 · 132 | -2.96 $ · 12 % (nec. 72 %) · t -17.9 · 204 | -2.48 $ · 9 % (nec. 65 %) · t -26.5 · 717 | -0.49 $ · 8 % (nec. 34 %) · t -3.6 · 62 |
| todo a +20 %, stop −30 % | -1.16 $ · 61 % (nec. 86 %) · t -17.7 · 1377 | -0.79 $ · 56 % (nec. 82 %) · t -9.0 · 408 | -0.89 $ · 63 % (nec. 85 %) · t -8.4 · 438 | -0.80 $ · 45 % (nec. 77 %) · t -23.6 · 1781 | -0.77 $ · 44 % (nec. 77 %) · t -7.1 · 132 | -0.96 $ · 64 % (nec. 87 %) · t -6.1 · 204 | -1.52 $ · 45 % (nec. 84 %) · t -16.7 · 717 | -0.51 $ · 11 % (nec. 56 %) · t -4.1 · 62 |
| todo a +30 %, stop −20 % | -1.41 $ · 47 % (nec. 77 %) · t -19.3 · 1377 | -0.81 $ · 40 % (nec. 67 %) · t -8.8 · 408 | -0.93 $ · 51 % (nec. 73 %) · t -8.0 · 438 | -0.78 $ · 29 % (nec. 60 %) · t -23.7 · 1781 | -0.70 $ · 29 % (nec. 58 %) · t -7.0 · 132 | -1.11 $ · 50 % (nec. 77 %) · t -6.4 · 204 | -1.49 $ · 38 % (nec. 75 %) · t -15.5 · 717 | -0.50 $ · 10 % (nec. 47 %) · t -4.0 · 62 |
| todo a +50 %, stop −30 % | -1.95 $ · 35 % (nec. 67 %) · t -22.8 · 1377 | -0.87 $ · 37 % (nec. 56 %) · t -7.2 · 408 | -1.24 $ · 42 % (nec. 64 %) · t -8.4 · 438 | -0.87 $ · 27 % (nec. 49 %) · t -19.8 · 1781 | -0.66 $ · 33 % (nec. 51 %) · t -4.3 · 132 | -1.43 $ · 40 % (nec. 67 %) · t -6.9 · 204 | -1.66 $ · 33 % (nec. 65 %) · t -14.9 · 717 | -0.46 $ · 10 % (nec. 32 %) · t -3.2 · 62 |
| mitad a +30 %, resto a 2x o a 0 % | -1.96 $ · 29 % (nec. 69 %) · t -26.8 · 1377 | -0.97 $ · 43 % (nec. 70 %) · t -9.0 · 408 | -1.22 $ · 39 % (nec. 65 %) · t -9.2 · 438 | -0.86 $ · 36 % (nec. 66 %) · t -21.3 · 1781 | -0.72 $ · 39 % (nec. 65 %) · t -5.3 · 132 | -1.86 $ · 30 % (nec. 74 %) · t -11.1 · 204 | -1.57 $ · 31 % (nec. 63 %) · t -14.5 · 717 | -0.45 $ · 10 % (nec. 32 %) · t -3.1 · 62 |
| salir a los 30 min (stop −30 %) | -3.68 $ · 6 % (nec. 54 %) · t -50.9 · 1377 | -1.61 $ · 15 % (nec. 42 %) · t -10.2 · 408 | -3.26 $ · 7 % (nec. 47 %) · t -21.0 · 438 | -0.79 $ · 17 % (nec. 31 %) · t -9.9 · 1781 | -0.39 $ · 27 % (nec. 39 %) · t -2.2 · 132 | -3.10 $ · 10 % (nec. 81 %) · t -18.6 · 204 | -3.32 $ · 7 % (nec. 72 %) · t -37.6 · 717 | -0.51 $ · 2 % (nec. 75 %) · t -4.6 · 62 |
| mitad a 2x, resto trailing 40 % | -2.96 $ · 10 % (nec. 50 %) · t -36.7 · 1377 | -1.27 $ · 20 % (nec. 40 %) · t -8.7 · 408 | -2.17 $ · 14 % (nec. 44 %) · t -14.3 · 438 | -0.92 $ · 17 % (nec. 33 %) · t -14.8 · 1781 | -0.68 $ · 24 % (nec. 39 %) · t -3.5 · 132 | -2.89 $ · 12 % (nec. 65 %) · t -16.6 · 204 | -2.32 $ · 11 % (nec. 51 %) · t -21.8 · 717 | -0.44 $ · 8 % (nec. 25 %) · t -2.8 · 62 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
