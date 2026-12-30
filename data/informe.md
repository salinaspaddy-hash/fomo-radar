# Prueba en papel del radar

Actualizado: 2026-12-30 06:50 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2487** · abiertas: **15**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2487 | 13.9 % | 69 % | 16.3 % | -8382.55 $ | -8457.30 $ | -3.401 $ | -59.6 |
| Alertas de explosión | 1631 | 11.2 % | 70 % | 14.7 % | -5986.10 $ | -6033.31 $ | -3.699 $ | -55.9 |
| Momentum | 819 | 18.3 % | 67 % | 19.8 % | -2375.26 $ | -2402.34 $ | -2.933 $ | -27.2 |
| Smart money | 37 | 35.1 % | 58 % | 8.1 % | -21.19 $ | -21.66 $ | -0.585 $ | -2.0 |
| Filtro ENTRAR YA | 159 | 17.6 % | 53 % | 20.8 % | -331.11 $ | -345.16 $ | -2.171 $ | -8.2 |
| Sin filtro ENTRAR YA | 2328 | 13.6 % | 70 % | 16.0 % | -8051.44 $ | -8112.14 $ | -3.485 $ | -60.2 |
| Anti-scam (todas) | 837 | 17.0 % | 55 % | 16.4 % | -1915.15 $ | -1974.13 $ | -2.359 $ | -20.4 |
| **Anti-scam desde 17/12 17:00** | 818 | 16.7 % | 55 % | 16.4 % | -1892.95 $ | -1951.07 $ | -2.385 $ | -20.4 |
| Rechazadas por anti-scam | 1650 | 12.3 % | 79 % | 16.2 % | -6467.41 $ | -6483.17 $ | -3.929 $ | -66.8 |
| **Anti-scam v2 desde 17/12 18:50** | 574 | 16.4 % | 52 % | 15.0 % | -1265.84 $ | -1305.53 $ | -2.274 $ | -15.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 1853 | 13.1 % | 76 % | 16.9 % | -6953.04 $ | -6986.02 $ | -3.770 $ | -65.4 |

