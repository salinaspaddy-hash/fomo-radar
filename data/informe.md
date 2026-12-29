# Prueba en papel del radar

Actualizado: 2026-12-29 03:19 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2365** · abiertas: **13**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2365 | 13.6 % | 70 % | 15.9 % | -8063.61 $ | -8134.08 $ | -3.439 $ | -62.0 |
| Alertas de explosión | 1556 | 11.0 % | 73 % | 14.5 % | -5779.07 $ | -5823.16 $ | -3.742 $ | -61.3 |
| Momentum | 772 | 17.9 % | 66 % | 19.0 % | -2263.35 $ | -2289.25 $ | -2.965 $ | -26.5 |
| Smart money | 37 | 35.1 % | 58 % | 8.1 % | -21.19 $ | -21.66 $ | -0.585 $ | -2.0 |
| Filtro ENTRAR YA | 150 | 18.0 % | 52 % | 20.7 % | -311.97 $ | -325.22 $ | -2.168 $ | -7.8 |
| Sin filtro ENTRAR YA | 2215 | 13.3 % | 72 % | 15.6 % | -7751.64 $ | -7808.86 $ | -3.525 $ | -63.3 |
| Anti-scam (todas) | 808 | 16.6 % | 57 % | 16.3 % | -1919.95 $ | -1975.96 $ | -2.445 $ | -23.3 |
| **Anti-scam desde 17/12 17:00** | 789 | 16.3 % | 57 % | 16.3 % | -1897.75 $ | -1952.89 $ | -2.475 $ | -23.4 |
| Rechazadas por anti-scam | 1557 | 12.1 % | 79 % | 15.7 % | -6143.66 $ | -6158.12 $ | -3.955 $ | -65.7 |
| **Anti-scam v2 desde 17/12 18:50** | 554 | 15.9 % | 55 % | 15.0 % | -1285.58 $ | -1323.16 $ | -2.388 $ | -18.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 1751 | 12.9 % | 76 % | 16.4 % | -6614.36 $ | -6645.16 $ | -3.795 $ | -64.1 |

