# Prueba en papel del radar

Actualizado: 2026-12-27 09:47 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2089** · abiertas: **23**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2089 | 12.9 % | 70 % | 14.8 % | -7283.59 $ | -7346.49 $ | -3.517 $ | -60.4 |
| Alertas de explosión | 1387 | 10.4 % | 73 % | 13.5 % | -5234.09 $ | -5274.03 $ | -3.802 $ | -60.0 |
| Momentum | 674 | 17.1 % | 66 % | 17.8 % | -2033.69 $ | -2056.18 $ | -3.051 $ | -25.6 |
| Smart money | 28 | 39.3 % | 60 % | 7.1 % | -15.81 $ | -16.28 $ | -0.581 $ | -1.6 |
| Filtro ENTRAR YA | 132 | 18.9 % | 53 % | 22.0 % | -267.94 $ | -279.67 $ | -2.119 $ | -7.1 |
| Sin filtro ENTRAR YA | 1957 | 12.5 % | 72 % | 14.3 % | -7015.65 $ | -7066.82 $ | -3.611 $ | -62.0 |
| Anti-scam (todas) | 733 | 16.2 % | 58 % | 16.1 % | -1814.34 $ | -1864.86 $ | -2.544 $ | -23.2 |
| **Anti-scam desde 17/12 17:00** | 714 | 16.0 % | 58 % | 16.1 % | -1792.14 $ | -1841.80 $ | -2.580 $ | -23.4 |
| Rechazadas por anti-scam | 1356 | 11.1 % | 78 % | 14.1 % | -5469.24 $ | -5481.63 $ | -4.042 $ | -64.2 |
| **Anti-scam v2 desde 17/12 18:50** | 497 | 15.1 % | 57 % | 14.5 % | -1229.97 $ | -1263.54 $ | -2.542 $ | -18.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 1532 | 12.2 % | 75 % | 15.1 % | -5889.94 $ | -5917.20 $ | -3.862 $ | -61.7 |

