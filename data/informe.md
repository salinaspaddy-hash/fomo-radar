# Prueba en papel del radar

Actualizado: 2026-12-31 13:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2628** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2628 | 14.2 % | 69 % | 16.7 % | -8750.97 $ | -8829.79 $ | -3.360 $ | -59.8 |
| Alertas de explosión | 1718 | 11.5 % | 70 % | 15.3 % | -6221.96 $ | -6271.70 $ | -3.651 $ | -55.3 |
| Momentum | 870 | 18.9 % | 67 % | 20.1 % | -2506.73 $ | -2535.22 $ | -2.914 $ | -27.9 |
| Smart money | 40 | 32.5 % | 56 % | 7.5 % | -22.28 $ | -22.87 $ | -0.572 $ | -2.1 |
| Filtro ENTRAR YA | 168 | 16.7 % | 53 % | 19.6 % | -359.82 $ | -374.66 $ | -2.230 $ | -8.8 |
| Sin filtro ENTRAR YA | 2460 | 14.1 % | 70 % | 16.5 % | -8391.15 $ | -8455.14 $ | -3.437 $ | -60.1 |
| Anti-scam (todas) | 876 | 17.2 % | 53 % | 16.6 % | -1947.36 $ | -2009.43 $ | -2.294 $ | -19.8 |
| **Anti-scam desde 17/12 17:00** | 857 | 17.0 % | 53 % | 16.6 % | -1925.16 $ | -1986.36 $ | -2.318 $ | -19.8 |
| Rechazadas por anti-scam | 1752 | 12.7 % | 80 % | 16.8 % | -6803.61 $ | -6820.37 $ | -3.893 $ | -68.0 |
| **Anti-scam v2 desde 17/12 18:50** | 594 | 16.8 % | 50 % | 15.2 % | -1267.10 $ | -1308.24 $ | -2.202 $ | -14.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 1974 | 13.5 % | 76 % | 17.5 % | -7320.20 $ | -7355.80 $ | -3.726 $ | -65.9 |

