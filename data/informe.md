# Prueba en papel del radar

Actualizado: 2026-12-21 08:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **867** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 867 | 9.8 % | 71 % | 11.4 % | -3206.83 $ | -3231.87 $ | -3.728 $ | -44.5 |
| Alertas de explosión | 572 | 7.5 % | 76 % | 10.0 % | -2302.05 $ | -2315.70 $ | -4.048 $ | -46.6 |
| Momentum | 285 | 14.0 % | 64 % | 14.7 % | -892.43 $ | -903.62 $ | -3.171 $ | -17.8 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 50 | 12.0 % | 39 % | 14.0 % | -116.69 $ | -120.57 $ | -2.411 $ | -3.9 |
| Sin filtro ENTRAR YA | 817 | 9.7 % | 74 % | 11.3 % | -3090.14 $ | -3111.30 $ | -3.808 $ | -47.8 |
| Anti-scam (todas) | 335 | 13.1 % | 60 % | 12.5 % | -944.25 $ | -964.87 $ | -2.880 $ | -18.2 |
| **Anti-scam desde 17/12 17:00** | 316 | 12.3 % | 61 % | 12.3 % | -922.05 $ | -941.80 $ | -2.980 $ | -18.7 |
| Rechazadas por anti-scam | 532 | 7.7 % | 81 % | 10.7 % | -2262.59 $ | -2267.00 $ | -4.261 $ | -49.8 |
| **Anti-scam v2 desde 17/12 18:50** | 222 | 12.6 % | 60 % | 11.7 % | -644.45 $ | -658.77 $ | -2.967 $ | -14.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 585 | 8.4 % | 78 % | 11.6 % | -2398.70 $ | -2407.35 $ | -4.115 $ | -47.3 |

