# Prueba en papel del radar

Actualizado: 2026-12-29 04:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2372** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2372 | 13.6 % | 70 % | 15.9 % | -8085.65 $ | -8156.22 $ | -3.439 $ | -62.1 |
| Alertas de explosión | 1560 | 11.0 % | 73 % | 14.6 % | -5794.43 $ | -5838.52 $ | -3.743 $ | -61.4 |
| Momentum | 775 | 17.9 % | 66 % | 19.1 % | -2270.03 $ | -2296.05 $ | -2.963 $ | -26.6 |
| Smart money | 37 | 35.1 % | 58 % | 8.1 % | -21.19 $ | -21.66 $ | -0.585 $ | -2.0 |
| Filtro ENTRAR YA | 150 | 18.0 % | 52 % | 20.7 % | -311.97 $ | -325.22 $ | -2.168 $ | -7.8 |
| Sin filtro ENTRAR YA | 2222 | 13.3 % | 72 % | 15.6 % | -7773.68 $ | -7831.01 $ | -3.524 $ | -63.4 |
| Anti-scam (todas) | 809 | 16.6 % | 57 % | 16.3 % | -1921.73 $ | -1977.84 $ | -2.445 $ | -23.3 |
| **Anti-scam desde 17/12 17:00** | 790 | 16.3 % | 57 % | 16.3 % | -1899.53 $ | -1954.78 $ | -2.474 $ | -23.4 |
| Rechazadas por anti-scam | 1563 | 12.1 % | 79 % | 15.7 % | -6163.92 $ | -6178.38 $ | -3.953 $ | -65.8 |
| **Anti-scam v2 desde 17/12 18:50** | 555 | 15.9 % | 55 % | 15.0 % | -1287.36 $ | -1325.05 $ | -2.387 $ | -18.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 1757 | 12.9 % | 76 % | 16.5 % | -6634.62 $ | -6665.42 $ | -3.794 $ | -64.2 |