Cierres: liquidez desaparecida (rug): 1729, stop -30 %: 539, TP hecho; resto al stop: 114, cierre a las 24h: 105

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 351 | 11.1 % | 70 % | -1141.46 $ | -1167.22 $ | -3.325 $ | -26.0 |
| Azar + anti-scam v1 · plan | 324 | 12.0 % | 69 % | -1013.75 $ | -1038.63 $ | -3.206 $ | -23.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1153 | 19.9 % | 58 % | -2760.84 $ | -2804.20 $ | -2.432 $ | -18.9 |
| 20 holders + anti-scam v2 · plan | 498 | 16.1 % | 46 % | -957.03 $ | -989.43 $ | -1.987 $ | -12.8 |
| Control sin filtro · plan | 971 | 0.7 % | 28 % | -3999.49 $ | -4049.92 $ | -4.171 $ | -55.6 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 119

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 265 | 22.3 % | 40 % | -242.05 $ | -260.57 $ | -0.983 $ | -5.2 |
| Copia top semanal · espejo | 261 | 23.0 % | 42 % | -249.20 $ | -267.24 $ | -1.024 $ | -4.7 |
| Copia backtest+ · plan | 27 | 22.2 % | 25 % | -3.77 $ | -5.92 $ | -0.219 $ | -0.3 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 235 | 23.4 % | 47 % | -255.92 $ | -271.75 $ | -1.156 $ | -5.7 |
| Copia con 2+ traders vigilados · plan | 17 | 29.4 % | 38 % | -7.01 $ | -7.83 $ | -0.460 $ | -0.6 |
| Copia anti-scam v2 · plan | 236 | 22.5 % | 40 % | -212.30 $ | -228.27 $ | -0.967 $ | -5.2 |
| Copia anti-scam v2 · espejo | 232 | 23.7 % | 43 % | -214.31 $ | -229.92 $ | -0.991 $ | -4.6 |
| Confluencia anti-scam v2 · plan | 3302 | 15.0 % | 33 % | -4533.34 $ | -4787.77 $ | -1.450 $ | -20.8 |
| Confluencia (3+ top) · plan | 3957 | 14.7 % | 34 % | -5762.25 $ | -6063.48 $ | -1.532 $ | -24.6 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 18. Con backtest positivo (copia a 60 s, 7 días): mistxyz (+14 %)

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
| plan actual (−30 %, mitad a 2x) | -2.81 $ · 10 % (nec. 56 %) · t -33.5 · 1919 | -1.45 $ · 18 % (nec. 49 %) · t -11.2 · 552 | -2.11 $ · 11 % (nec. 41 %) · t -10.3 · 602 | -1.05 $ · 16 % (nec. 37 %) · t -20.8 · 2526 | -0.92 $ · 22 % (nec. 45 %) · t -6.4 · 218 | -2.90 $ · 11 % (nec. 70 %) · t -21.6 · 298 | -2.18 $ · 11 % (nec. 56 %) · t -25.8 · 1002 | -0.55 $ · 6 % (nec. 34 %) · t -4.7 · 84 |
| todo a +20 %, stop −30 % | -0.95 $ · 64 % (nec. 86 %) · t -17.9 · 1919 | -0.67 $ · 58 % (nec. 81 %) · t -9.5 · 552 | -0.76 $ · 65 % (nec. 84 %) · t -8.7 · 602 | -0.79 $ · 44 % (nec. 77 %) · t -28.7 · 2526 | -0.71 $ · 47 % (nec. 76 %) · t -8.0 · 218 | -1.09 $ · 60 % (nec. 87 %) · t -8.4 · 298 | -1.24 $ · 50 % (nec. 84 %) · t -16.9 · 1002 | -0.55 $ · 10 % (nec. 56 %) · t -5.1 · 84 |
| todo a +30 %, stop −20 % | -1.17 $ · 50 % (nec. 76 %) · t -19.6 · 1919 | -0.69 $ · 41 % (nec. 65 %) · t -9.4 · 552 | -0.78 $ · 52 % (nec. 72 %) · t -8.1 · 602 | -0.75 $ · 29 % (nec. 59 %) · t -28.1 · 2526 | -0.72 $ · 28 % (nec. 58 %) · t -9.3 · 218 | -1.25 $ · 46 % (nec. 76 %) · t -8.7 · 298 | -1.22 $ · 42 % (nec. 73 %) · t -15.5 · 1002 | -0.55 $ · 7 % (nec. 48 %) · t -5.1 · 84 |
| todo a +50 %, stop −30 % | -1.65 $ · 39 % (nec. 66 %) · t -22.8 · 1919 | -0.74 $ · 38 % (nec. 55 %) · t -7.4 · 552 | -1.05 $ · 44 % (nec. 63 %) · t -8.6 · 602 | -0.85 $ · 26 % (nec. 49 %) · t -23.6 · 2526 | -0.65 $ · 33 % (nec. 51 %) · t -5.3 · 218 | -1.57 $ · 36 % (nec. 66 %) · t -9.4 · 298 | -1.30 $ · 37 % (nec. 63 %) · t -14.0 · 1002 | -0.53 $ · 7 % (nec. 33 %) · t -4.4 · 84 |
| mitad a +30 %, resto a 2x o a 0 % | -1.67 $ · 33 % (nec. 68 %) · t -26.8 · 1919 | -0.86 $ · 45 % (nec. 71 %) · t -9.9 · 552 | -1.03 $ · 42 % (nec. 64 %) · t -9.2 · 602 | -0.86 $ · 36 % (nec. 67 %) · t -26.2 · 2526 | -0.78 $ · 38 % (nec. 66 %) · t -7.2 · 218 | -1.87 $ · 30 % (nec. 74 %) · t -13.3 · 298 | -1.26 $ · 36 % (nec. 62 %) · t -14.1 · 1002 | -0.53 $ · 7 % (nec. 33 %) · t -4.2 · 84 |
| salir a los 30 min (stop −30 %) | +32.33 $ · 9 % (nec. 1 %) · t +1.3 · 1919 | -1.43 $ · 16 % (nec. 42 %) · t -10.9 · 552 | +53.44 $ · 9 % (nec. 1 %) · t +1.0 · 602 | -0.83 $ · 16 % (nec. 32 %) · t -13.0 · 2526 | -0.59 $ · 23 % (nec. 45 %) · t -4.9 · 218 | -2.92 $ · 10 % (nec. 76 %) · t -20.7 · 298 | -2.94 $ · 9 % (nec. 58 %) · t -33.3 · 1002 | -0.55 $ · 1 % (nec. 76 %) · t -5.4 · 84 |
| mitad a 2x, resto trailing 40 % | +8.32 $ · 13 % (nec. 4 %) · t +1.2 · 1919 | -1.21 $ · 19 % (nec. 40 %) · t -10.3 · 552 | +14.52 $ · 15 % (nec. 3 %) · t +0.9 · 602 | -0.94 $ · 16 % (nec. 33 %) · t -18.8 · 2526 | -0.82 $ · 22 % (nec. 41 %) · t -5.8 · 218 | -2.81 $ · 11 % (nec. 60 %) · t -19.3 · 298 | +26.28 $ · 13 % (nec. 1 %) · t +0.9 · 1002 | -0.52 $ · 6 % (nec. 26 %) · t -4.0 · 84 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
