# Prueba en papel del radar

Actualizado: 2026-12-22 00:49 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1016** · abiertas: **28**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1016 | 10.5 % | 72 % | 12.2 % | -3733.16 $ | -3762.69 $ | -3.703 $ | -47.8 |
| Alertas de explosión | 672 | 8.3 % | 76 % | 10.7 % | -2679.29 $ | -2695.90 $ | -4.012 $ | -48.8 |
| Momentum | 334 | 14.7 % | 66 % | 15.6 % | -1041.52 $ | -1054.23 $ | -3.156 $ | -19.5 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 60 | 15.0 % | 48 % | 16.7 % | -144.14 $ | -148.95 $ | -2.482 $ | -4.7 |
| Sin filtro ENTRAR YA | 956 | 10.3 % | 74 % | 11.9 % | -3589.02 $ | -3613.74 $ | -3.780 $ | -50.7 |
| Anti-scam (todas) | 387 | 14.2 % | 62 % | 13.4 % | -1076.41 $ | -1100.74 $ | -2.844 $ | -19.5 |
| **Anti-scam desde 17/12 17:00** | 368 | 13.6 % | 63 % | 13.3 % | -1054.21 $ | -1077.67 $ | -2.928 $ | -20.0 |
| Rechazadas por anti-scam | 629 | 8.3 % | 81 % | 11.4 % | -2656.74 $ | -2661.95 $ | -4.232 $ | -52.7 |
| **Anti-scam v2 desde 17/12 18:50** | 258 | 14.0 % | 61 % | 12.8 % | -716.21 $ | -733.21 $ | -2.842 $ | -15.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 698 | 9.0 % | 78 % | 12.3 % | -2853.27 $ | -2863.72 $ | -4.103 $ | -51.0 |

