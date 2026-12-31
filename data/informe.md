# Prueba en papel del radar

Actualizado: 2026-12-31 10:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2612** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2612 | 14.2 % | 69 % | 16.7 % | -8714.15 $ | -8792.72 $ | -3.366 $ | -59.7 |
| Alertas de explosión | 1710 | 11.5 % | 70 % | 15.2 % | -6196.46 $ | -6246.01 $ | -3.653 $ | -55.2 |
| Momentum | 864 | 18.8 % | 67 % | 20.1 % | -2496.12 $ | -2524.55 $ | -2.922 $ | -27.9 |
| Smart money | 38 | 34.2 % | 57 % | 7.9 % | -21.56 $ | -22.15 $ | -0.583 $ | -2.1 |
| Filtro ENTRAR YA | 168 | 16.7 % | 53 % | 19.6 % | -359.82 $ | -374.66 $ | -2.230 $ | -8.8 |
| Sin filtro ENTRAR YA | 2444 | 14.1 % | 70 % | 16.5 % | -8354.33 $ | -8418.06 $ | -3.444 $ | -60.0 |
| Anti-scam (todas) | 872 | 17.2 % | 53 % | 16.6 % | -1944.51 $ | -2006.45 $ | -2.301 $ | -19.8 |
| **Anti-scam desde 17/12 17:00** | 853 | 17.0 % | 53 % | 16.6 % | -1922.32 $ | -1983.38 $ | -2.325 $ | -19.8 |
| Rechazadas por anti-scam | 1740 | 12.8 % | 80 % | 16.8 % | -6769.63 $ | -6786.27 $ | -3.900 $ | -68.0 |
| **Anti-scam v2 desde 17/12 18:50** | 591 | 16.8 % | 50 % | 15.2 % | -1266.19 $ | -1307.21 $ | -2.212 $ | -14.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 1961 | 13.5 % | 76 % | 17.4 % | -7284.28 $ | -7319.76 $ | -3.733 $ | -65.8 |

