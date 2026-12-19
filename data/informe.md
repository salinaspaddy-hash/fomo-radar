# Prueba en papel del radar

Actualizado: 2026-12-19 20:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **519** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 519 | 7.9 % | 72 % | 8.3 % | -1964.19 $ | -1979.94 $ | -3.815 $ | -39.6 |
| Alertas de explosión | 342 | 7.3 % | 74 % | 8.5 % | -1374.06 $ | -1382.57 $ | -4.043 $ | -36.0 |
| Momentum | 168 | 8.3 % | 68 % | 8.3 % | -578.17 $ | -585.21 $ | -3.483 $ | -19.2 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 484 | 7.9 % | 72 % | 8.3 % | -1858.27 $ | -1871.39 $ | -3.867 $ | -38.6 |
| Anti-scam (todas) | 240 | 11.2 % | 66 % | 10.4 % | -717.61 $ | -731.17 $ | -3.047 $ | -19.4 |
| **Anti-scam desde 17/12 17:00** | 221 | 10.0 % | 69 % | 10.0 % | -695.41 $ | -708.10 $ | -3.204 $ | -21.1 |
| Rechazadas por anti-scam | 279 | 5.0 % | 81 % | 6.5 % | -1246.58 $ | -1248.78 $ | -4.476 $ | -43.4 |
| **Anti-scam v2 desde 17/12 18:50** | 140 | 10.0 % | 74 % | 8.6 % | -452.71 $ | -461.03 $ | -3.293 $ | -18.2 |
| Rechazadas por v2 (desde 17/12 18:50) | 319 | 6.0 % | 75 % | 8.2 % | -1347.80 $ | -1353.16 $ | -4.242 $ | -38.5 |

