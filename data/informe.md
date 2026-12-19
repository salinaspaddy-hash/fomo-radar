# Prueba en papel del radar

Actualizado: 2026-12-19 20:49 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **522** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 522 | 7.9 % | 72 % | 8.2 % | -1979.49 $ | -1995.24 $ | -3.822 $ | -39.9 |
| Alertas de explosión | 345 | 7.2 % | 74 % | 8.4 % | -1389.36 $ | -1397.87 $ | -4.052 $ | -36.4 |
| Momentum | 168 | 8.3 % | 68 % | 8.3 % | -578.17 $ | -585.21 $ | -3.483 $ | -19.2 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 487 | 7.8 % | 72 % | 8.2 % | -1873.57 $ | -1886.69 $ | -3.874 $ | -38.9 |
| Anti-scam (todas) | 240 | 11.2 % | 66 % | 10.4 % | -717.61 $ | -731.17 $ | -3.047 $ | -19.4 |
| **Anti-scam desde 17/12 17:00** | 221 | 10.0 % | 69 % | 10.0 % | -695.41 $ | -708.10 $ | -3.204 $ | -21.1 |
| Rechazadas por anti-scam | 282 | 5.0 % | 81 % | 6.4 % | -1261.88 $ | -1264.08 $ | -4.483 $ | -43.9 |
| **Anti-scam v2 desde 17/12 18:50** | 140 | 10.0 % | 74 % | 8.6 % | -452.71 $ | -461.03 $ | -3.293 $ | -18.2 |
| Rechazadas por v2 (desde 17/12 18:50) | 322 | 5.9 % | 75 % | 8.1 % | -1363.10 $ | -1368.46 $ | -4.250 $ | -38.9 |

