# Prueba en papel del radar

Actualizado: 2026-12-22 07:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1070** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1070 | 10.7 % | 71 % | 12.4 % | -3905.27 $ | -3936.81 $ | -3.679 $ | -48.2 |
| Alertas de explosión | 711 | 8.3 % | 74 % | 10.8 % | -2826.22 $ | -2844.07 $ | -4.000 $ | -49.3 |
| Momentum | 348 | 15.2 % | 65 % | 16.1 % | -1061.60 $ | -1075.08 $ | -3.089 $ | -19.4 |
| Smart money | 11 | 18.2 % | 76 % | 0.0 % | -17.45 $ | -17.66 $ | -1.605 $ | -3.2 |
| Filtro ENTRAR YA | 64 | 15.6 % | 48 % | 17.2 % | -149.83 $ | -155.08 $ | -2.423 $ | -4.8 |
| Sin filtro ENTRAR YA | 1006 | 10.3 % | 73 % | 12.1 % | -3755.44 $ | -3781.73 $ | -3.759 $ | -50.9 |
| Anti-scam (todas) | 406 | 14.0 % | 61 % | 13.3 % | -1124.60 $ | -1150.30 $ | -2.833 $ | -20.0 |
| **Anti-scam desde 17/12 17:00** | 387 | 13.4 % | 62 % | 13.2 % | -1102.40 $ | -1127.23 $ | -2.913 $ | -20.5 |
| Rechazadas por anti-scam | 664 | 8.6 % | 78 % | 11.9 % | -2780.67 $ | -2786.51 $ | -4.197 $ | -51.6 |
| **Anti-scam v2 desde 17/12 18:50** | 272 | 13.6 % | 61 % | 12.5 % | -756.38 $ | -774.22 $ | -2.846 $ | -16.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 738 | 9.3 % | 76 % | 12.7 % | -2985.20 $ | -2996.83 $ | -4.061 $ | -50.2 |