Cierres: liquidez desaparecida (rug): 1812, stop -30 %: 567, TP hecho; resto al stop: 119, cierre a las 24h: 114

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), Max (+17.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 393 | 12.2 % | 65 % | -1226.07 $ | -1255.14 $ | -3.194 $ | -23.6 |
| Azar + anti-scam v1 · plan | 364 | 13.2 % | 64 % | -1088.16 $ | -1116.35 $ | -3.067 $ | -21.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1237 | 19.6 % | 58 % | -2956.92 $ | -3004.01 $ | -2.428 $ | -19.9 |
| 20 holders + anti-scam v2 · plan | 542 | 15.7 % | 46 % | -1056.00 $ | -1091.24 $ | -2.013 $ | -13.6 |
| Control sin filtro · plan | 1073 | 1.0 % | 32 % | -4379.56 $ | -4435.33 $ | -4.134 $ | -56.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 17 · confluencia 119

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 280 | 22.1 % | 40 % | -262.98 $ | -282.60 $ | -1.009 $ | -5.6 |
| Copia top semanal · espejo | 278 | 22.7 % | 42 % | -270.94 $ | -290.15 $ | -1.044 $ | -5.1 |
| Copia backtest+ · plan | 30 | 23.3 % | 26 % | -4.66 $ | -7.19 $ | -0.240 $ | -0.3 |
| Copia backtest+ · espejo | 31 | 16.1 % | 16 % | +3.39 $ | +0.70 $ | +0.023 $ | +0.0 |
| Copia resto del top · espejo | 247 | 23.5 % | 47 % | -274.33 $ | -290.85 $ | -1.178 $ | -6.0 |
| Copia con 2+ traders vigilados · plan | 17 | 29.4 % | 38 % | -7.01 $ | -7.83 $ | -0.460 $ | -0.6 |
| Copia anti-scam v2 · plan | 251 | 22.3 % | 41 % | -233.23 $ | -250.30 $ | -0.997 $ | -5.7 |
| Copia anti-scam v2 · espejo | 249 | 23.3 % | 43 % | -236.05 $ | -252.83 $ | -1.015 $ | -5.0 |
| Confluencia anti-scam v2 · plan | 3630 | 15.2 % | 33 % | -4882.34 $ | -5166.91 $ | -1.423 $ | -21.0 |
| Confluencia (3+ top) · plan | 4356 | 15.0 % | 34 % | -6175.31 $ | -6513.46 $ | -1.495 $ | -24.7 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 18. Con backtest positivo (copia a 60 s, 7 días): Flipper_Ethh (+26 %), mistxyz (+10 %)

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
| plan actual (−30 %, mitad a 2x) | +3.73 $ · 11 % (nec. 5 %) · t +0.6 · 2079 | -1.40 $ · 18 % (nec. 47 %) · t -11.1 · 591 | -2.10 $ · 12 % (nec. 43 %) · t -11.1 · 656 | -1.02 $ · 16 % (nec. 36 %) · t -20.6 · 2798 | -0.93 $ · 22 % (nec. 45 %) · t -6.8 · 233 | -2.79 $ · 11 % (nec. 64 %) · t -20.3 · 343 | -2.14 $ · 11 % (nec. 56 %) · t -26.9 · 1096 | -0.52 $ · 6 % (nec. 34 %) · t -5.0 · 97 |
| todo a +20 %, stop −30 % | -0.90 $ · 65 % (nec. 86 %) · t -18.0 · 2079 | -0.65 $ · 58 % (nec. 81 %) · t -9.8 · 591 | -0.73 $ · 66 % (nec. 84 %) · t -8.9 · 656 | -0.79 $ · 44 % (nec. 77 %) · t -30.2 · 2798 | -0.70 $ · 48 % (nec. 77 %) · t -8.0 · 233 | -1.03 $ · 60 % (nec. 86 %) · t -8.6 · 343 | -1.18 $ · 51 % (nec. 83 %) · t -17.0 · 1096 | -0.52 $ · 9 % (nec. 55 %) · t -5.5 · 97 |
| todo a +30 %, stop −20 % | -1.13 $ · 50 % (nec. 76 %) · t -19.8 · 2079 | -0.68 $ · 41 % (nec. 64 %) · t -9.7 · 591 | -0.76 $ · 52 % (nec. 72 %) · t -8.4 · 656 | -0.75 $ · 29 % (nec. 59 %) · t -29.8 · 2798 | -0.74 $ · 27 % (nec. 58 %) · t -9.6 · 233 | -1.26 $ · 45 % (nec. 76 %) · t -9.5 · 343 | -1.15 $ · 43 % (nec. 73 %) · t -15.5 · 1096 | -0.52 $ · 7 % (nec. 45 %) · t -5.4 · 97 |
| todo a +50 %, stop −30 % | -1.58 $ · 40 % (nec. 66 %) · t -22.9 · 2079 | -0.74 $ · 37 % (nec. 55 %) · t -7.8 · 591 | -1.06 $ · 44 % (nec. 63 %) · t -9.0 · 656 | -0.86 $ · 26 % (nec. 49 %) · t -25.1 · 2798 | -0.64 $ · 33 % (nec. 51 %) · t -5.3 · 233 | -1.57 $ · 36 % (nec. 65 %) · t -10.1 · 343 | -1.22 $ · 38 % (nec. 62 %) · t -13.9 · 1096 | -0.49 $ · 7 % (nec. 33 %) · t -4.7 · 97 |
| mitad a +30 %, resto a 2x o a 0 % | -1.60 $ · 34 % (nec. 68 %) · t -26.8 · 2079 | -0.85 $ · 45 % (nec. 71 %) · t -10.3 · 591 | -1.01 $ · 42 % (nec. 64 %) · t -9.6 · 656 | -0.85 $ · 36 % (nec. 66 %) · t -27.3 · 2798 | -0.78 $ · 38 % (nec. 66 %) · t -7.3 · 233 | -1.84 $ · 31 % (nec. 75 %) · t -14.1 · 343 | -1.20 $ · 37 % (nec. 62 %) · t -14.2 · 1096 | -0.49 $ · 7 % (nec. 32 %) · t -4.5 · 97 |
| salir a los 30 min (stop −30 %) | +88.41 $ · 10 % (nec. 0 %) · t +1.9 · 2079 | -1.40 $ · 16 % (nec. 42 %) · t -11.2 · 591 | +48.82 $ · 10 % (nec. 1 %) · t +0.9 · 656 | -0.81 $ · 16 % (nec. 31 %) · t -13.3 · 2798 | -0.62 $ · 23 % (nec. 46 %) · t -5.3 · 233 | -2.81 $ · 10 % (nec. 76 %) · t -21.5 · 343 | -2.90 $ · 9 % (nec. 58 %) · t -34.8 · 1096 | -0.51 $ · 2 % (nec. 51 %) · t -5.7 · 97 |
| mitad a 2x, resto trailing 40 % | +31.55 $ · 14 % (nec. 1 %) · t +2.0 · 2079 | -1.17 $ · 19 % (nec. 39 %) · t -10.3 · 591 | +13.20 $ · 16 % (nec. 3 %) · t +0.9 · 656 | -0.93 $ · 16 % (nec. 33 %) · t -19.5 · 2798 | -0.83 $ · 22 % (nec. 41 %) · t -6.1 · 233 | -2.73 $ · 11 % (nec. 58 %) · t -19.8 · 343 | +53.88 $ · 13 % (nec. 1 %) · t +1.4 · 1096 | -0.48 $ · 6 % (nec. 27 %) · t -4.3 · 97 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