Cierres: liquidez desaparecida (rug): 1650, stop -30 %: 516, TP hecho; resto al stop: 106, cierre a las 24h: 100

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), RUSHPAD (+11.57 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 318 | 11.9 % | 71 % | -1041.28 $ | -1064.41 $ | -3.347 $ | -24.7 |
| Azar + anti-scam v1 · plan | 292 | 13.0 % | 71 % | -918.68 $ | -940.93 $ | -3.222 $ | -22.5 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1068 | 19.5 % | 61 % | -2699.47 $ | -2737.18 $ | -2.563 $ | -24.1 |
| 20 holders + anti-scam v2 · plan | 455 | 15.8 % | 46 % | -909.84 $ | -938.68 $ | -2.063 $ | -12.5 |
| Control sin filtro · plan | 868 | 0.6 % | 33 % | -3600.33 $ | -3645.70 $ | -4.200 $ | -56.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 18 · confluencia 102

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 244 | 22.5 % | 39 % | -211.86 $ | -228.78 $ | -0.938 $ | -4.7 |
| Copia top semanal · espejo | 238 | 23.5 % | 40 % | -196.08 $ | -212.61 $ | -0.893 $ | -3.9 |
| Copia backtest+ · plan | 26 | 23.1 % | 25 % | -1.83 $ | -3.87 $ | -0.149 $ | -0.2 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 212 | 24.1 % | 45 % | -202.79 $ | -217.11 $ | -1.024 $ | -4.8 |
| Copia con 2+ traders vigilados · plan | 13 | 30.8 % | 39 % | -5.31 $ | -5.85 $ | -0.450 $ | -0.5 |
| Copia anti-scam v2 · plan | 216 | 22.7 % | 39 % | -182.64 $ | -197.13 $ | -0.913 $ | -4.6 |
| Copia anti-scam v2 · espejo | 210 | 24.3 % | 40 % | -161.72 $ | -175.93 $ | -0.838 $ | -3.6 |
| Confluencia anti-scam v2 · plan | 3029 | 15.1 % | 33 % | -4122.76 $ | -4356.91 $ | -1.438 $ | -19.6 |
| Confluencia (3+ top) · plan | 3616 | 14.9 % | 34 % | -5180.84 $ | -5457.15 $ | -1.509 $ | -23.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): nftimm (+11 %)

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
| plan actual (−30 %, mitad a 2x) | -2.98 $ · 9 % (nec. 64 %) · t -48.5 · 1761 | -1.54 $ · 19 % (nec. 53 %) · t -14.1 · 508 | -2.35 $ · 10 % (nec. 52 %) · t -19.7 · 546 | -1.04 $ · 16 % (nec. 37 %) · t -19.3 · 2280 | -0.91 $ · 23 % (nec. 45 %) · t -6.0 · 203 | -2.98 $ · 10 % (nec. 71 %) · t -21.2 · 267 | -2.29 $ · 10 % (nec. 56 %) · t -25.5 · 890 | -0.49 $ · 7 % (nec. 33 %) · t -4.1 · 71 |
| todo a +20 %, stop −30 % | -0.99 $ · 64 % (nec. 86 %) · t -17.7 · 1761 | -0.66 $ · 59 % (nec. 81 %) · t -8.9 · 508 | -0.80 $ · 65 % (nec. 85 %) · t -8.6 · 546 | -0.79 $ · 45 % (nec. 77 %) · t -26.7 · 2280 | -0.71 $ · 48 % (nec. 77 %) · t -7.5 · 203 | -1.13 $ · 60 % (nec. 87 %) · t -8.1 · 267 | -1.32 $ · 48 % (nec. 84 %) · t -16.7 · 890 | -0.50 $ · 10 % (nec. 55 %) · t -4.7 · 71 |
| todo a +30 %, stop −20 % | -1.22 $ · 49 % (nec. 76 %) · t -19.4 · 1761 | -0.70 $ · 41 % (nec. 65 %) · t -8.9 · 508 | -0.84 $ · 51 % (nec. 73 %) · t -8.3 · 546 | -0.75 $ · 30 % (nec. 59 %) · t -26.3 · 2280 | -0.72 $ · 28 % (nec. 58 %) · t -8.8 · 203 | -1.31 $ · 45 % (nec. 76 %) · t -8.5 · 267 | -1.29 $ · 41 % (nec. 74 %) · t -15.3 · 890 | -0.50 $ · 8 % (nec. 46 %) · t -4.6 · 71 |
| todo a +50 %, stop −30 % | -1.73 $ · 38 % (nec. 67 %) · t -23.0 · 1761 | -0.75 $ · 38 % (nec. 55 %) · t -7.1 · 508 | -1.15 $ · 43 % (nec. 63 %) · t -8.8 · 546 | -0.85 $ · 27 % (nec. 49 %) · t -22.1 · 2280 | -0.66 $ · 33 % (nec. 51 %) · t -5.1 · 203 | -1.64 $ · 36 % (nec. 66 %) · t -9.3 · 267 | -1.41 $ · 36 % (nec. 63 %) · t -14.2 · 890 | -0.46 $ · 8 % (nec. 32 %) · t -3.7 · 71 |
| mitad a +30 %, resto a 2x o a 0 % | -1.73 $ · 33 % (nec. 68 %) · t -26.6 · 1761 | -0.86 $ · 45 % (nec. 71 %) · t -9.3 · 508 | -1.10 $ · 41 % (nec. 64 %) · t -9.3 · 546 | -0.85 $ · 36 % (nec. 67 %) · t -24.4 · 2280 | -0.78 $ · 38 % (nec. 66 %) · t -6.8 · 203 | -1.96 $ · 28 % (nec. 75 %) · t -13.4 · 267 | -1.36 $ · 34 % (nec. 63 %) · t -14.3 · 890 | -0.46 $ · 8 % (nec. 31 %) · t -3.5 · 71 |
| salir a los 30 min (stop −30 %) | +17.11 $ · 9 % (nec. 2 %) · t +0.9 · 1761 | -1.48 $ · 16 % (nec. 43 %) · t -10.7 · 508 | +58.78 $ · 8 % (nec. 0 %) · t +0.9 · 546 | -0.82 $ · 16 % (nec. 32 %) · t -12.3 · 2280 | -0.58 $ · 25 % (nec. 45 %) · t -4.5 · 203 | -3.02 $ · 10 % (nec. 81 %) · t -20.8 · 267 | -3.09 $ · 8 % (nec. 62 %) · t -34.5 · 890 | -0.49 $ · 1 % (nec. 74 %) · t -5.0 · 71 |
| mitad a 2x, resto trailing 40 % | +3.72 $ · 13 % (nec. 6 %) · t +0.7 · 1761 | -1.20 $ · 19 % (nec. 39 %) · t -9.6 · 508 | +15.97 $ · 15 % (nec. 2 %) · t +0.9 · 546 | -0.93 $ · 16 % (nec. 33 %) · t -17.3 · 2280 | -0.81 $ · 23 % (nec. 41 %) · t -5.4 · 203 | -2.90 $ · 10 % (nec. 62 %) · t -19.2 · 267 | -2.07 $ · 12 % (nec. 44 %) · t -18.7 · 890 | -0.44 $ · 7 % (nec. 24 %) · t -3.2 · 71 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
