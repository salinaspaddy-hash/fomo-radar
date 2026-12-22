# Prueba en papel del radar

Actualizado: 2026-12-22 01:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1021** · abiertas: **28**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1021 | 10.7 % | 71 % | 12.3 % | -3731.65 $ | -3761.51 $ | -3.684 $ | -47.1 |
| Alertas de explosión | 675 | 8.4 % | 74 % | 10.8 % | -2678.93 $ | -2695.88 $ | -3.994 $ | -47.8 |
| Momentum | 336 | 14.9 % | 66 % | 15.8 % | -1040.37 $ | -1053.07 $ | -3.134 $ | -19.4 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 60 | 15.0 % | 48 % | 16.7 % | -144.14 $ | -148.95 $ | -2.482 $ | -4.7 |
| Sin filtro ENTRAR YA | 961 | 10.4 % | 73 % | 12.1 % | -3587.52 $ | -3612.56 $ | -3.759 $ | -49.8 |
| Anti-scam (todas) | 389 | 14.1 % | 62 % | 13.4 % | -1081.14 $ | -1105.57 $ | -2.842 $ | -19.6 |
| **Anti-scam desde 17/12 17:00** | 370 | 13.5 % | 63 % | 13.2 % | -1058.94 $ | -1082.50 $ | -2.926 $ | -20.1 |
| Rechazadas por anti-scam | 632 | 8.5 % | 78 % | 11.7 % | -2650.52 $ | -2655.94 $ | -4.202 $ | -50.6 |
| **Anti-scam v2 desde 17/12 18:50** | 260 | 13.8 % | 61 % | 12.7 % | -720.93 $ | -738.04 $ | -2.839 $ | -15.6 |
| Rechazadas por v2 (desde 17/12 18:50) | 701 | 9.3 % | 76 % | 12.6 % | -2847.05 $ | -2857.72 $ | -4.077 $ | -49.4 |

