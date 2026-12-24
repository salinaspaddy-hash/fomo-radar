# Prueba en papel del radar

Actualizado: 2026-12-24 22:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1595** · abiertas: **12**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1595 | 12.2 % | 70 % | 13.9 % | -5607.82 $ | -5655.86 $ | -3.546 $ | -54.7 |
| Alertas de explosión | 1032 | 9.6 % | 72 % | 12.6 % | -3939.89 $ | -3969.34 $ | -3.846 $ | -52.7 |
| Momentum | 541 | 16.1 % | 66 % | 16.8 % | -1648.02 $ | -1666.26 $ | -3.080 $ | -24.5 |
| Smart money | 22 | 40.9 % | 73 % | 4.5 % | -19.92 $ | -20.26 $ | -0.921 $ | -2.6 |
| Filtro ENTRAR YA | 106 | 17.9 % | 52 % | 19.8 % | -226.54 $ | -235.77 $ | -2.224 $ | -6.4 |
| Sin filtro ENTRAR YA | 1489 | 11.8 % | 72 % | 13.5 % | -5381.28 $ | -5420.09 $ | -3.640 $ | -56.7 |
| Anti-scam (todas) | 596 | 15.6 % | 60 % | 14.9 % | -1536.54 $ | -1575.40 $ | -2.643 $ | -22.7 |
| **Anti-scam desde 17/12 17:00** | 577 | 15.3 % | 61 % | 14.9 % | -1514.34 $ | -1552.33 $ | -2.690 $ | -22.9 |
| Rechazadas por anti-scam | 999 | 10.2 % | 77 % | 13.3 % | -4071.29 $ | -4080.46 $ | -4.085 $ | -57.2 |
| **Anti-scam v2 desde 17/12 18:50** | 407 | 15.5 % | 60 % | 14.3 % | -1027.92 $ | -1054.41 $ | -2.591 $ | -18.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 1128 | 11.0 % | 74 % | 14.1 % | -4416.22 $ | -4435.70 $ | -3.932 $ | -55.5 |

