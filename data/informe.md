# Prueba en papel del radar

Actualizado: 2026-12-21 23:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **997** · abiertas: **30**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 997 | 10.6 % | 72 % | 12.2 % | -3657.17 $ | -3686.02 $ | -3.697 $ | -47.1 |
| Alertas de explosión | 657 | 8.4 % | 76 % | 10.8 % | -2618.72 $ | -2634.66 $ | -4.010 $ | -48.2 |
| Momentum | 330 | 14.8 % | 66 % | 15.5 % | -1026.10 $ | -1038.81 $ | -3.148 $ | -19.3 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 55 | 14.5 % | 45 % | 16.4 % | -127.58 $ | -131.96 $ | -2.399 $ | -4.2 |
| Sin filtro ENTRAR YA | 942 | 10.4 % | 74 % | 12.0 % | -3529.59 $ | -3554.05 $ | -3.773 $ | -50.1 |
| Anti-scam (todas) | 377 | 14.3 % | 62 % | 13.5 % | -1041.35 $ | -1064.99 $ | -2.825 $ | -19.1 |
| **Anti-scam desde 17/12 17:00** | 358 | 13.7 % | 62 % | 13.4 % | -1019.15 $ | -1041.93 $ | -2.910 $ | -19.5 |
| Rechazadas por anti-scam | 620 | 8.4 % | 81 % | 11.5 % | -2615.82 $ | -2621.02 $ | -4.227 $ | -52.1 |
| **Anti-scam v2 desde 17/12 18:50** | 251 | 14.3 % | 61 % | 13.1 % | -690.19 $ | -706.71 $ | -2.816 $ | -15.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 686 | 9.0 % | 78 % | 12.2 % | -2803.31 $ | -2813.55 $ | -4.101 $ | -50.6 |

