# Prueba en papel del radar

Actualizado: 2026-12-30 12:02 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2512** · abiertas: **15**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2512 | 14.1 % | 69 % | 16.5 % | -8444.13 $ | -8519.31 $ | -3.391 $ | -59.7 |
| Alertas de explosión | 1647 | 11.4 % | 70 % | 15.0 % | -6023.26 $ | -6070.76 $ | -3.686 $ | -55.9 |
| Momentum | 827 | 18.5 % | 67 % | 20.0 % | -2399.31 $ | -2426.39 $ | -2.934 $ | -27.4 |
| Smart money | 38 | 34.2 % | 57 % | 7.9 % | -21.56 $ | -22.15 $ | -0.583 $ | -2.1 |
| Filtro ENTRAR YA | 159 | 17.6 % | 53 % | 20.8 % | -331.11 $ | -345.16 $ | -2.171 $ | -8.2 |
| Sin filtro ENTRAR YA | 2353 | 13.8 % | 71 % | 16.2 % | -8113.02 $ | -8174.14 $ | -3.474 $ | -60.3 |
| Anti-scam (todas) | 839 | 17.0 % | 55 % | 16.4 % | -1916.35 $ | -1975.58 $ | -2.355 $ | -20.4 |
| **Anti-scam desde 17/12 17:00** | 820 | 16.8 % | 55 % | 16.5 % | -1894.15 $ | -1952.51 $ | -2.381 $ | -20.4 |
| Rechazadas por anti-scam | 1673 | 12.6 % | 79 % | 16.6 % | -6527.78 $ | -6543.73 $ | -3.911 $ | -66.8 |
| **Anti-scam v2 desde 17/12 18:50** | 574 | 16.4 % | 52 % | 15.0 % | -1265.84 $ | -1305.53 $ | -2.274 $ | -15.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 1878 | 13.4 % | 77 % | 17.3 % | -7014.62 $ | -7048.02 $ | -3.753 $ | -65.3 |

