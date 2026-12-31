# Prueba en papel del radar

Actualizado: 2026-12-31 21:05 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2656** · abiertas: **14**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2656 | 14.2 % | 69 % | 16.6 % | -8831.53 $ | -8911.49 $ | -3.355 $ | -60.2 |
| Alertas de explosión | 1735 | 11.4 % | 70 % | 15.1 % | -6282.34 $ | -6332.67 $ | -3.650 $ | -55.7 |
| Momentum | 881 | 18.8 % | 67 % | 20.0 % | -2526.92 $ | -2555.96 $ | -2.901 $ | -28.1 |
| Smart money | 40 | 32.5 % | 56 % | 7.5 % | -22.28 $ | -22.87 $ | -0.572 $ | -2.1 |
| Filtro ENTRAR YA | 168 | 16.7 % | 53 % | 19.6 % | -359.82 $ | -374.66 $ | -2.230 $ | -8.8 |
| Sin filtro ENTRAR YA | 2488 | 14.0 % | 70 % | 16.4 % | -8471.72 $ | -8536.84 $ | -3.431 $ | -60.5 |
| Anti-scam (todas) | 883 | 17.3 % | 53 % | 16.5 % | -1954.62 $ | -2017.25 $ | -2.285 $ | -19.9 |
| **Anti-scam desde 17/12 17:00** | 864 | 17.1 % | 54 % | 16.6 % | -1932.42 $ | -1994.19 $ | -2.308 $ | -19.9 |
| Rechazadas por anti-scam | 1773 | 12.6 % | 80 % | 16.6 % | -6876.91 $ | -6894.24 $ | -3.888 $ | -68.6 |
| **Anti-scam v2 desde 17/12 18:50** | 600 | 16.8 % | 50 % | 15.0 % | -1275.60 $ | -1317.16 $ | -2.195 $ | -14.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 1996 | 13.4 % | 76 % | 17.3 % | -7392.26 $ | -7428.58 $ | -3.722 $ | -66.3 |