Cierres: liquidez desaparecida (rug): 700, stop -30 %: 226, cierre a las 24h: 37, TP hecho; resto al stop: 34

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), e/opt (+5.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 108 | 14.8 % | 72 % | -339.86 $ | -347.77 $ | -3.220 $ | -12.9 |
| Azar + anti-scam v1 · plan | 93 | 17.2 % | 71 % | -268.40 $ | -275.80 $ | -2.966 $ | -10.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 402 | 18.9 % | 68 % | -1199.60 $ | -1210.85 $ | -3.012 $ | -18.2 |
| 20 holders + anti-scam v2 · plan | 154 | 19.5 % | 57 % | -362.06 $ | -370.85 $ | -2.408 $ | -8.8 |
| Control sin filtro · plan | 196 | 0.0 % | – | -807.16 $ | -817.79 $ | -4.172 $ | -30.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 17 · confluencia 99

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 49 | 18.4 % | 48 % | -55.94 $ | -59.35 $ | -1.211 $ | -3.5 |
| Copia top semanal · espejo | 50 | 26.0 % | 39 % | -28.82 $ | -32.31 $ | -0.646 $ | -1.2 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 48 | 27.1 % | 40 % | -27.77 $ | -31.03 $ | -0.646 $ | -1.2 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 43 | 14.0 % | 39 % | -54.17 $ | -56.96 $ | -1.325 $ | -3.4 |
| Copia anti-scam v2 · espejo | 44 | 20.5 % | 49 % | -48.40 $ | -51.01 $ | -1.159 $ | -3.1 |
| Confluencia anti-scam v2 · plan | 1082 | 14.7 % | 30 % | -1419.43 $ | -1505.59 $ | -1.391 $ | -9.8 |
| Confluencia (3+ top) · plan | 1256 | 14.0 % | 30 % | -1778.01 $ | -1876.98 $ | -1.494 $ | -11.5 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.49 $ · 6 % (nec. 65 %) · t -32.3 · 527 | -1.76 $ · 21 % (nec. 57 %) · t -6.3 · 123 | -2.76 $ · 9 % (nec. 54 %) · t -12.3 · 181 | -0.99 $ · 17 % (nec. 33 %) · t -6.5 · 474 | -0.88 $ · 22 % (nec. 44 %) · t -2.2 · 27 | -3.36 $ · 9 % (nec. 79 %) · t -12.7 · 70 | -2.96 $ · 7 % (nec. 69 %) · t -20.8 · 288 | -0.58 $ · 10 % (nec. 42 %) · t -2.1 · 21 |
| todo a +20 %, stop −30 % | -1.38 $ · 59 % (nec. 87 %) · t -12.3 · 527 | -0.95 $ · 55 % (nec. 84 %) · t -5.4 · 123 | -0.87 $ · 65 % (nec. 86 %) · t -5.2 · 181 | -0.84 $ · 47 % (nec. 79 %) · t -11.7 · 474 | -0.62 $ · 48 % (nec. 75 %) · t -2.7 · 27 | -0.93 $ · 69 % (nec. 89 %) · t -3.3 · 70 | -1.76 $ · 47 % (nec. 86 %) · t -11.5 · 288 | -0.65 $ · 10 % (nec. 68 %) · t -2.6 · 21 |
| todo a +30 %, stop −20 % | -1.67 $ · 46 % (nec. 78 %) · t -13.5 · 527 | -1.11 $ · 37 % (nec. 70 %) · t -5.8 · 123 | -0.97 $ · 53 % (nec. 75 %) · t -5.1 · 181 | -0.85 $ · 30 % (nec. 61 %) · t -12.1 · 474 | -0.43 $ · 37 % (nec. 55 %) · t -1.9 · 27 | -1.18 $ · 54 % (nec. 79 %) · t -3.7 · 70 | -1.73 $ · 39 % (nec. 77 %) · t -10.8 · 288 | -0.60 $ · 10 % (nec. 55 %) · t -2.4 · 21 |
| todo a +50 %, stop −30 % | -2.14 $ · 35 % (nec. 68 %) · t -15.1 · 527 | -1.11 $ · 36 % (nec. 59 %) · t -4.7 · 123 | -1.29 $ · 43 % (nec. 65 %) · t -5.5 · 181 | -0.99 $ · 26 % (nec. 51 %) · t -11.0 · 474 | -0.56 $ · 37 % (nec. 54 %) · t -1.7 · 27 | -1.79 $ · 39 % (nec. 70 %) · t -4.9 · 70 | -1.92 $ · 34 % (nec. 67 %) · t -10.4 · 288 | -0.58 $ · 10 % (nec. 41 %) · t -2.1 · 21 |
| mitad a +30 %, resto a 2x o a 0 % | -2.22 $ · 27 % (nec. 69 %) · t -18.3 · 527 | -1.24 $ · 39 % (nec. 71 %) · t -5.8 · 123 | -1.37 $ · 37 % (nec. 65 %) · t -6.6 · 181 | -0.95 $ · 37 % (nec. 68 %) · t -11.5 · 474 | -0.68 $ · 48 % (nec. 79 %) · t -2.9 · 27 | -2.03 $ · 29 % (nec. 73 %) · t -6.7 · 70 | -1.85 $ · 31 % (nec. 64 %) · t -10.5 · 288 | -0.54 $ · 10 % (nec. 35 %) · t -1.9 · 21 |
| salir a los 30 min (stop −30 %) | -4.02 $ · 4 % (nec. 49 %) · t -34.1 · 527 | -1.67 $ · 15 % (nec. 36 %) · t -4.4 · 123 | -3.45 $ · 7 % (nec. 40 %) · t -12.5 · 181 | -0.77 $ · 17 % (nec. 30 %) · t -3.7 · 474 | -0.46 $ · 26 % (nec. 57 %) · t -2.5 · 27 | -3.77 $ · 4 % (nec. 86 %) · t -14.9 · 70 | -3.87 $ · 5 % (nec. 77 %) · t -31.9 · 288 | -0.58 $ · 0 % · t -2.5 · 21 |
| mitad a 2x, resto trailing 40 % | -3.22 $ · 9 % (nec. 47 %) · t -23.8 · 527 | -1.30 $ · 22 % (nec. 41 %) · t -4.2 · 123 | -2.47 $ · 12 % (nec. 42 %) · t -10.0 · 181 | -0.96 $ · 17 % (nec. 32 %) · t -6.7 · 474 | -1.01 $ · 22 % (nec. 51 %) · t -3.2 · 27 | -3.36 $ · 9 % (nec. 79 %) · t -12.7 · 70 | -2.82 $ · 8 % (nec. 52 %) · t -17.1 · 288 | -0.55 $ · 10 % (nec. 36 %) · t -1.9 · 21 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