Cierres: liquidez desaparecida (rug): 334, stop -30 %: 147, cierre a las 24h: 23, TP hecho; resto al stop: 15

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 38 | 21.1 % | 65 % | -89.96 $ | -93.23 $ | -2.453 $ | -5.3 |
| Azar + anti-scam v1 · plan | 33 | 24.2 % | 63 % | -64.46 $ | -67.54 $ | -2.047 $ | -4.1 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 128 | 20.3 % | 66 % | -378.82 $ | -381.63 $ | -2.981 $ | -8.4 |
| 20 holders + anti-scam v2 · plan | 45 | 13.3 % | 56 % | -131.61 $ | -134.00 $ | -2.978 $ | -5.8 |
| Control sin filtro · plan | 9 | 0.0 % | – | -31.17 $ | -31.67 $ | -3.519 $ | -4.3 |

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
| Confluencia anti-scam v2 · plan | 519 | 11.2 % | 34 % | -925.88 $ | -965.86 $ | -1.861 $ | -12.1 |
| Confluencia (3+ top) · plan | 608 | 11.2 % | 33 % | -1084.39 $ | -1130.87 $ | -1.860 $ | -11.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.13 $ · 9 % (nec. 70 %) · t -22.8 · 281 | -2.12 $ · 14 % (nec. 62 %) · t -11.8 · 155 | -2.60 $ · 10 % (nec. 57 %) · t -9.0 · 73 | -1.16 $ · 14 % (nec. 37 %) · t -9.3 · 336 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 33 % (nec. 54 %) · t -1.5 · 18 | -1.52 $ · 12 % (nec. 34 %) · t -2.0 · 24 | -0.31 $ · 0 % · t – · 1 |
| todo a +20 %, stop −30 % | -1.17 $ · 59 % (nec. 86 %) · t -8.2 · 281 | -0.56 $ · 65 % (nec. 82 %) · t -3.9 · 155 | -0.90 $ · 59 % (nec. 84 %) · t -3.7 · 73 | -0.84 $ · 43 % (nec. 77 %) · t -10.9 · 336 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.38 $ · 78 % (nec. 87 %) · t -0.8 · 18 | -1.42 $ · 54 % (nec. 87 %) · t -2.7 · 24 | -0.31 $ · 0 % · t – · 1 |
| todo a +30 %, stop −20 % | -1.51 $ · 42 % (nec. 76 %) · t -9.7 · 281 | -0.70 $ · 46 % (nec. 67 %) · t -4.4 · 155 | -1.13 $ · 40 % (nec. 71 %) · t -4.3 · 73 | -0.74 $ · 30 % (nec. 59 %) · t -10.1 · 336 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.23 $ · 67 % (nec. 73 %) · t -0.5 · 18 | -1.53 $ · 38 % (nec. 75 %) · t -2.9 · 24 | -0.31 $ · 0 % · t – · 1 |
| todo a +50 %, stop −30 % | -2.08 $ · 29 % (nec. 66 %) · t -11.8 · 281 | -1.16 $ · 34 % (nec. 58 %) · t -5.7 · 155 | -1.83 $ · 26 % (nec. 63 %) · t -5.9 · 73 | -0.86 $ · 26 % (nec. 49 %) · t -8.5 · 336 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.22 $ · 56 % (nec. 60 %) · t -0.4 · 18 | -0.85 $ · 50 % (nec. 65 %) · t -1.3 · 24 | -0.31 $ · 0 % · t – · 1 |
| mitad a +30 %, resto a 2x o a 0 % | -2.03 $ · 31 % (nec. 76 %) · t -13.4 · 281 | -0.98 $ · 46 % (nec. 74 %) · t -5.6 · 155 | -1.70 $ · 32 % (nec. 77 %) · t -6.4 · 73 | -0.93 $ · 35 % (nec. 69 %) · t -10.6 · 336 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.38 $ · 56 % (nec. 64 %) · t -0.6 · 18 | -0.74 $ · 46 % (nec. 58 %) · t -1.1 · 24 | -0.31 $ · 0 % · t – · 1 |
| salir a los 30 min (stop −30 %) | -3.27 $ · 9 % (nec. 71 %) · t -22.6 · 281 | -2.17 $ · 14 % (nec. 62 %) · t -10.7 · 155 | -2.59 $ · 8 % (nec. 54 %) · t -8.5 · 73 | -0.62 $ · 15 % (nec. 23 %) · t -1.7 · 336 | -0.10 $ · 0 % · t – · 2 | -2.01 $ · 11 % (nec. 92 %) · t -3.6 · 18 | -2.82 $ · 12 % (nec. 39 %) · t -2.8 · 24 | -0.31 $ · 0 % · t – · 1 |
| mitad a 2x, resto trailing 40 % | -2.91 $ · 11 % (nec. 54 %) · t -17.6 · 281 | -1.77 $ · 17 % (nec. 45 %) · t -7.8 · 155 | -2.51 $ · 11 % (nec. 53 %) · t -8.3 · 73 | -1.09 $ · 14 % (nec. 33 %) · t -9.1 · 336 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 33 % (nec. 54 %) · t -1.5 · 18 | -1.77 $ · 12 % (nec. 47 %) · t -3.1 · 24 | -0.31 $ · 0 % · t – · 1 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.35 $ · 1 % (nec. 79 %) · t -28.3 · 119 | -3.53 $ · 0 % · t -6.2 · 11 | -3.90 $ · 0 % · t -12.8 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.15 $ · 0 % · t -560.4 · 9 | -3.48 $ · 1 % (nec. 73 %) · t -12.4 · 69 | – |
| todo a +20 %, stop −30 % | -1.59 $ · 59 % (nec. 88 %) · t -6.3 · 119 | -2.19 $ · 36 % (nec. 88 %) · t -2.9 · 11 | -1.48 $ · 58 % (nec. 87 %) · t -3.5 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -1.35 $ · 67 % (nec. 90 %) · t -1.4 · 9 | -2.35 $ · 48 % (nec. 89 %) · t -6.7 · 69 | – |
| todo a +30 %, stop −20 % | -2.07 $ · 44 % (nec. 80 %) · t -7.5 · 119 | -2.89 $ · 9 % (nec. 77 %) · t -4.3 · 11 | -1.74 $ · 45 % (nec. 78 %) · t -3.8 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -1.72 $ · 56 % (nec. 83 %) · t -1.6 · 9 | -2.34 $ · 43 % (nec. 81 %) · t -6.3 · 69 | – |
| todo a +50 %, stop −30 % | -2.80 $ · 29 % (nec. 70 %) · t -9.4 · 119 | -2.67 $ · 18 % (nec. 65 %) · t -3.2 · 11 | -2.01 $ · 38 % (nec. 68 %) · t -3.8 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.57 $ · 22 % (nec. 73 %) · t -3.4 · 9 | -2.29 $ · 39 % (nec. 71 %) · t -5.4 · 69 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.91 $ · 18 % (nec. 71 %) · t -12.4 · 119 | -2.99 $ · 18 % (nec. 95 %) · t -4.6 · 11 | -2.42 $ · 22 % (nec. 65 %) · t -5.4 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.45 $ · 0 % · t -6.4 · 9 | -2.17 $ · 36 % (nec. 67 %) · t -5.0 · 69 | – |
| salir a los 30 min (stop −30 %) | -4.92 $ · 0 % · t -69.6 · 119 | -4.26 $ · 0 % · t -9.4 · 11 | -4.70 $ · 0 % · t -27.2 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.15 $ · 0 % · t -560.4 · 9 | -5.06 $ · 0 % · t -105.6 · 69 | – |
| mitad a 2x, resto trailing 40 % | -4.19 $ · 5 % (nec. 59 %) · t -21.0 · 119 | -3.23 $ · 9 % (nec. 57 %) · t -4.1 · 11 | -3.61 $ · 8 % (nec. 54 %) · t -8.7 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.15 $ · 0 % · t -560.4 · 9 | -3.33 $ · 4 % (nec. 49 %) · t -10.4 · 69 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