Cierres: liquidez desaparecida (rug): 1101, stop -30 %: 364, TP hecho; resto al stop: 66, cierre a las 24h: 64

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 187 | 13.9 % | 69 % | -580.92 $ | -594.64 $ | -3.180 $ | -16.9 |
| Azar + anti-scam v1 · plan | 168 | 15.5 % | 69 % | -489.06 $ | -502.21 $ | -2.989 $ | -14.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 736 | 18.8 % | 64 % | -1982.42 $ | -2006.46 $ | -2.726 $ | -22.4 |
| 20 holders + anti-scam v2 · plan | 303 | 16.5 % | 50 % | -621.14 $ | -639.73 $ | -2.111 $ | -11.0 |
| Control sin filtro · plan | 470 | 0.6 % | 31 % | -1890.17 $ | -1916.20 $ | -4.077 $ | -37.3 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 12 · confluencia 127

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 129 | 24.0 % | 38 % | -90.77 $ | -101.41 $ | -0.786 $ | -2.8 |
| Copia top semanal · espejo | 124 | 21.8 % | 38 % | -96.24 $ | -106.22 $ | -0.857 $ | -2.8 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 5 | 0.0 % | – | -4.64 $ | -5.22 $ | -1.044 $ | -1.8 |
| Copia resto del top · espejo | 119 | 22.7 % | 38 % | -91.60 $ | -101.00 $ | -0.849 $ | -2.7 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 113 | 23.0 % | 38 % | -87.67 $ | -96.44 $ | -0.853 $ | -3.2 |
| Copia anti-scam v2 · espejo | 108 | 20.4 % | 42 % | -102.62 $ | -110.86 $ | -1.027 $ | -3.9 |
| Confluencia anti-scam v2 · plan | 2027 | 15.4 % | 33 % | -2719.41 $ | -2873.08 $ | -1.417 $ | -15.1 |
| Confluencia (3+ top) · plan | 2388 | 14.9 % | 33 % | -3398.56 $ | -3577.96 $ | -1.498 $ | -17.7 |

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
| plan actual (−30 %, mitad a 2x) | -3.25 $ · 7 % (nec. 67 %) · t -42.7 · 1015 | -1.77 $ · 18 % (nec. 58 %) · t -12.4 · 297 | -2.59 $ · 9 % (nec. 56 %) · t -17.6 · 346 | -0.97 $ · 17 % (nec. 36 %) · t -12.2 · 1271 | -1.06 $ · 19 % (nec. 45 %) · t -5.5 · 97 | -2.94 $ · 12 % (nec. 70 %) · t -14.4 · 145 | -2.52 $ · 9 % (nec. 62 %) · t -24.0 · 576 | -0.44 $ · 8 % (nec. 36 %) · t -3.4 · 49 |
| todo a +20 %, stop −30 % | -1.20 $ · 61 % (nec. 87 %) · t -15.5 · 1015 | -0.77 $ · 57 % (nec. 82 %) · t -7.5 · 297 | -0.89 $ · 63 % (nec. 85 %) · t -7.4 · 346 | -0.78 $ · 46 % (nec. 77 %) · t -19.3 · 1271 | -0.79 $ · 44 % (nec. 77 %) · t -6.1 · 97 | -0.93 $ · 66 % (nec. 88 %) · t -5.0 · 145 | -1.57 $ · 44 % (nec. 84 %) · t -15.4 · 576 | -0.42 $ · 12 % (nec. 53 %) · t -3.7 · 49 |
| todo a +30 %, stop −20 % | -1.47 $ · 47 % (nec. 77 %) · t -17.0 · 1015 | -0.84 $ · 41 % (nec. 67 %) · t -7.5 · 297 | -0.96 $ · 51 % (nec. 74 %) · t -7.2 · 346 | -0.77 $ · 30 % (nec. 60 %) · t -19.7 · 1271 | -0.76 $ · 27 % (nec. 58 %) · t -6.5 · 97 | -1.02 $ · 54 % (nec. 77 %) · t -4.9 · 145 | -1.52 $ · 38 % (nec. 75 %) · t -14.0 · 576 | -0.43 $ · 10 % (nec. 46 %) · t -3.6 · 49 |
| todo a +50 %, stop −30 % | -1.91 $ · 36 % (nec. 67 %) · t -19.0 · 1015 | -0.90 $ · 37 % (nec. 57 %) · t -6.3 · 297 | -1.22 $ · 42 % (nec. 64 %) · t -7.3 · 346 | -0.85 $ · 27 % (nec. 50 %) · t -16.3 · 1271 | -0.81 $ · 29 % (nec. 52 %) · t -4.7 · 97 | -1.44 $ · 42 % (nec. 68 %) · t -5.7 · 145 | -1.67 $ · 33 % (nec. 64 %) · t -13.4 · 576 | -0.39 $ · 10 % (nec. 32 %) · t -2.8 · 49 |
| mitad a +30 %, resto a 2x o a 0 % | -1.98 $ · 30 % (nec. 70 %) · t -22.9 · 1015 | -1.05 $ · 42 % (nec. 72 %) · t -8.4 · 297 | -1.30 $ · 38 % (nec. 66 %) · t -8.8 · 346 | -0.83 $ · 37 % (nec. 66 %) · t -17.2 · 1271 | -0.86 $ · 37 % (nec. 69 %) · t -5.6 · 97 | -1.77 $ · 32 % (nec. 73 %) · t -8.6 · 145 | -1.58 $ · 31 % (nec. 62 %) · t -13.0 · 576 | -0.40 $ · 10 % (nec. 33 %) · t -2.8 · 49 |
| salir a los 30 min (stop −30 %) | -3.76 $ · 6 % (nec. 57 %) · t -46.2 · 1015 | -1.72 $ · 15 % (nec. 44 %) · t -9.0 · 297 | -3.31 $ · 7 % (nec. 51 %) · t -19.7 · 346 | -0.74 $ · 17 % (nec. 31 %) · t -7.5 · 1271 | -0.62 $ · 26 % (nec. 47 %) · t -3.4 · 97 | -3.21 $ · 10 % (nec. 83 %) · t -16.2 · 145 | -3.39 $ · 6 % (nec. 74 %) · t -35.4 · 576 | -0.46 $ · 0 % · t -4.5 · 49 |
| mitad a 2x, resto trailing 40 % | -3.00 $ · 10 % (nec. 50 %) · t -32.2 · 1015 | -1.38 $ · 19 % (nec. 41 %) · t -8.1 · 297 | -2.27 $ · 13 % (nec. 44 %) · t -13.4 · 346 | -0.88 $ · 17 % (nec. 33 %) · t -11.6 · 1271 | -0.97 $ · 20 % (nec. 42 %) · t -4.9 · 97 | -2.88 $ · 12 % (nec. 64 %) · t -13.5 · 145 | -2.37 $ · 10 % (nec. 51 %) · t -20.1 · 576 | -0.41 $ · 8 % (nec. 29 %) · t -2.9 · 49 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