Cierres: liquidez desaparecida (rug): 750, stop -30 %: 241, cierre a las 24h: 40, TP hecho; resto al stop: 39

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 120 | 15.0 % | 72 % | -376.91 $ | -385.81 $ | -3.215 $ | -13.7 |
| Azar + anti-scam v1 · plan | 104 | 17.3 % | 72 % | -300.35 $ | -308.75 $ | -2.969 $ | -11.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 434 | 19.4 % | 68 % | -1260.25 $ | -1272.75 $ | -2.933 $ | -18.4 |
| 20 holders + anti-scam v2 · plan | 170 | 18.8 % | 57 % | -392.65 $ | -402.49 $ | -2.368 $ | -9.5 |
| Control sin filtro · plan | 232 | 0.0 % | – | -955.99 $ | -968.82 $ | -4.176 $ | -33.4 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 40 · confluencia 99

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 65 | 13.8 % | 50 % | -99.30 $ | -103.82 $ | -1.597 $ | -5.6 |
| Copia top semanal · espejo | 77 | 24.7 % | 39 % | -46.03 $ | -51.92 $ | -0.674 $ | -1.8 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 75 | 25.3 % | 40 % | -44.98 $ | -50.63 $ | -0.675 $ | -1.8 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 56 | 10.7 % | 41 % | -88.29 $ | -91.92 $ | -1.641 $ | -5.2 |
| Copia anti-scam v2 · espejo | 68 | 22.1 % | 44 % | -55.06 $ | -59.81 $ | -0.880 $ | -3.0 |
| Confluencia anti-scam v2 · plan | 1182 | 14.6 % | 31 % | -1606.54 $ | -1699.55 $ | -1.438 $ | -10.9 |
| Confluencia (3+ top) · plan | 1381 | 13.9 % | 31 % | -2016.99 $ | -2124.63 $ | -1.538 $ | -12.8 |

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
| plan actual (−30 %, mitad a 2x) | -3.47 $ · 6 % (nec. 66 %) · t -34.2 · 581 | -1.77 $ · 20 % (nec. 57 %) · t -7.1 · 141 | -2.71 $ · 8 % (nec. 53 %) · t -12.7 · 192 | -1.01 $ · 17 % (nec. 34 %) · t -7.6 · 550 | -1.03 $ · 21 % (nec. 46 %) · t -2.5 · 28 | -3.30 $ · 8 % (nec. 79 %) · t -13.8 · 84 | -2.86 $ · 8 % (nec. 72 %) · t -20.8 · 310 | -0.57 $ · 8 % (nec. 41 %) · t -2.5 · 25 |
| todo a +20 %, stop −30 % | -1.37 $ · 59 % (nec. 87 %) · t -12.8 · 581 | -0.86 $ · 57 % (nec. 83 %) · t -5.4 · 141 | -0.87 $ · 65 % (nec. 85 %) · t -5.4 · 192 | -0.84 $ · 47 % (nec. 79 %) · t -12.7 · 550 | -0.78 $ · 46 % (nec. 77 %) · t -2.8 · 28 | -1.03 $ · 64 % (nec. 88 %) · t -4.1 · 84 | -1.65 $ · 48 % (nec. 86 %) · t -11.4 · 310 | -0.62 $ · 8 % (nec. 67 %) · t -3.0 · 25 |
| todo a +30 %, stop −20 % | -1.65 $ · 46 % (nec. 78 %) · t -14.1 · 581 | -0.99 $ · 40 % (nec. 69 %) · t -5.6 · 141 | -0.98 $ · 52 % (nec. 75 %) · t -5.3 · 192 | -0.86 $ · 29 % (nec. 61 %) · t -13.4 · 550 | -0.60 $ · 36 % (nec. 59 %) · t -2.2 · 28 | -1.18 $ · 52 % (nec. 78 %) · t -4.1 · 84 | -1.62 $ · 40 % (nec. 77 %) · t -10.6 · 310 | -0.58 $ · 8 % (nec. 54 %) · t -2.8 · 25 |
| todo a +50 %, stop −30 % | -2.10 $ · 35 % (nec. 68 %) · t -15.5 · 581 | -1.05 $ · 36 % (nec. 58 %) · t -4.8 · 141 | -1.22 $ · 44 % (nec. 65 %) · t -5.4 · 192 | -0.98 $ · 26 % (nec. 51 %) · t -11.9 · 550 | -0.72 $ · 36 % (nec. 57 %) · t -2.0 · 28 | -1.83 $ · 37 % (nec. 69 %) · t -5.6 · 84 | -1.85 $ · 35 % (nec. 67 %) · t -10.5 · 310 | -0.57 $ · 8 % (nec. 40 %) · t -2.5 · 25 |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 28 % (nec. 70 %) · t -19.1 · 581 | -1.16 $ · 41 % (nec. 73 %) · t -6.0 · 141 | -1.34 $ · 38 % (nec. 66 %) · t -6.7 · 192 | -0.93 $ · 36 % (nec. 67 %) · t -12.2 · 550 | -0.84 $ · 46 % (nec. 81 %) · t -3.0 · 28 | -2.02 $ · 27 % (nec. 72 %) · t -7.5 · 84 | -1.77 $ · 31 % (nec. 65 %) · t -10.6 · 310 | -0.54 $ · 8 % (nec. 33 %) · t -2.2 · 25 |
| salir a los 30 min (stop −30 %) | -4.01 $ · 4 % (nec. 51 %) · t -36.4 · 581 | -1.66 $ · 15 % (nec. 38 %) · t -4.9 · 141 | -3.42 $ · 7 % (nec. 42 %) · t -13.0 · 192 | -0.74 $ · 17 % (nec. 29 %) · t -3.9 · 550 | -0.63 $ · 25 % (nec. 62 %) · t -2.6 · 28 | -3.67 $ · 4 % (nec. 86 %) · t -15.9 · 84 | -3.74 $ · 5 % (nec. 80 %) · t -31.0 · 310 | -0.54 $ · 0 % · t -2.8 · 25 |
| mitad a 2x, resto trailing 40 % | -3.21 $ · 9 % (nec. 48 %) · t -25.3 · 581 | -1.34 $ · 21 % (nec. 40 %) · t -4.8 · 141 | -2.41 $ · 11 % (nec. 42 %) · t -10.2 · 192 | -0.93 $ · 17 % (nec. 31 %) · t -7.0 · 550 | -1.16 $ · 21 % (nec. 53 %) · t -3.4 · 28 | -3.30 $ · 8 % (nec. 79 %) · t -13.8 · 84 | -2.69 $ · 10 % (nec. 55 %) · t -16.8 · 310 | -0.55 $ · 8 % (nec. 35 %) · t -2.3 · 25 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
