# Prueba en papel del radar

Actualizado: 2026-12-30 00:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2471** · abiertas: **14**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2471 | 13.8 % | 69 % | 16.3 % | -8334.48 $ | -8408.84 $ | -3.403 $ | -59.4 |
| Alertas de explosión | 1621 | 11.2 % | 70 % | 14.7 % | -5948.19 $ | -5995.14 $ | -3.698 $ | -55.7 |
| Momentum | 813 | 18.1 % | 66 % | 19.7 % | -2365.10 $ | -2392.04 $ | -2.942 $ | -27.2 |
| Smart money | 37 | 35.1 % | 58 % | 8.1 % | -21.19 $ | -21.66 $ | -0.585 $ | -2.0 |
| Filtro ENTRAR YA | 157 | 17.2 % | 52 % | 20.4 % | -330.39 $ | -344.30 $ | -2.193 $ | -8.2 |
| Sin filtro ENTRAR YA | 2314 | 13.6 % | 70 % | 16.0 % | -8004.09 $ | -8064.54 $ | -3.485 $ | -60.0 |
| Anti-scam (todas) | 832 | 16.8 % | 54 % | 16.3 % | -1911.54 $ | -1970.28 $ | -2.368 $ | -20.4 |
| **Anti-scam desde 17/12 17:00** | 813 | 16.6 % | 55 % | 16.4 % | -1889.34 $ | -1947.21 $ | -2.395 $ | -20.4 |
| Rechazadas por anti-scam | 1639 | 12.3 % | 79 % | 16.2 % | -6422.94 $ | -6438.56 $ | -3.928 $ | -66.6 |
| **Anti-scam v2 desde 17/12 18:50** | 571 | 16.3 % | 51 % | 15.1 % | -1262.98 $ | -1302.68 $ | -2.281 $ | -15.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 1840 | 13.0 % | 76 % | 16.9 % | -6907.82 $ | -6940.41 $ | -3.772 $ | -65.2 |