Cierres: liquidez desaparecida (rug): 603, stop -30 %: 204, cierre a las 24h: 33, TP hecho; resto al stop: 27

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 87 | 18.4 % | 71 % | -248.43 $ | -255.11 $ | -2.932 $ | -10.0 |
| Azar + anti-scam v1 · plan | 75 | 21.3 % | 70 % | -192.26 $ | -198.44 $ | -2.646 $ | -8.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 323 | 18.3 % | 65 % | -965.19 $ | -974.23 $ | -3.016 $ | -15.6 |
| 20 holders + anti-scam v2 · plan | 122 | 18.0 % | 54 % | -300.20 $ | -307.34 $ | -2.519 $ | -7.9 |
| Control sin filtro · plan | 145 | 0.0 % | – | -600.00 $ | -608.08 $ | -4.194 $ | -26.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 92

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 34 | 23.5 % | 47 % | -30.37 $ | -32.39 $ | -0.953 $ | -2.0 |
| Copia top semanal · espejo | 34 | 29.4 % | 59 % | -35.68 $ | -37.66 $ | -1.108 $ | -2.4 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 32 | 31.2 % | 60 % | -34.63 $ | -36.37 $ | -1.137 $ | -2.3 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 29 | 17.2 % | 38 % | -30.40 $ | -31.91 $ | -1.101 $ | -2.0 |
| Copia anti-scam v2 · espejo | 29 | 24.1 % | 52 % | -35.71 $ | -37.18 $ | -1.282 $ | -2.4 |
| Confluencia anti-scam v2 · plan | 935 | 14.9 % | 31 % | -1231.53 $ | -1305.29 $ | -1.396 $ | -9.2 |
| Confluencia (3+ top) · plan | 1077 | 14.3 % | 31 % | -1513.48 $ | -1597.76 $ | -1.484 $ | -10.5 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 8. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.61 $ · 6 % (nec. 63 %) · t -29.4 · 418 | -1.79 $ · 20 % (nec. 54 %) · t -4.9 · 89 | -2.76 $ · 9 % (nec. 51 %) · t -10.5 · 146 | -0.96 $ · 16 % (nec. 31 %) · t -5.0 · 329 | -1.03 $ · 24 % (nec. 57 %) · t -3.1 · 21 | -3.05 $ · 11 % (nec. 78 %) · t -10.1 · 56 | -3.10 $ · 5 % (nec. 64 %) · t -19.1 · 227 | -0.89 $ · 9 % (nec. 96 %) · t -2.1 · 11 |
| todo a +20 %, stop −30 % | -1.33 $ · 61 % (nec. 87 %) · t -10.5 · 418 | -1.05 $ · 55 % (nec. 85 %) · t -4.8 · 89 | -0.78 $ · 68 % (nec. 86 %) · t -4.2 · 146 | -0.91 $ · 44 % (nec. 78 %) · t -10.7 · 329 | -0.39 $ · 57 % (nec. 74 %) · t -1.5 · 21 | -0.68 $ · 71 % (nec. 87 %) · t -2.4 · 56 | -1.87 $ · 46 % (nec. 86 %) · t -10.6 · 227 | -0.89 $ · 9 % (nec. 96 %) · t -2.1 · 11 |
| todo a +30 %, stop −20 % | -1.70 $ · 46 % (nec. 79 %) · t -12.1 · 418 | -1.27 $ · 35 % (nec. 71 %) · t -5.5 · 89 | -0.90 $ · 55 % (nec. 76 %) · t -4.2 · 146 | -0.92 $ · 27 % (nec. 61 %) · t -11.3 · 329 | -0.29 $ · 43 % (nec. 55 %) · t -1.1 · 21 | -0.91 $ · 57 % (nec. 78 %) · t -2.7 · 56 | -1.84 $ · 39 % (nec. 77 %) · t -9.9 · 227 | -0.89 $ · 9 % (nec. 96 %) · t -2.1 · 11 |
| todo a +50 %, stop −30 % | -2.27 $ · 34 % (nec. 68 %) · t -14.2 · 418 | -1.29 $ · 35 % (nec. 61 %) · t -4.5 · 89 | -1.26 $ · 45 % (nec. 66 %) · t -4.7 · 146 | -0.98 $ · 26 % (nec. 51 %) · t -9.2 · 329 | -0.38 $ · 43 % (nec. 55 %) · t -1.0 · 21 | -1.65 $ · 39 % (nec. 69 %) · t -4.1 · 56 | -2.05 $ · 33 % (nec. 67 %) · t -9.7 · 227 | -0.89 $ · 9 % (nec. 96 %) · t -2.1 · 11 |
| mitad a +30 %, resto a 2x o a 0 % | -2.30 $ · 25 % (nec. 68 %) · t -16.8 · 418 | -1.33 $ · 37 % (nec. 69 %) · t -5.0 · 89 | -1.29 $ · 39 % (nec. 65 %) · t -5.5 · 146 | -1.03 $ · 33 % (nec. 68 %) · t -10.7 · 329 | -0.46 $ · 57 % (nec. 78 %) · t -1.7 · 21 | -1.71 $ · 34 % (nec. 73 %) · t -5.1 · 56 | -1.95 $ · 31 % (nec. 65 %) · t -9.5 · 227 | -0.89 $ · 9 % (nec. 96 %) · t -2.1 · 11 |
| salir a los 30 min (stop −30 %) | -4.09 $ · 4 % (nec. 46 %) · t -29.8 · 418 | -1.74 $ · 13 % (nec. 33 %) · t -3.5 · 89 | -3.41 $ · 8 % (nec. 41 %) · t -10.2 · 146 | -0.78 $ · 16 % (nec. 27 %) · t -2.8 · 329 | -0.49 $ · 29 % (nec. 60 %) · t -2.2 · 21 | -3.48 $ · 5 % (nec. 86 %) · t -11.6 · 56 | -4.07 $ · 3 % (nec. 76 %) · t -31.9 · 227 | -0.84 $ · 0 % · t -1.9 · 11 |
| mitad a 2x, resto trailing 40 % | -3.36 $ · 8 % (nec. 46 %) · t -22.1 · 418 | -1.37 $ · 21 % (nec. 40 %) · t -3.6 · 89 | -2.46 $ · 12 % (nec. 43 %) · t -8.7 · 146 | -0.96 $ · 16 % (nec. 31 %) · t -5.3 · 329 | -0.99 $ · 24 % (nec. 54 %) · t -2.8 · 21 | -3.05 $ · 11 % (nec. 78 %) · t -10.1 · 56 | -2.93 $ · 7 % (nec. 48 %) · t -15.3 · 227 | -0.89 $ · 9 % (nec. 96 %) · t -2.1 · 11 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
