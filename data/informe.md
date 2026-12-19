# Prueba en papel del radar

Actualizado: 2026-12-19 22:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **534** · abiertas: **18**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 534 | 8.2 % | 72 % | 8.6 % | -2013.10 $ | -2029.34 $ | -3.800 $ | -39.3 |
| Alertas de explosión | 354 | 7.3 % | 74 % | 8.5 % | -1424.37 $ | -1433.17 $ | -4.048 $ | -36.6 |
| Momentum | 171 | 9.4 % | 66 % | 9.4 % | -576.78 $ | -584.01 $ | -3.415 $ | -18.3 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 499 | 8.2 % | 71 % | 8.6 % | -1907.18 $ | -1920.78 $ | -3.849 $ | -38.4 |
| Anti-scam (todas) | 243 | 11.5 % | 65 % | 10.7 % | -719.72 $ | -733.63 $ | -3.019 $ | -19.1 |
| **Anti-scam desde 17/12 17:00** | 224 | 10.3 % | 68 % | 10.3 % | -697.52 $ | -710.57 $ | -3.172 $ | -20.6 |
| Rechazadas por anti-scam | 291 | 5.5 % | 80 % | 6.9 % | -1293.38 $ | -1295.71 $ | -4.453 $ | -42.8 |
| **Anti-scam v2 desde 17/12 18:50** | 143 | 10.5 % | 71 % | 9.1 % | -454.82 $ | -463.49 $ | -3.241 $ | -17.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 331 | 6.3 % | 74 % | 8.5 % | -1394.60 $ | -1400.09 $ | -4.230 $ | -38.5 |