Cierres: liquidez desaparecida (rug): 1821, stop -30 %: 570, TP hecho; resto al stop: 119, cierre a las 24h: 118

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), Max (+17.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 397 | 12.1 % | 65 % | -1246.47 $ | -1275.67 $ | -3.213 $ | -23.9 |
| Azar + anti-scam v1 · plan | 366 | 13.1 % | 64 % | -1098.37 $ | -1126.69 $ | -3.078 $ | -21.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1243 | 19.7 % | 58 % | -2977.01 $ | -3024.23 $ | -2.433 $ | -20.0 |
| 20 holders + anti-scam v2 · plan | 544 | 15.8 % | 46 % | -1061.07 $ | -1096.32 $ | -2.015 $ | -13.7 |
| Control sin filtro · plan | 1087 | 1.1 % | 33 % | -4428.04 $ | -4484.38 $ | -4.125 $ | -57.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 15 · confluencia 128

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 282 | 22.3 % | 40 % | -259.35 $ | -279.26 $ | -0.990 $ | -5.5 |
| Copia top semanal · espejo | 282 | 22.7 % | 42 % | -272.05 $ | -291.76 $ | -1.035 $ | -5.0 |
| Copia backtest+ · plan | 30 | 23.3 % | 26 % | -4.66 $ | -7.19 $ | -0.240 $ | -0.3 |
| Copia backtest+ · espejo | 31 | 16.1 % | 16 % | +3.39 $ | +0.70 $ | +0.023 $ | +0.0 |
| Copia resto del top · espejo | 251 | 23.5 % | 47 % | -275.44 $ | -292.45 $ | -1.165 $ | -6.0 |
| Copia con 2+ traders vigilados · plan | 17 | 29.4 % | 38 % | -7.01 $ | -7.83 $ | -0.460 $ | -0.6 |
| Copia anti-scam v2 · plan | 253 | 22.5 % | 41 % | -229.60 $ | -246.96 $ | -0.976 $ | -5.5 |
| Copia anti-scam v2 · espejo | 253 | 23.3 % | 43 % | -237.16 $ | -254.43 $ | -1.006 $ | -4.9 |
| Confluencia anti-scam v2 · plan | 3660 | 15.1 % | 33 % | -4941.09 $ | -5227.61 $ | -1.428 $ | -21.2 |
| Confluencia (3+ top) · plan | 4390 | 15.0 % | 34 % | -6241.68 $ | -6582.18 $ | -1.499 $ | -24.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 20. Con backtest positivo (copia a 60 s, 7 días): mistxyz (+10 %), paperhandcosmic (+7 %)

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
| plan actual (−30 %, mitad a 2x) | +3.69 $ · 11 % (nec. 5 %) · t +0.6 · 2095 | -1.40 $ · 18 % (nec. 47 %) · t -11.1 · 593 | -2.09 $ · 12 % (nec. 44 %) · t -11.1 · 661 | -1.03 $ · 16 % (nec. 36 %) · t -20.9 · 2834 | -0.91 $ · 22 % (nec. 45 %) · t -6.6 · 235 | -2.80 $ · 11 % (nec. 64 %) · t -20.5 · 346 | -2.15 $ · 11 % (nec. 56 %) · t -27.2 · 1108 | -0.52 $ · 6 % (nec. 34 %) · t -5.1 · 98 |
| todo a +20 %, stop −30 % | -0.90 $ · 65 % (nec. 86 %) · t -18.0 · 2095 | -0.65 $ · 58 % (nec. 81 %) · t -9.7 · 593 | -0.73 $ · 66 % (nec. 84 %) · t -8.9 · 661 | -0.80 $ · 44 % (nec. 77 %) · t -30.4 · 2834 | -0.69 $ · 48 % (nec. 77 %) · t -7.9 · 235 | -1.05 $ · 60 % (nec. 87 %) · t -8.8 · 346 | -1.18 $ · 51 % (nec. 83 %) · t -17.0 · 1108 | -0.52 $ · 9 % (nec. 55 %) · t -5.5 · 98 |
| todo a +30 %, stop −20 % | -1.12 $ · 50 % (nec. 76 %) · t -19.9 · 2095 | -0.67 $ · 41 % (nec. 64 %) · t -9.6 · 593 | -0.76 $ · 52 % (nec. 72 %) · t -8.4 · 661 | -0.76 $ · 29 % (nec. 59 %) · t -30.1 · 2834 | -0.72 $ · 28 % (nec. 58 %) · t -9.4 · 235 | -1.29 $ · 44 % (nec. 76 %) · t -9.7 · 346 | -1.15 $ · 43 % (nec. 73 %) · t -15.6 · 1108 | -0.52 $ · 7 % (nec. 45 %) · t -5.5 · 98 |
| todo a +50 %, stop −30 % | -1.58 $ · 40 % (nec. 66 %) · t -23.0 · 2095 | -0.73 $ · 37 % (nec. 54 %) · t -7.7 · 593 | -1.05 $ · 44 % (nec. 63 %) · t -9.0 · 661 | -0.87 $ · 26 % (nec. 49 %) · t -25.4 · 2834 | -0.61 $ · 34 % (nec. 51 %) · t -5.1 · 235 | -1.59 $ · 35 % (nec. 65 %) · t -10.3 · 346 | -1.22 $ · 38 % (nec. 62 %) · t -14.0 · 1108 | -0.49 $ · 7 % (nec. 33 %) · t -4.7 · 98 |
| mitad a +30 %, resto a 2x o a 0 % | -1.60 $ · 34 % (nec. 68 %) · t -26.9 · 2095 | -0.85 $ · 45 % (nec. 71 %) · t -10.3 · 593 | -1.01 $ · 43 % (nec. 64 %) · t -9.6 · 661 | -0.86 $ · 36 % (nec. 66 %) · t -27.7 · 2834 | -0.76 $ · 38 % (nec. 65 %) · t -7.1 · 235 | -1.86 $ · 31 % (nec. 75 %) · t -14.3 · 346 | -1.21 $ · 37 % (nec. 62 %) · t -14.3 · 1108 | -0.49 $ · 7 % (nec. 32 %) · t -4.6 · 98 |
| salir a los 30 min (stop −30 %) | +87.72 $ · 11 % (nec. 0 %) · t +1.9 · 2095 | -1.39 $ · 16 % (nec. 42 %) · t -11.2 · 593 | +48.44 $ · 10 % (nec. 1 %) · t +0.9 · 661 | -0.82 $ · 16 % (nec. 31 %) · t -13.6 · 2834 | -0.61 $ · 24 % (nec. 46 %) · t -5.3 · 235 | -2.82 $ · 10 % (nec. 77 %) · t -21.7 · 346 | -2.91 $ · 9 % (nec. 58 %) · t -35.1 · 1108 | -0.51 $ · 2 % (nec. 51 %) · t -5.7 · 98 |
| mitad a 2x, resto trailing 40 % | +31.30 $ · 14 % (nec. 1 %) · t +2.0 · 2095 | -1.17 $ · 19 % (nec. 39 %) · t -10.3 · 593 | +13.09 $ · 16 % (nec. 3 %) · t +0.9 · 661 | -0.94 $ · 16 % (nec. 33 %) · t -19.9 · 2834 | -0.81 $ · 23 % (nec. 41 %) · t -5.9 · 235 | -2.74 $ · 11 % (nec. 58 %) · t -20.0 · 346 | +53.27 $ · 13 % (nec. 1 %) · t +1.4 · 1108 | -0.48 $ · 6 % (nec. 26 %) · t -4.3 · 98 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