Cierres: liquidez desaparecida (rug): 1458, stop -30 %: 457, TP hecho; resto al stop: 92, cierre a las 24h: 82

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 270 | 13.0 % | 71 % | -864.74 $ | -884.55 $ | -3.276 $ | -21.6 |
| Azar + anti-scam v1 · plan | 247 | 14.2 % | 70 % | -757.43 $ | -776.49 $ | -3.144 $ | -19.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 949 | 18.8 % | 63 % | -2524.36 $ | -2556.03 $ | -2.693 $ | -24.6 |
| 20 holders + anti-scam v2 · plan | 396 | 15.7 % | 51 % | -844.97 $ | -868.82 $ | -2.194 $ | -13.6 |
| Control sin filtro · plan | 702 | 0.7 % | 33 % | -2898.65 $ | -2936.04 $ | -4.182 $ | -48.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 33 · confluencia 110

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 196 | 22.4 % | 39 % | -164.29 $ | -178.38 $ | -0.910 $ | -4.2 |
| Copia top semanal · espejo | 189 | 23.3 % | 39 % | -142.65 $ | -156.26 $ | -0.827 $ | -3.5 |
| Copia backtest+ · plan | 19 | 10.5 % | 30 % | -25.10 $ | -26.55 $ | -1.398 $ | -2.2 |
| Copia backtest+ · espejo | 19 | 15.8 % | 20 % | -4.61 $ | -6.24 $ | -0.328 $ | -0.4 |
| Copia resto del top · espejo | 170 | 24.1 % | 42 % | -138.04 $ | -150.02 $ | -0.882 $ | -3.6 |
| Copia con 2+ traders vigilados · plan | 9 | 33.3 % | 40 % | -3.28 $ | -3.66 $ | -0.407 $ | -0.3 |
| Copia anti-scam v2 · plan | 172 | 22.1 % | 40 % | -152.18 $ | -163.98 $ | -0.953 $ | -4.6 |
| Copia anti-scam v2 · espejo | 168 | 23.2 % | 42 % | -137.50 $ | -148.99 $ | -0.887 $ | -4.0 |
| Confluencia anti-scam v2 · plan | 2590 | 15.3 % | 33 % | -3502.41 $ | -3701.21 $ | -1.429 $ | -17.9 |
| Confluencia (3+ top) · plan | 3103 | 15.0 % | 34 % | -4410.23 $ | -4646.69 $ | -1.497 $ | -20.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 18. Con backtest positivo (copia a 60 s, 7 días): CryptoHood55 (+13 %), TermiApes (+24 %), Manmemes (+5 %)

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
| plan actual (−30 %, mitad a 2x) | -3.20 $ · 8 % (nec. 65 %) · t -49.4 · 1436 | -1.64 $ · 18 % (nec. 56 %) · t -13.7 · 424 | -2.47 $ · 10 % (nec. 52 %) · t -18.6 · 453 | -1.03 $ · 16 % (nec. 37 %) · t -17.1 · 1901 | -0.81 $ · 25 % (nec. 45 %) · t -4.8 · 144 | -2.94 $ · 12 % (nec. 71 %) · t -18.4 · 216 | -2.46 $ · 9 % (nec. 62 %) · t -26.2 · 746 | -0.49 $ · 8 % (nec. 34 %) · t -3.6 · 63 |
| todo a +20 %, stop −30 % | -1.12 $ · 61 % (nec. 86 %) · t -17.6 · 1436 | -0.77 $ · 57 % (nec. 82 %) · t -9.0 · 424 | -0.86 $ · 64 % (nec. 85 %) · t -8.3 · 453 | -0.79 $ · 45 % (nec. 77 %) · t -24.4 · 1901 | -0.75 $ · 45 % (nec. 76 %) · t -6.9 · 144 | -0.92 $ · 65 % (nec. 87 %) · t -6.0 · 216 | -1.48 $ · 46 % (nec. 84 %) · t -16.6 · 746 | -0.51 $ · 11 % (nec. 56 %) · t -4.2 · 63 |
| todo a +30 %, stop −20 % | -1.39 $ · 47 % (nec. 77 %) · t -19.5 · 1436 | -0.81 $ · 40 % (nec. 66 %) · t -9.0 · 424 | -0.94 $ · 50 % (nec. 73 %) · t -8.2 · 453 | -0.77 $ · 29 % (nec. 59 %) · t -24.3 · 1901 | -0.71 $ · 29 % (nec. 58 %) · t -7.0 · 144 | -1.10 $ · 50 % (nec. 77 %) · t -6.5 · 216 | -1.45 $ · 39 % (nec. 75 %) · t -15.3 · 746 | -0.50 $ · 10 % (nec. 47 %) · t -4.1 · 63 |
| todo a +50 %, stop −30 % | -1.94 $ · 35 % (nec. 67 %) · t -23.1 · 1436 | -0.87 $ · 37 % (nec. 56 %) · t -7.3 · 424 | -1.25 $ · 42 % (nec. 64 %) · t -8.7 · 453 | -0.87 $ · 27 % (nec. 49 %) · t -20.5 · 1901 | -0.63 $ · 33 % (nec. 51 %) · t -4.2 · 144 | -1.41 $ · 40 % (nec. 67 %) · t -7.0 · 216 | -1.62 $ · 34 % (nec. 65 %) · t -14.8 · 746 | -0.46 $ · 10 % (nec. 32 %) · t -3.3 · 63 |
| mitad a +30 %, resto a 2x o a 0 % | -1.94 $ · 29 % (nec. 69 %) · t -27.0 · 1436 | -0.97 $ · 42 % (nec. 70 %) · t -9.2 · 424 | -1.23 $ · 39 % (nec. 65 %) · t -9.4 · 453 | -0.85 $ · 36 % (nec. 66 %) · t -22.0 · 1901 | -0.71 $ · 40 % (nec. 65 %) · t -5.3 · 144 | -1.83 $ · 31 % (nec. 75 %) · t -11.2 · 216 | -1.53 $ · 32 % (nec. 62 %) · t -14.5 · 746 | -0.45 $ · 10 % (nec. 32 %) · t -3.1 · 63 |
| salir a los 30 min (stop −30 %) | -3.68 $ · 6 % (nec. 54 %) · t -52.3 · 1436 | -1.59 $ · 15 % (nec. 42 %) · t -10.3 · 424 | -3.25 $ · 7 % (nec. 47 %) · t -21.3 · 453 | -0.80 $ · 17 % (nec. 32 %) · t -10.6 · 1901 | -0.38 $ · 29 % (nec. 42 %) · t -2.3 · 144 | -3.09 $ · 10 % (nec. 82 %) · t -19.2 · 216 | -3.30 $ · 7 % (nec. 67 %) · t -35.5 · 746 | -0.51 $ · 2 % (nec. 75 %) · t -4.6 · 63 |
| mitad a 2x, resto trailing 40 % | -2.94 $ · 10 % (nec. 50 %) · t -37.4 · 1436 | -1.27 $ · 20 % (nec. 40 %) · t -8.9 · 424 | -2.17 $ · 14 % (nec. 45 %) · t -14.6 · 453 | -0.92 $ · 16 % (nec. 32 %) · t -15.4 · 1901 | -0.64 $ · 26 % (nec. 40 %) · t -3.4 · 144 | -2.88 $ · 12 % (nec. 64 %) · t -17.1 · 216 | -2.26 $ · 11 % (nec. 48 %) · t -20.6 · 746 | -0.44 $ · 8 % (nec. 25 %) · t -2.8 · 63 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