Cierres: liquidez desaparecida (rug): 347, stop -30 %: 148, cierre a las 24h: 23, TP hecho; resto al stop: 16

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), MISANTHROPIC (+4.52 $, momentum), LAURA (+4.44 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 40 | 22.5 % | 67 % | -94.14 $ | -97.55 $ | -2.439 $ | -5.4 |
| Azar + anti-scam v1 · plan | 35 | 25.7 % | 65 % | -68.64 $ | -71.86 $ | -2.053 $ | -4.3 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 134 | 21.6 % | 67 % | -387.41 $ | -390.45 $ | -2.914 $ | -8.4 |
| 20 holders + anti-scam v2 · plan | 47 | 14.9 % | 56 % | -133.18 $ | -135.81 $ | -2.890 $ | -5.6 |
| Control sin filtro · plan | 16 | 0.0 % | – | -53.08 $ | -53.95 $ | -3.372 $ | -5.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 11 · confluencia 101

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 16 | 6.2 % | 85 % | -27.31 $ | -28.33 $ | -1.771 $ | -4.6 |
| Copia top semanal · espejo | 14 | 28.6 % | 64 % | -13.44 $ | -14.18 $ | -1.013 $ | -1.8 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 12 | 33.3 % | 68 % | -12.40 $ | -12.89 $ | -1.074 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 14 | 7.1 % | 86 % | -26.46 $ | -27.37 $ | -1.955 $ | -4.8 |
| Copia anti-scam v2 · espejo | 12 | 33.3 % | 68 % | -12.60 $ | -13.22 $ | -1.101 $ | -1.7 |
| Confluencia anti-scam v2 · plan | 541 | 11.8 % | 32 % | -900.01 $ | -942.65 $ | -1.742 $ | -9.7 |
| Confluencia (3+ top) · plan | 632 | 11.9 % | 32 % | -1058.44 $ | -1107.84 $ | -1.753 $ | -10.1 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.09 $ · 9 % (nec. 70 %) · t -22.9 · 289 | -2.09 $ · 14 % (nec. 62 %) · t -12.0 · 161 | -2.52 $ · 10 % (nec. 58 %) · t -9.1 · 77 | -1.14 $ · 15 % (nec. 38 %) · t -9.5 · 357 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.89 $ · 38 % (nec. 57 %) · t -1.4 · 21 | -1.34 $ · 15 % (nec. 36 %) · t -2.0 · 27 | -0.81 $ · 0 % · t -1.5 · 3 |
| todo a +20 %, stop −30 % | -1.13 $ · 60 % (nec. 86 %) · t -8.1 · 289 | -0.53 $ · 66 % (nec. 82 %) · t -3.9 · 161 | -0.86 $ · 60 % (nec. 84 %) · t -3.7 · 77 | -0.80 $ · 44 % (nec. 77 %) · t -10.8 · 357 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.36 $ · 76 % (nec. 86 %) · t -0.9 · 21 | -1.23 $ · 56 % (nec. 86 %) · t -2.6 · 27 | -0.81 $ · 0 % · t -1.5 · 3 |
| todo a +30 %, stop −20 % | -1.48 $ · 42 % (nec. 76 %) · t -9.7 · 289 | -0.68 $ · 46 % (nec. 67 %) · t -4.4 · 161 | -1.08 $ · 40 % (nec. 71 %) · t -4.3 · 77 | -0.71 $ · 31 % (nec. 59 %) · t -9.9 · 357 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.17 $ · 67 % (nec. 72 %) · t -0.4 · 21 | -1.38 $ · 37 % (nec. 73 %) · t -2.9 · 27 | -0.66 $ · 0 % · t -1.6 · 3 |
| todo a +50 %, stop −30 % | -2.02 $ · 30 % (nec. 65 %) · t -11.6 · 289 | -1.09 $ · 35 % (nec. 58 %) · t -5.5 · 161 | -1.69 $ · 29 % (nec. 63 %) · t -5.5 · 77 | -0.82 $ · 27 % (nec. 49 %) · t -8.5 · 357 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.14 $ · 57 % (nec. 60 %) · t -0.3 · 21 | -0.75 $ · 48 % (nec. 63 %) · t -1.3 · 27 | -0.81 $ · 0 % · t -1.5 · 3 |
| mitad a +30 %, resto a 2x o a 0 % | -1.99 $ · 31 % (nec. 77 %) · t -13.5 · 289 | -0.96 $ · 47 % (nec. 75 %) · t -5.7 · 161 | -1.63 $ · 34 % (nec. 78 %) · t -6.4 · 77 | -0.90 $ · 36 % (nec. 70 %) · t -10.7 · 357 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.25 $ · 57 % (nec. 63 %) · t -0.5 · 21 | -0.64 $ · 48 % (nec. 60 %) · t -1.0 · 27 | -0.81 $ · 0 % · t -1.5 · 3 |
| salir a los 30 min (stop −30 %) | -3.21 $ · 9 % (nec. 71 %) · t -22.5 · 289 | -2.14 $ · 14 % (nec. 61 %) · t -10.9 · 161 | -2.52 $ · 8 % (nec. 53 %) · t -8.6 · 77 | -0.65 $ · 15 % (nec. 23 %) · t -1.9 · 357 | -0.10 $ · 0 % · t – · 2 | -1.72 $ · 14 % (nec. 87 %) · t -3.4 · 21 | -2.59 $ · 11 % (nec. 37 %) · t -2.8 · 27 | -0.85 $ · 0 % · t -1.6 · 3 |
| mitad a 2x, resto trailing 40 % | -2.86 $ · 11 % (nec. 54 %) · t -17.7 · 289 | -1.75 $ · 17 % (nec. 45 %) · t -7.9 · 161 | -2.42 $ · 12 % (nec. 53 %) · t -8.2 · 77 | -1.06 $ · 15 % (nec. 34 %) · t -9.2 · 357 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.75 $ · 38 % (nec. 53 %) · t -1.1 · 21 | -1.55 $ · 15 % (nec. 46 %) · t -2.9 · 27 | -0.81 $ · 0 % · t -1.5 · 3 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.34 $ · 1 % (nec. 79 %) · t -29.0 · 129 | -3.53 $ · 0 % · t -6.2 · 11 | -3.81 $ · 0 % · t -12.3 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.14 $ · 0 % · t -538.8 · 10 | -3.44 $ · 1 % (nec. 73 %) · t -12.6 · 73 | – |
| todo a +20 %, stop −30 % | -1.55 $ · 60 % (nec. 88 %) · t -6.4 · 129 | -2.19 $ · 36 % (nec. 88 %) · t -2.9 · 11 | -1.43 $ · 59 % (nec. 87 %) · t -3.5 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -1.72 $ · 60 % (nec. 90 %) · t -1.9 · 10 | -2.27 $ · 49 % (nec. 89 %) · t -6.7 · 73 | – |
| todo a +30 %, stop −20 % | -2.08 $ · 43 % (nec. 80 %) · t -7.9 · 129 | -2.89 $ · 9 % (nec. 77 %) · t -4.3 · 11 | -1.67 $ · 46 % (nec. 78 %) · t -3.7 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -2.05 $ · 50 % (nec. 83 %) · t -2.0 · 10 | -2.24 $ · 45 % (nec. 81 %) · t -6.1 · 73 | – |
| todo a +50 %, stop −30 % | -2.81 $ · 29 % (nec. 70 %) · t -9.8 · 129 | -2.67 $ · 18 % (nec. 65 %) · t -3.2 · 11 | -1.91 $ · 39 % (nec. 68 %) · t -3.6 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.72 $ · 20 % (nec. 73 %) · t -3.9 · 10 | -2.15 $ · 41 % (nec. 71 %) · t -5.1 · 73 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.91 $ · 18 % (nec. 70 %) · t -12.7 · 129 | -2.99 $ · 18 % (nec. 95 %) · t -4.6 · 11 | -2.30 $ · 24 % (nec. 65 %) · t -5.1 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.62 $ · 0 % · t -7.1 · 10 | -2.07 $ · 37 % (nec. 66 %) · t -4.9 · 73 | – |
| salir a los 30 min (stop −30 %) | -4.93 $ · 0 % · t -75.5 · 129 | -4.26 $ · 0 % · t -9.4 · 11 | -4.71 $ · 0 % · t -27.9 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.14 $ · 0 % · t -538.8 · 10 | -5.06 $ · 0 % · t -111.7 · 73 | – |
| mitad a 2x, resto trailing 40 % | -4.15 $ · 5 % (nec. 57 %) · t -20.7 · 129 | -3.23 $ · 9 % (nec. 57 %) · t -4.1 · 11 | -3.53 $ · 7 % (nec. 53 %) · t -8.5 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.14 $ · 0 % · t -538.8 · 10 | -3.30 $ · 4 % (nec. 49 %) · t -10.6 · 73 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