Cierres: liquidez desaparecida (rug): 1830, stop -30 %: 586, cierre a las 24h: 120, TP hecho; resto al stop: 120

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), Max (+17.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 406 | 12.1 % | 65 % | -1261.37 $ | -1291.43 $ | -3.181 $ | -24.1 |
| Azar + anti-scam v1 · plan | 375 | 13.1 % | 64 % | -1113.26 $ | -1142.44 $ | -3.047 $ | -21.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1261 | 19.7 % | 58 % | -3013.28 $ | -3061.24 $ | -2.428 $ | -20.2 |
| 20 holders + anti-scam v2 · plan | 549 | 16.2 % | 46 % | -1062.95 $ | -1098.54 $ | -2.001 $ | -13.7 |
| Control sin filtro · plan | 1112 | 1.2 % | 33 % | -4526.32 $ | -4584.35 $ | -4.123 $ | -57.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 19 · confluencia 130

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 291 | 22.0 % | 41 % | -277.48 $ | -297.99 $ | -1.024 $ | -5.8 |
| Copia top semanal · espejo | 292 | 22.9 % | 42 % | -278.81 $ | -299.45 $ | -1.026 $ | -5.2 |
| Copia backtest+ · plan | 32 | 25.0 % | 28 % | -5.09 $ | -7.72 $ | -0.241 $ | -0.3 |
| Copia backtest+ · espejo | 33 | 18.2 % | 18 % | +3.60 $ | +0.80 $ | +0.024 $ | +0.0 |
| Copia resto del top · espejo | 259 | 23.6 % | 47 % | -282.42 $ | -300.25 $ | -1.159 $ | -6.1 |
| Copia con 2+ traders vigilados · plan | 17 | 29.4 % | 38 % | -7.01 $ | -7.83 $ | -0.460 $ | -0.6 |
| Copia anti-scam v2 · plan | 261 | 22.2 % | 41 % | -245.47 $ | -263.33 $ | -1.009 $ | -5.8 |
| Copia anti-scam v2 · espejo | 262 | 23.7 % | 43 % | -241.66 $ | -259.77 $ | -0.991 $ | -5.0 |
| Confluencia anti-scam v2 · plan | 3746 | 15.1 % | 33 % | -5059.38 $ | -5353.26 $ | -1.429 $ | -21.5 |
| Confluencia (3+ top) · plan | 4494 | 15.0 % | 34 % | -6393.74 $ | -6743.19 $ | -1.500 $ | -25.3 |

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
| plan actual (−30 %, mitad a 2x) | +3.67 $ · 12 % (nec. 6 %) · t +0.6 · 2128 | -1.39 $ · 18 % (nec. 47 %) · t -11.2 · 602 | -1.89 $ · 13 % (nec. 37 %) · t -7.4 · 673 | -1.03 $ · 16 % (nec. 37 %) · t -21.3 · 2900 | -0.92 $ · 22 % (nec. 45 %) · t -6.8 · 241 | -2.76 $ · 12 % (nec. 65 %) · t -20.4 · 352 | -2.14 $ · 11 % (nec. 56 %) · t -27.4 · 1130 | -0.53 $ · 6 % (nec. 35 %) · t -5.2 · 100 |
| todo a +20 %, stop −30 % | -0.90 $ · 65 % (nec. 86 %) · t -18.2 · 2128 | -0.65 $ · 58 % (nec. 81 %) · t -9.8 · 602 | -0.72 $ · 66 % (nec. 84 %) · t -8.9 · 673 | -0.80 $ · 44 % (nec. 77 %) · t -30.8 · 2900 | -0.68 $ · 49 % (nec. 77 %) · t -7.9 · 241 | -1.03 $ · 61 % (nec. 87 %) · t -8.7 · 352 | -1.18 $ · 51 % (nec. 83 %) · t -17.2 · 1130 | -0.53 $ · 9 % (nec. 55 %) · t -5.7 · 100 |
| todo a +30 %, stop −20 % | -1.13 $ · 50 % (nec. 76 %) · t -20.1 · 2128 | -0.67 $ · 41 % (nec. 64 %) · t -9.7 · 602 | -0.75 $ · 53 % (nec. 72 %) · t -8.4 · 673 | -0.76 $ · 29 % (nec. 59 %) · t -30.4 · 2900 | -0.72 $ · 28 % (nec. 58 %) · t -9.4 · 241 | -1.26 $ · 45 % (nec. 76 %) · t -9.6 · 352 | -1.15 $ · 43 % (nec. 72 %) · t -15.7 · 1130 | -0.52 $ · 7 % (nec. 45 %) · t -5.6 · 100 |
| todo a +50 %, stop −30 % | -1.57 $ · 39 % (nec. 66 %) · t -23.1 · 2128 | -0.73 $ · 37 % (nec. 54 %) · t -7.8 · 602 | -1.03 $ · 44 % (nec. 63 %) · t -8.9 · 673 | -0.87 $ · 26 % (nec. 49 %) · t -25.8 · 2900 | -0.63 $ · 33 % (nec. 51 %) · t -5.3 · 241 | -1.55 $ · 36 % (nec. 65 %) · t -10.2 · 352 | -1.21 $ · 38 % (nec. 62 %) · t -14.0 · 1130 | -0.50 $ · 7 % (nec. 33 %) · t -4.9 · 100 |
| mitad a +30 %, resto a 2x o a 0 % | -1.60 $ · 34 % (nec. 68 %) · t -27.1 · 2128 | -0.85 $ · 45 % (nec. 71 %) · t -10.5 · 602 | -1.00 $ · 43 % (nec. 64 %) · t -9.5 · 673 | -0.86 $ · 36 % (nec. 67 %) · t -28.0 · 2900 | -0.77 $ · 38 % (nec. 66 %) · t -7.4 · 241 | -1.82 $ · 32 % (nec. 75 %) · t -14.1 · 352 | -1.19 $ · 37 % (nec. 62 %) · t -14.3 · 1130 | -0.50 $ · 7 % (nec. 33 %) · t -4.7 · 100 |
| salir a los 30 min (stop −30 %) | +103.30 $ · 11 % (nec. 0 %) · t +2.1 · 2128 | -1.38 $ · 17 % (nec. 43 %) · t -11.3 · 602 | +47.91 $ · 11 % (nec. 1 %) · t +1.0 · 673 | -0.82 $ · 16 % (nec. 31 %) · t -13.8 · 2900 | -0.61 $ · 24 % (nec. 46 %) · t -5.4 · 241 | -2.76 $ · 11 % (nec. 75 %) · t -21.1 · 352 | -2.91 $ · 9 % (nec. 58 %) · t -35.6 · 1130 | -0.52 $ · 2 % (nec. 51 %) · t -5.9 · 100 |
| mitad a 2x, resto trailing 40 % | +35.80 $ · 14 % (nec. 1 %) · t +2.3 · 2128 | -1.16 $ · 19 % (nec. 39 %) · t -10.4 · 602 | +13.03 $ · 17 % (nec. 3 %) · t +0.9 · 673 | -0.94 $ · 16 % (nec. 33 %) · t -20.2 · 2900 | -0.83 $ · 22 % (nec. 41 %) · t -6.1 · 241 | -2.68 $ · 12 % (nec. 58 %) · t -19.3 · 352 | +52.20 $ · 13 % (nec. 1 %) · t +1.4 · 1130 | -0.49 $ · 6 % (nec. 27 %) · t -4.4 · 100 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