Cierres: liquidez desaparecida (rug): 1644, stop -30 %: 515, TP hecho; resto al stop: 106, cierre a las 24h: 100

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), RUSHPAD (+11.57 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 314 | 12.1 % | 71 % | -1026.85 $ | -1049.65 $ | -3.343 $ | -24.4 |
| Azar + anti-scam v1 · plan | 288 | 13.2 % | 71 % | -904.24 $ | -926.16 $ | -3.216 $ | -22.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1062 | 19.4 % | 61 % | -2692.66 $ | -2730.31 $ | -2.571 $ | -24.1 |
| 20 holders + anti-scam v2 · plan | 454 | 15.6 % | 46 % | -912.91 $ | -941.76 $ | -2.074 $ | -12.6 |
| Control sin filtro · plan | 859 | 0.6 % | 34 % | -3573.40 $ | -3618.08 $ | -4.212 $ | -56.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 19 · confluencia 100

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 243 | 22.2 % | 39 % | -212.02 $ | -228.93 $ | -0.942 $ | -4.7 |
| Copia top semanal · espejo | 237 | 23.2 % | 39 % | -196.23 $ | -212.76 $ | -0.898 $ | -3.9 |
| Copia backtest+ · plan | 26 | 23.1 % | 25 % | -1.83 $ | -3.87 $ | -0.149 $ | -0.2 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 211 | 23.7 % | 44 % | -202.95 $ | -217.27 $ | -1.030 $ | -4.8 |
| Copia con 2+ traders vigilados · plan | 13 | 30.8 % | 39 % | -5.31 $ | -5.85 $ | -0.450 $ | -0.5 |
| Copia anti-scam v2 · plan | 215 | 22.3 % | 39 % | -182.80 $ | -197.28 $ | -0.918 $ | -4.6 |
| Copia anti-scam v2 · espejo | 209 | 23.9 % | 40 % | -161.87 $ | -176.09 $ | -0.843 $ | -3.6 |
| Confluencia anti-scam v2 · plan | 3020 | 15.0 % | 33 % | -4123.40 $ | -4356.97 $ | -1.443 $ | -19.7 |
| Confluencia (3+ top) · plan | 3603 | 14.8 % | 34 % | -5168.10 $ | -5443.63 $ | -1.511 $ | -23.0 |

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
| plan actual (−30 %, mitad a 2x) | -2.98 $ · 9 % (nec. 64 %) · t -48.6 · 1754 | -1.53 $ · 19 % (nec. 53 %) · t -14.0 · 507 | -2.36 $ · 10 % (nec. 52 %) · t -19.7 · 544 | -1.04 $ · 16 % (nec. 37 %) · t -19.3 · 2268 | -0.91 $ · 22 % (nec. 45 %) · t -6.0 · 202 | -2.97 $ · 11 % (nec. 71 %) · t -20.9 · 263 | -2.29 $ · 10 % (nec. 56 %) · t -25.5 · 886 | -0.49 $ · 7 % (nec. 33 %) · t -3.9 · 69 |
| todo a +20 %, stop −30 % | -0.99 $ · 64 % (nec. 86 %) · t -17.6 · 1754 | -0.66 $ · 59 % (nec. 81 %) · t -8.9 · 507 | -0.80 $ · 65 % (nec. 85 %) · t -8.6 · 544 | -0.79 $ · 45 % (nec. 77 %) · t -26.6 · 2268 | -0.71 $ · 48 % (nec. 77 %) · t -7.6 · 202 | -1.13 $ · 60 % (nec. 87 %) · t -8.0 · 263 | -1.33 $ · 48 % (nec. 84 %) · t -16.8 · 886 | -0.50 $ · 10 % (nec. 55 %) · t -4.5 · 69 |
| todo a +30 %, stop −20 % | -1.22 $ · 49 % (nec. 76 %) · t -19.4 · 1754 | -0.70 $ · 41 % (nec. 65 %) · t -8.9 · 507 | -0.84 $ · 51 % (nec. 73 %) · t -8.3 · 544 | -0.75 $ · 30 % (nec. 59 %) · t -26.3 · 2268 | -0.72 $ · 28 % (nec. 58 %) · t -8.8 · 202 | -1.29 $ · 45 % (nec. 76 %) · t -8.4 · 263 | -1.30 $ · 41 % (nec. 74 %) · t -15.4 · 886 | -0.49 $ · 9 % (nec. 46 %) · t -4.4 · 69 |
| todo a +50 %, stop −30 % | -1.74 $ · 38 % (nec. 67 %) · t -22.9 · 1754 | -0.75 $ · 38 % (nec. 55 %) · t -7.1 · 507 | -1.16 $ · 43 % (nec. 63 %) · t -8.9 · 544 | -0.85 $ · 27 % (nec. 49 %) · t -22.0 · 2268 | -0.66 $ · 33 % (nec. 51 %) · t -5.1 · 202 | -1.63 $ · 36 % (nec. 66 %) · t -9.1 · 263 | -1.42 $ · 36 % (nec. 63 %) · t -14.4 · 886 | -0.45 $ · 9 % (nec. 32 %) · t -3.5 · 69 |
| mitad a +30 %, resto a 2x o a 0 % | -1.73 $ · 33 % (nec. 68 %) · t -26.6 · 1754 | -0.85 $ · 45 % (nec. 71 %) · t -9.2 · 507 | -1.11 $ · 41 % (nec. 64 %) · t -9.3 · 544 | -0.85 $ · 36 % (nec. 67 %) · t -24.4 · 2268 | -0.78 $ · 38 % (nec. 66 %) · t -6.8 · 202 | -1.95 $ · 29 % (nec. 75 %) · t -13.2 · 263 | -1.37 $ · 34 % (nec. 63 %) · t -14.4 · 886 | -0.45 $ · 9 % (nec. 31 %) · t -3.4 · 69 |
| salir a los 30 min (stop −30 %) | +17.20 $ · 8 % (nec. 2 %) · t +0.9 · 1754 | -1.48 $ · 16 % (nec. 43 %) · t -10.7 · 507 | +59.00 $ · 8 % (nec. 0 %) · t +0.9 · 544 | -0.82 $ · 16 % (nec. 32 %) · t -12.3 · 2268 | -0.58 $ · 25 % (nec. 45 %) · t -4.5 · 202 | -3.03 $ · 10 % (nec. 83 %) · t -20.8 · 263 | -3.09 $ · 8 % (nec. 62 %) · t -34.3 · 886 | -0.49 $ · 1 % (nec. 74 %) · t -4.9 · 69 |
| mitad a 2x, resto trailing 40 % | +3.74 $ · 13 % (nec. 6 %) · t +0.7 · 1754 | -1.20 $ · 20 % (nec. 39 %) · t -9.5 · 507 | +16.04 $ · 15 % (nec. 2 %) · t +0.9 · 544 | -0.93 $ · 16 % (nec. 33 %) · t -17.3 · 2268 | -0.81 $ · 23 % (nec. 41 %) · t -5.4 · 202 | -2.89 $ · 11 % (nec. 62 %) · t -19.0 · 263 | -2.08 $ · 12 % (nec. 44 %) · t -18.7 · 886 | -0.44 $ · 7 % (nec. 24 %) · t -3.1 · 69 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