Cierres: liquidez desaparecida (rug): 715, stop -30 %: 232, cierre a las 24h: 38, TP hecho; resto al stop: 36

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 109 | 14.7 % | 72 % | -344.96 $ | -352.93 $ | -3.238 $ | -13.1 |
| Azar + anti-scam v1 · plan | 94 | 17.0 % | 71 % | -273.50 $ | -280.96 $ | -2.989 $ | -10.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 407 | 18.9 % | 68 % | -1209.24 $ | -1220.81 $ | -3.000 $ | -18.3 |
| 20 holders + anti-scam v2 · plan | 157 | 19.7 % | 58 % | -366.65 $ | -375.64 $ | -2.393 $ | -8.9 |
| Control sin filtro · plan | 205 | 0.0 % | – | -853.06 $ | -864.07 $ | -4.215 $ | -32.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 26 · confluencia 102

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 53 | 17.0 % | 48 % | -65.32 $ | -69.02 $ | -1.302 $ | -4.0 |
| Copia top semanal · espejo | 53 | 24.5 % | 39 % | -32.83 $ | -36.42 $ | -0.687 $ | -1.4 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 51 | 25.5 % | 40 % | -31.79 $ | -35.13 $ | -0.689 $ | -1.3 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 47 | 12.8 % | 40 % | -63.56 $ | -66.64 $ | -1.418 $ | -3.9 |
| Copia anti-scam v2 · espejo | 47 | 19.1 % | 48 % | -52.41 $ | -55.12 $ | -1.173 $ | -3.3 |
| Confluencia anti-scam v2 · plan | 1115 | 14.5 % | 30 % | -1493.99 $ | -1582.25 $ | -1.419 $ | -10.3 |
| Confluencia (3+ top) · plan | 1293 | 13.8 % | 31 % | -1863.99 $ | -1965.44 $ | -1.520 $ | -12.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.46 $ · 6 % (nec. 66 %) · t -32.8 · 550 | -1.74 $ · 21 % (nec. 57 %) · t -6.7 · 135 | -2.76 $ · 9 % (nec. 54 %) · t -12.7 · 187 | -1.02 $ · 16 % (nec. 33 %) · t -7.0 · 500 | -0.88 $ · 22 % (nec. 44 %) · t -2.2 · 27 | -3.35 $ · 8 % (nec. 79 %) · t -13.0 · 73 | -2.96 $ · 7 % (nec. 69 %) · t -21.0 · 292 | -0.58 $ · 10 % (nec. 42 %) · t -2.1 · 21 |
| todo a +20 %, stop −30 % | -1.39 $ · 59 % (nec. 87 %) · t -12.7 · 550 | -0.89 $ · 56 % (nec. 83 %) · t -5.4 · 135 | -0.90 $ · 65 % (nec. 86 %) · t -5.4 · 187 | -0.85 $ · 47 % (nec. 79 %) · t -12.1 · 500 | -0.62 $ · 48 % (nec. 75 %) · t -2.7 · 27 | -0.90 $ · 68 % (nec. 88 %) · t -3.3 · 73 | -1.73 $ · 47 % (nec. 86 %) · t -11.5 · 292 | -0.65 $ · 10 % (nec. 68 %) · t -2.6 · 21 |
| todo a +30 %, stop −20 % | -1.66 $ · 46 % (nec. 78 %) · t -13.7 · 550 | -0.99 $ · 40 % (nec. 69 %) · t -5.5 · 135 | -1.00 $ · 52 % (nec. 75 %) · t -5.3 · 187 | -0.86 $ · 30 % (nec. 62 %) · t -12.6 · 500 | -0.43 $ · 37 % (nec. 55 %) · t -1.9 · 27 | -1.12 $ · 55 % (nec. 79 %) · t -3.6 · 73 | -1.70 $ · 40 % (nec. 77 %) · t -10.7 · 292 | -0.60 $ · 10 % (nec. 55 %) · t -2.4 · 21 |
| todo a +50 %, stop −30 % | -2.11 $ · 35 % (nec. 68 %) · t -15.2 · 550 | -1.03 $ · 37 % (nec. 59 %) · t -4.6 · 135 | -1.28 $ · 43 % (nec. 65 %) · t -5.5 · 187 | -1.00 $ · 26 % (nec. 51 %) · t -11.5 · 500 | -0.56 $ · 37 % (nec. 54 %) · t -1.7 · 27 | -1.79 $ · 38 % (nec. 70 %) · t -5.0 · 73 | -1.92 $ · 34 % (nec. 67 %) · t -10.5 · 292 | -0.58 $ · 10 % (nec. 41 %) · t -2.1 · 21 |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 28 % (nec. 70 %) · t -18.6 · 550 | -1.16 $ · 41 % (nec. 72 %) · t -5.8 · 135 | -1.39 $ · 37 % (nec. 66 %) · t -6.8 · 187 | -0.96 $ · 36 % (nec. 68 %) · t -11.9 · 500 | -0.68 $ · 48 % (nec. 79 %) · t -2.9 · 27 | -2.00 $ · 29 % (nec. 73 %) · t -6.8 · 73 | -1.83 $ · 31 % (nec. 64 %) · t -10.5 · 292 | -0.54 $ · 10 % (nec. 35 %) · t -1.9 · 21 |
| salir a los 30 min (stop −30 %) | -3.98 $ · 5 % (nec. 51 %) · t -34.6 · 550 | -1.63 $ · 16 % (nec. 38 %) · t -4.7 · 135 | -3.43 $ · 7 % (nec. 42 %) · t -12.8 · 187 | -0.77 $ · 17 % (nec. 30 %) · t -3.8 · 500 | -0.46 $ · 26 % (nec. 57 %) · t -2.5 · 27 | -3.72 $ · 4 % (nec. 86 %) · t -14.9 · 73 | -3.86 $ · 4 % (nec. 77 %) · t -32.1 · 292 | -0.58 $ · 0 % · t -2.5 · 21 |
| mitad a 2x, resto trailing 40 % | -3.18 $ · 9 % (nec. 48 %) · t -24.0 · 550 | -1.28 $ · 21 % (nec. 40 %) · t -4.4 · 135 | -2.45 $ · 12 % (nec. 43 %) · t -10.2 · 187 | -0.97 $ · 16 % (nec. 32 %) · t -7.0 · 500 | -1.01 $ · 22 % (nec. 51 %) · t -3.2 · 27 | -3.35 $ · 8 % (nec. 79 %) · t -13.0 · 73 | -2.81 $ · 8 % (nec. 52 %) · t -17.3 · 292 | -0.55 $ · 10 % (nec. 36 %) · t -1.9 · 21 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