Cierres: liquidez desaparecida (rug): 1719, stop -30 %: 536, TP hecho; resto al stop: 112, cierre a las 24h: 104

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 345 | 11.3 % | 69 % | -1114.58 $ | -1139.98 $ | -3.304 $ | -25.5 |
| Azar + anti-scam v1 · plan | 319 | 12.2 % | 69 % | -991.97 $ | -1016.49 $ | -3.186 $ | -23.3 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1136 | 19.8 % | 58 % | -2738.69 $ | -2781.08 $ | -2.448 $ | -18.8 |
| 20 holders + anti-scam v2 · plan | 488 | 16.2 % | 46 % | -946.53 $ | -978.19 $ | -2.004 $ | -12.8 |
| Control sin filtro · plan | 946 | 0.5 % | 33 % | -3932.79 $ | -3981.42 $ | -4.209 $ | -60.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 93

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 261 | 22.6 % | 40 % | -233.59 $ | -251.82 $ | -0.965 $ | -5.1 |
| Copia top semanal · espejo | 258 | 23.3 % | 42 % | -243.11 $ | -261.04 $ | -1.012 $ | -4.6 |
| Copia backtest+ · plan | 27 | 22.2 % | 25 % | -3.77 $ | -5.92 $ | -0.219 $ | -0.3 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 232 | 23.7 % | 47 % | -249.83 $ | -265.54 $ | -1.145 $ | -5.6 |
| Copia con 2+ traders vigilados · plan | 15 | 33.3 % | 39 % | -4.02 $ | -4.74 $ | -0.316 $ | -0.4 |
| Copia anti-scam v2 · plan | 232 | 22.8 % | 40 % | -203.84 $ | -219.52 $ | -0.946 $ | -5.0 |
| Copia anti-scam v2 · espejo | 229 | 24.0 % | 43 % | -208.22 $ | -223.71 $ | -0.977 $ | -4.5 |
| Confluencia anti-scam v2 · plan | 3222 | 15.1 % | 33 % | -4413.01 $ | -4661.90 $ | -1.447 $ | -20.6 |
| Confluencia (3+ top) · plan | 3862 | 14.9 % | 34 % | -5610.61 $ | -5905.28 $ | -1.529 $ | -24.4 |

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
| plan actual (−30 %, mitad a 2x) | -2.84 $ · 10 % (nec. 56 %) · t -33.7 · 1891 | -1.45 $ · 18 % (nec. 49 %) · t -11.0 · 541 | -2.12 $ · 11 % (nec. 41 %) · t -10.2 · 594 | -1.05 $ · 16 % (nec. 38 %) · t -20.8 · 2473 | -0.92 $ · 22 % (nec. 45 %) · t -6.4 · 217 | -2.92 $ · 11 % (nec. 70 %) · t -21.1 · 287 | -2.21 $ · 11 % (nec. 56 %) · t -26.1 · 982 | -0.56 $ · 6 % (nec. 35 %) · t -4.7 · 83 |
| todo a +20 %, stop −30 % | -0.95 $ · 64 % (nec. 86 %) · t -17.8 · 1891 | -0.67 $ · 58 % (nec. 81 %) · t -9.3 · 541 | -0.76 $ · 65 % (nec. 84 %) · t -8.7 · 594 | -0.79 $ · 44 % (nec. 77 %) · t -28.2 · 2473 | -0.71 $ · 47 % (nec. 77 %) · t -7.9 · 217 | -1.12 $ · 60 % (nec. 87 %) · t -8.3 · 287 | -1.26 $ · 49 % (nec. 84 %) · t -17.0 · 982 | -0.55 $ · 10 % (nec. 56 %) · t -5.0 · 83 |
| todo a +30 %, stop −20 % | -1.18 $ · 50 % (nec. 76 %) · t -19.5 · 1891 | -0.69 $ · 41 % (nec. 65 %) · t -9.2 · 541 | -0.78 $ · 52 % (nec. 72 %) · t -8.1 · 594 | -0.75 $ · 29 % (nec. 59 %) · t -27.7 · 2473 | -0.72 $ · 28 % (nec. 58 %) · t -9.2 · 217 | -1.27 $ · 46 % (nec. 76 %) · t -8.6 · 287 | -1.25 $ · 41 % (nec. 73 %) · t -15.7 · 982 | -0.56 $ · 7 % (nec. 48 %) · t -5.1 · 83 |
| todo a +50 %, stop −30 % | -1.66 $ · 39 % (nec. 66 %) · t -22.8 · 1891 | -0.75 $ · 38 % (nec. 55 %) · t -7.4 · 541 | -1.06 $ · 44 % (nec. 63 %) · t -8.5 · 594 | -0.85 $ · 27 % (nec. 49 %) · t -23.2 · 2473 | -0.65 $ · 33 % (nec. 51 %) · t -5.3 · 217 | -1.61 $ · 36 % (nec. 66 %) · t -9.4 · 287 | -1.33 $ · 37 % (nec. 63 %) · t -14.2 · 982 | -0.53 $ · 7 % (nec. 33 %) · t -4.3 · 83 |
| mitad a +30 %, resto a 2x o a 0 % | -1.68 $ · 33 % (nec. 68 %) · t -26.7 · 1891 | -0.86 $ · 45 % (nec. 71 %) · t -9.8 · 541 | -1.03 $ · 42 % (nec. 64 %) · t -9.2 · 594 | -0.86 $ · 36 % (nec. 67 %) · t -25.8 · 2473 | -0.78 $ · 38 % (nec. 66 %) · t -7.1 · 217 | -1.88 $ · 30 % (nec. 74 %) · t -13.1 · 287 | -1.29 $ · 35 % (nec. 62 %) · t -14.4 · 982 | -0.53 $ · 7 % (nec. 33 %) · t -4.2 · 83 |
| salir a los 30 min (stop −30 %) | +16.06 $ · 9 % (nec. 2 %) · t +0.9 · 1891 | -1.43 $ · 16 % (nec. 42 %) · t -10.7 · 541 | +54.20 $ · 9 % (nec. 1 %) · t +1.0 · 594 | -0.84 $ · 16 % (nec. 32 %) · t -13.5 · 2473 | -0.59 $ · 23 % (nec. 45 %) · t -4.9 · 217 | -2.94 $ · 10 % (nec. 77 %) · t -20.3 · 287 | -2.99 $ · 9 % (nec. 61 %) · t -34.8 · 982 | -0.55 $ · 1 % (nec. 76 %) · t -5.4 · 83 |
| mitad a 2x, resto trailing 40 % | +3.54 $ · 13 % (nec. 7 %) · t +0.7 · 1891 | -1.21 $ · 19 % (nec. 40 %) · t -10.1 · 541 | +14.73 $ · 15 % (nec. 3 %) · t +0.9 · 594 | -0.94 $ · 16 % (nec. 33 %) · t -18.6 · 2473 | -0.81 $ · 23 % (nec. 41 %) · t -5.7 · 217 | -2.83 $ · 11 % (nec. 61 %) · t -19.0 · 287 | +26.81 $ · 12 % (nec. 1 %) · t +0.9 · 982 | -0.52 $ · 6 % (nec. 26 %) · t -3.9 · 83 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