Cierres: liquidez desaparecida (rug): 337, stop -30 %: 147, cierre a las 24h: 23, TP hecho; resto al stop: 15

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 39 | 20.5 % | 65 % | -95.06 $ | -98.33 $ | -2.521 $ | -5.5 |
| Azar + anti-scam v1 · plan | 34 | 23.5 % | 63 % | -69.56 $ | -72.64 $ | -2.136 $ | -4.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 128 | 20.3 % | 66 % | -378.82 $ | -381.63 $ | -2.981 $ | -8.4 |
| 20 holders + anti-scam v2 · plan | 45 | 13.3 % | 56 % | -131.61 $ | -134.00 $ | -2.978 $ | -5.8 |
| Control sin filtro · plan | 10 | 0.0 % | – | -36.27 $ | -36.84 $ | -3.684 $ | -4.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 11 · confluencia 99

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
| Confluencia anti-scam v2 · plan | 522 | 11.1 % | 34 % | -936.54 $ | -976.70 $ | -1.871 $ | -12.2 |
| Confluencia (3+ top) · plan | 611 | 11.1 % | 33 % | -1095.04 $ | -1141.71 $ | -1.869 $ | -12.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.13 $ · 9 % (nec. 70 %) · t -22.9 · 282 | -2.12 $ · 13 % (nec. 62 %) · t -11.8 · 156 | -2.59 $ · 9 % (nec. 57 %) · t -9.1 · 74 | -1.17 $ · 14 % (nec. 37 %) · t -9.4 · 338 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.09 $ · 32 % (nec. 53 %) · t -1.6 · 19 | -1.46 $ · 12 % (nec. 33 %) · t -2.0 · 25 | -0.31 $ · 0 % · t – · 1 |
| todo a +20 %, stop −30 % | -1.17 $ · 60 % (nec. 86 %) · t -8.2 · 282 | -0.55 $ · 65 % (nec. 82 %) · t -3.9 · 156 | -0.88 $ · 59 % (nec. 84 %) · t -3.7 · 74 | -0.83 $ · 43 % (nec. 77 %) · t -10.9 · 338 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.45 $ · 74 % (nec. 86 %) · t -1.0 · 19 | -1.37 $ · 52 % (nec. 86 %) · t -2.7 · 25 | -0.31 $ · 0 % · t – · 1 |
| todo a +30 %, stop −20 % | -1.51 $ · 41 % (nec. 76 %) · t -9.7 · 282 | -0.71 $ · 46 % (nec. 67 %) · t -4.5 · 156 | -1.13 $ · 39 % (nec. 71 %) · t -4.4 · 74 | -0.74 $ · 30 % (nec. 59 %) · t -10.0 · 338 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.28 $ · 63 % (nec. 71 %) · t -0.6 · 19 | -1.47 $ · 36 % (nec. 74 %) · t -2.9 · 25 | -0.31 $ · 0 % · t – · 1 |
| todo a +50 %, stop −30 % | -2.06 $ · 29 % (nec. 66 %) · t -11.7 · 282 | -1.14 $ · 34 % (nec. 58 %) · t -5.6 · 156 | -1.78 $ · 27 % (nec. 63 %) · t -5.8 · 74 | -0.85 $ · 27 % (nec. 49 %) · t -8.5 · 338 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.30 $ · 53 % (nec. 60 %) · t -0.5 · 19 | -0.82 $ · 48 % (nec. 64 %) · t -1.3 · 25 | -0.31 $ · 0 % · t – · 1 |
| mitad a +30 %, resto a 2x o a 0 % | -2.02 $ · 31 % (nec. 77 %) · t -13.4 · 282 | -0.97 $ · 47 % (nec. 74 %) · t -5.6 · 156 | -1.67 $ · 32 % (nec. 77 %) · t -6.4 · 74 | -0.93 $ · 35 % (nec. 70 %) · t -10.7 · 338 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.45 $ · 53 % (nec. 63 %) · t -0.8 · 19 | -0.71 $ · 44 % (nec. 56 %) · t -1.1 · 25 | -0.31 $ · 0 % · t – · 1 |
| salir a los 30 min (stop −30 %) | -3.26 $ · 9 % (nec. 71 %) · t -22.6 · 282 | -2.17 $ · 14 % (nec. 62 %) · t -10.7 · 156 | -2.57 $ · 8 % (nec. 53 %) · t -8.5 · 74 | -0.63 $ · 15 % (nec. 23 %) · t -1.8 · 338 | -0.10 $ · 0 % · t – · 2 | -1.91 $ · 11 % (nec. 92 %) · t -3.6 · 19 | -2.71 $ · 12 % (nec. 38 %) · t -2.8 · 25 | -0.31 $ · 0 % · t – · 1 |
| mitad a 2x, resto trailing 40 % | -2.90 $ · 11 % (nec. 54 %) · t -17.6 · 282 | -1.77 $ · 17 % (nec. 45 %) · t -7.8 · 156 | -2.50 $ · 11 % (nec. 53 %) · t -8.4 · 74 | -1.09 $ · 14 % (nec. 33 %) · t -9.1 · 338 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.09 $ · 32 % (nec. 53 %) · t -1.6 · 19 | -1.71 $ · 12 % (nec. 46 %) · t -3.0 · 25 | -0.31 $ · 0 % · t – · 1 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.37 $ · 1 % (nec. 79 %) · t -29.1 · 122 | -3.53 $ · 0 % · t -6.2 · 11 | -3.90 $ · 0 % · t -12.8 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.14 $ · 0 % · t -538.8 · 10 | -3.48 $ · 1 % (nec. 73 %) · t -12.4 · 69 | – |
| todo a +20 %, stop −30 % | -1.58 $ · 59 % (nec. 88 %) · t -6.3 · 122 | -2.19 $ · 36 % (nec. 88 %) · t -2.9 · 11 | -1.48 $ · 58 % (nec. 87 %) · t -3.5 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -1.72 $ · 60 % (nec. 90 %) · t -1.9 · 10 | -2.35 $ · 48 % (nec. 89 %) · t -6.7 · 69 | – |
| todo a +30 %, stop −20 % | -2.14 $ · 43 % (nec. 80 %) · t -7.9 · 122 | -2.89 $ · 9 % (nec. 77 %) · t -4.3 · 11 | -1.74 $ · 45 % (nec. 78 %) · t -3.8 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -2.05 $ · 50 % (nec. 83 %) · t -2.0 · 10 | -2.34 $ · 43 % (nec. 81 %) · t -6.3 · 69 | – |
| todo a +50 %, stop −30 % | -2.86 $ · 29 % (nec. 70 %) · t -9.8 · 122 | -2.67 $ · 18 % (nec. 65 %) · t -3.2 · 11 | -2.01 $ · 38 % (nec. 68 %) · t -3.8 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.72 $ · 20 % (nec. 73 %) · t -3.9 · 10 | -2.29 $ · 39 % (nec. 71 %) · t -5.4 · 69 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.96 $ · 17 % (nec. 71 %) · t -12.8 · 122 | -2.99 $ · 18 % (nec. 95 %) · t -4.6 · 11 | -2.42 $ · 22 % (nec. 65 %) · t -5.4 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.62 $ · 0 % · t -7.1 · 10 | -2.17 $ · 36 % (nec. 67 %) · t -5.0 · 69 | – |
| salir a los 30 min (stop −30 %) | -4.92 $ · 0 % · t -71.4 · 122 | -4.26 $ · 0 % · t -9.4 · 11 | -4.70 $ · 0 % · t -27.2 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.14 $ · 0 % · t -538.8 · 10 | -5.06 $ · 0 % · t -105.6 · 69 | – |
| mitad a 2x, resto trailing 40 % | -4.21 $ · 5 % (nec. 59 %) · t -21.6 · 122 | -3.23 $ · 9 % (nec. 57 %) · t -4.1 · 11 | -3.61 $ · 8 % (nec. 54 %) · t -8.7 · 40 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.14 $ · 0 % · t -538.8 · 10 | -3.33 $ · 4 % (nec. 49 %) · t -10.4 · 69 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