Cierres: liquidez desaparecida (rug): 713, stop -30 %: 230, cierre a las 24h: 38, TP hecho; resto al stop: 35

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), e/opt (+5.03 $, new_alerts)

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
| 20 holders · plan | 406 | 19.0 % | 68 % | -1206.03 $ | -1217.51 $ | -2.999 $ | -18.2 |
| 20 holders + anti-scam v2 · plan | 156 | 19.9 % | 58 % | -363.44 $ | -372.34 $ | -2.387 $ | -8.9 |
| Control sin filtro · plan | 204 | 0.0 % | – | -847.96 $ | -858.90 $ | -4.210 $ | -31.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 22 · confluencia 105

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 51 | 17.6 % | 48 % | -60.83 $ | -64.43 $ | -1.263 $ | -3.7 |
| Copia top semanal · espejo | 53 | 24.5 % | 39 % | -32.83 $ | -36.42 $ | -0.687 $ | -1.4 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 51 | 25.5 % | 40 % | -31.79 $ | -35.13 $ | -0.689 $ | -1.3 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 45 | 13.3 % | 40 % | -59.06 $ | -62.05 $ | -1.379 $ | -3.6 |
| Copia anti-scam v2 · espejo | 47 | 19.1 % | 48 % | -52.41 $ | -55.12 $ | -1.173 $ | -3.3 |
| Confluencia anti-scam v2 · plan | 1105 | 14.6 % | 30 % | -1469.93 $ | -1557.66 $ | -1.410 $ | -10.1 |
| Confluencia (3+ top) · plan | 1281 | 13.9 % | 31 % | -1833.26 $ | -1934.01 $ | -1.510 $ | -11.8 |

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
| plan actual (−30 %, mitad a 2x) | -3.47 $ · 6 % (nec. 66 %) · t -32.9 · 546 | -1.76 $ · 20 % (nec. 57 %) · t -6.7 · 133 | -2.76 $ · 9 % (nec. 54 %) · t -12.6 · 186 | -1.01 $ · 16 % (nec. 33 %) · t -6.9 · 496 | -0.88 $ · 22 % (nec. 44 %) · t -2.2 · 27 | -3.37 $ · 8 % (nec. 79 %) · t -13.0 · 72 | -2.96 $ · 7 % (nec. 69 %) · t -20.9 · 291 | -0.58 $ · 10 % (nec. 42 %) · t -2.1 · 21 |
| todo a +20 %, stop −30 % | -1.40 $ · 58 % (nec. 87 %) · t -12.6 · 546 | -0.91 $ · 56 % (nec. 83 %) · t -5.5 · 133 | -0.90 $ · 65 % (nec. 86 %) · t -5.4 · 186 | -0.86 $ · 47 % (nec. 79 %) · t -12.2 · 496 | -0.62 $ · 48 % (nec. 75 %) · t -2.7 · 27 | -0.92 $ · 68 % (nec. 88 %) · t -3.4 · 72 | -1.74 $ · 47 % (nec. 86 %) · t -11.5 · 291 | -0.65 $ · 10 % (nec. 68 %) · t -2.6 · 21 |
| todo a +30 %, stop −20 % | -1.66 $ · 45 % (nec. 78 %) · t -13.7 · 546 | -1.02 $ · 39 % (nec. 70 %) · t -5.7 · 133 | -1.01 $ · 52 % (nec. 75 %) · t -5.4 · 186 | -0.86 $ · 30 % (nec. 62 %) · t -12.5 · 496 | -0.43 $ · 37 % (nec. 55 %) · t -1.9 · 27 | -1.15 $ · 54 % (nec. 79 %) · t -3.7 · 72 | -1.71 $ · 40 % (nec. 77 %) · t -10.7 · 291 | -0.60 $ · 10 % (nec. 55 %) · t -2.4 · 21 |
| todo a +50 %, stop −30 % | -2.13 $ · 34 % (nec. 68 %) · t -15.3 · 546 | -1.08 $ · 36 % (nec. 59 %) · t -4.8 · 133 | -1.30 $ · 43 % (nec. 65 %) · t -5.6 · 186 | -1.00 $ · 26 % (nec. 51 %) · t -11.4 · 496 | -0.56 $ · 37 % (nec. 54 %) · t -1.7 · 27 | -1.84 $ · 38 % (nec. 70 %) · t -5.1 · 72 | -1.92 $ · 34 % (nec. 67 %) · t -10.5 · 291 | -0.58 $ · 10 % (nec. 41 %) · t -2.1 · 21 |
| mitad a +30 %, resto a 2x o a 0 % | -2.21 $ · 27 % (nec. 70 %) · t -18.6 · 546 | -1.18 $ · 41 % (nec. 72 %) · t -5.9 · 133 | -1.39 $ · 37 % (nec. 66 %) · t -6.8 · 186 | -0.97 $ · 36 % (nec. 68 %) · t -12.0 · 496 | -0.68 $ · 48 % (nec. 79 %) · t -2.9 · 27 | -2.03 $ · 28 % (nec. 72 %) · t -6.9 · 72 | -1.84 $ · 31 % (nec. 64 %) · t -10.5 · 291 | -0.54 $ · 10 % (nec. 35 %) · t -1.9 · 21 |
| salir a los 30 min (stop −30 %) | -3.99 $ · 5 % (nec. 50 %) · t -34.7 · 546 | -1.67 $ · 15 % (nec. 38 %) · t -4.7 · 133 | -3.44 $ · 7 % (nec. 42 %) · t -12.8 · 186 | -0.78 $ · 17 % (nec. 30 %) · t -3.8 · 496 | -0.46 $ · 26 % (nec. 57 %) · t -2.5 · 27 | -3.76 $ · 4 % (nec. 86 %) · t -15.2 · 72 | -3.87 $ · 4 % (nec. 77 %) · t -32.0 · 291 | -0.58 $ · 0 % · t -2.5 · 21 |
| mitad a 2x, resto trailing 40 % | -3.20 $ · 9 % (nec. 47 %) · t -24.2 · 546 | -1.32 $ · 21 % (nec. 40 %) · t -4.5 · 133 | -2.46 $ · 12 % (nec. 43 %) · t -10.1 · 186 | -0.97 $ · 16 % (nec. 32 %) · t -7.0 · 496 | -1.01 $ · 22 % (nec. 51 %) · t -3.2 · 27 | -3.37 $ · 8 % (nec. 79 %) · t -13.0 · 72 | -2.81 $ · 8 % (nec. 52 %) · t -17.2 · 291 | -0.55 $ · 10 % (nec. 36 %) · t -1.9 · 21 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