Cierres: liquidez desaparecida (rug): 1750, stop -30 %: 541, TP hecho; resto al stop: 115, cierre a las 24h: 106

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 358 | 11.2 % | 69 % | -1154.87 $ | -1181.17 $ | -3.299 $ | -26.0 |
| Azar + anti-scam v1 · plan | 330 | 12.1 % | 69 % | -1022.06 $ | -1047.49 $ | -3.174 $ | -23.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1165 | 20.0 % | 58 % | -2775.47 $ | -2819.18 $ | -2.420 $ | -18.9 |
| 20 holders + anti-scam v2 · plan | 501 | 16.2 % | 46 % | -951.69 $ | -984.29 $ | -1.965 $ | -12.6 |
| Control sin filtro · plan | 991 | 0.8 % | 30 % | -4083.07 $ | -4134.18 $ | -4.172 $ | -56.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 120

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 266 | 22.6 % | 40 % | -239.82 $ | -258.34 $ | -0.971 $ | -5.2 |
| Copia top semanal · espejo | 263 | 23.2 % | 42 % | -247.18 $ | -265.34 $ | -1.009 $ | -4.7 |
| Copia backtest+ · plan | 27 | 22.2 % | 25 % | -3.77 $ | -5.92 $ | -0.219 $ | -0.3 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 237 | 23.6 % | 46 % | -253.89 $ | -269.85 $ | -1.139 $ | -5.7 |
| Copia con 2+ traders vigilados · plan | 17 | 29.4 % | 38 % | -7.01 $ | -7.83 $ | -0.460 $ | -0.6 |
| Copia anti-scam v2 · plan | 237 | 22.8 % | 40 % | -210.07 $ | -226.04 $ | -0.954 $ | -5.2 |
| Copia anti-scam v2 · espejo | 234 | 23.9 % | 43 % | -212.29 $ | -228.02 $ | -0.974 $ | -4.5 |
| Confluencia anti-scam v2 · plan | 3358 | 14.9 % | 33 % | -4631.68 $ | -4891.08 $ | -1.457 $ | -21.1 |
| Confluencia (3+ top) · plan | 4028 | 14.7 % | 34 % | -5855.66 $ | -6163.76 $ | -1.530 $ | -24.7 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 19. Con backtest positivo (copia a 60 s, 7 días): CryptoHood55 (+14 %), Flipper_Ethh (+19 %), mistxyz (+15 %)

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
| plan actual (−30 %, mitad a 2x) | +3.96 $ · 10 % (nec. 5 %) · t +0.6 · 1953 | -1.45 $ · 18 % (nec. 49 %) · t -11.3 · 554 | -2.13 $ · 11 % (nec. 41 %) · t -10.6 · 614 | -1.03 $ · 16 % (nec. 37 %) · t -20.2 · 2551 | -0.90 $ · 22 % (nec. 45 %) · t -6.3 · 219 | -2.86 $ · 11 % (nec. 70 %) · t -21.6 · 306 | -2.17 $ · 11 % (nec. 56 %) · t -26.0 · 1020 | -0.55 $ · 6 % (nec. 34 %) · t -4.8 · 87 |
| todo a +20 %, stop −30 % | -0.94 $ · 64 % (nec. 86 %) · t -17.9 · 1953 | -0.67 $ · 58 % (nec. 81 %) · t -9.5 · 554 | -0.76 $ · 65 % (nec. 84 %) · t -8.8 · 614 | -0.80 $ · 44 % (nec. 77 %) · t -28.9 · 2551 | -0.71 $ · 47 % (nec. 76 %) · t -7.9 · 219 | -1.09 $ · 59 % (nec. 86 %) · t -8.5 · 306 | -1.22 $ · 50 % (nec. 83 %) · t -16.8 · 1020 | -0.55 $ · 9 % (nec. 56 %) · t -5.2 · 87 |
| todo a +30 %, stop −20 % | -1.16 $ · 50 % (nec. 76 %) · t -19.7 · 1953 | -0.70 $ · 41 % (nec. 65 %) · t -9.4 · 554 | -0.78 $ · 52 % (nec. 72 %) · t -8.2 · 614 | -0.75 $ · 29 % (nec. 59 %) · t -28.2 · 2551 | -0.71 $ · 28 % (nec. 58 %) · t -9.1 · 219 | -1.24 $ · 45 % (nec. 76 %) · t -8.8 · 306 | -1.20 $ · 42 % (nec. 73 %) · t -15.4 · 1020 | -0.55 $ · 7 % (nec. 47 %) · t -5.2 · 87 |
| todo a +50 %, stop −30 % | -1.64 $ · 39 % (nec. 66 %) · t -22.9 · 1953 | -0.75 $ · 38 % (nec. 55 %) · t -7.5 · 554 | -1.07 $ · 44 % (nec. 63 %) · t -8.8 · 614 | -0.85 $ · 26 % (nec. 49 %) · t -23.7 · 2551 | -0.64 $ · 33 % (nec. 51 %) · t -5.2 · 219 | -1.56 $ · 36 % (nec. 65 %) · t -9.4 · 306 | -1.27 $ · 38 % (nec. 63 %) · t -13.8 · 1020 | -0.52 $ · 7 % (nec. 33 %) · t -4.5 · 87 |
| mitad a +30 %, resto a 2x o a 0 % | -1.65 $ · 34 % (nec. 68 %) · t -26.7 · 1953 | -0.86 $ · 45 % (nec. 71 %) · t -10.0 · 554 | -1.04 $ · 42 % (nec. 64 %) · t -9.4 · 614 | -0.85 $ · 36 % (nec. 66 %) · t -26.2 · 2551 | -0.76 $ · 38 % (nec. 65 %) · t -7.0 · 219 | -1.85 $ · 30 % (nec. 74 %) · t -13.4 · 306 | -1.24 $ · 36 % (nec. 62 %) · t -14.0 · 1020 | -0.52 $ · 7 % (nec. 32 %) · t -4.4 · 87 |
| salir a los 30 min (stop −30 %) | +94.00 $ · 10 % (nec. 0 %) · t +1.9 · 1953 | -1.43 $ · 16 % (nec. 42 %) · t -11.0 · 554 | +52.32 $ · 9 % (nec. 1 %) · t +1.0 · 614 | -0.81 $ · 16 % (nec. 31 %) · t -12.5 · 2551 | -0.59 $ · 23 % (nec. 45 %) · t -4.9 · 219 | -2.88 $ · 10 % (nec. 77 %) · t -20.7 · 306 | -2.93 $ · 9 % (nec. 58 %) · t -33.6 · 1020 | -0.54 $ · 1 % (nec. 76 %) · t -5.5 · 87 |
| mitad a 2x, resto trailing 40 % | +33.57 $ · 13 % (nec. 1 %) · t +2.0 · 1953 | -1.21 $ · 19 % (nec. 40 %) · t -10.3 · 554 | +14.21 $ · 15 % (nec. 3 %) · t +0.9 · 614 | -0.92 $ · 16 % (nec. 32 %) · t -18.4 · 2551 | -0.80 $ · 23 % (nec. 41 %) · t -5.6 · 219 | -2.77 $ · 11 % (nec. 60 %) · t -19.3 · 306 | +58.01 $ · 13 % (nec. 1 %) · t +1.4 · 1020 | -0.51 $ · 6 % (nec. 26 %) · t -4.1 · 87 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
