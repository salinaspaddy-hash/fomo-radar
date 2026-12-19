# Prueba en papel del radar

Actualizado: 2026-12-19 22:19 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **537** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 537 | 8.4 % | 72 % | 8.8 % | -2021.55 $ | -2037.94 $ | -3.795 $ | -39.3 |
| Alertas de explosión | 356 | 7.3 % | 74 % | 8.4 % | -1434.57 $ | -1443.37 $ | -4.054 $ | -36.9 |
| Momentum | 172 | 9.9 % | 66 % | 9.9 % | -575.03 $ | -582.41 $ | -3.386 $ | -18.0 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 502 | 8.4 % | 71 % | 8.8 % | -1915.63 $ | -1929.39 $ | -3.843 $ | -38.3 |
| Anti-scam (todas) | 244 | 11.9 % | 65 % | 11.1 % | -717.97 $ | -732.03 $ | -3.000 $ | -18.9 |
| **Anti-scam desde 17/12 17:00** | 225 | 10.7 % | 68 % | 10.7 % | -695.77 $ | -708.97 $ | -3.151 $ | -20.3 |
| Rechazadas por anti-scam | 293 | 5.5 % | 80 % | 6.8 % | -1303.58 $ | -1305.91 $ | -4.457 $ | -43.1 |
| **Anti-scam v2 desde 17/12 18:50** | 144 | 11.1 % | 71 % | 9.7 % | -453.07 $ | -461.90 $ | -3.208 $ | -17.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 333 | 6.3 % | 74 % | 8.4 % | -1404.80 $ | -1410.29 $ | -4.235 $ | -38.8 |

Cierres: liquidez desaparecida (rug): 349, stop -30 %: 148, cierre a las 24h: 23, TP hecho; resto al stop: 17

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
| 20 holders · plan | 139 | 21.6 % | 68 % | -407.25 $ | -410.56 $ | -2.954 $ | -8.8 |
| 20 holders + anti-scam v2 · plan | 50 | 16.0 % | 59 % | -142.83 $ | -145.65 $ | -2.913 $ | -5.9 |
| Control sin filtro · plan | 18 | 0.0 % | – | -58.40 $ | -59.46 $ | -3.303 $ | -5.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 12 · confluencia 100

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 16 | 6.2 % | 85 % | -27.31 $ | -28.33 $ | -1.771 $ | -4.6 |
| Copia top semanal · espejo | 15 | 26.7 % | 63 % | -14.00 $ | -14.73 $ | -0.982 $ | -1.9 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 13 | 30.8 % | 66 % | -12.95 $ | -13.45 $ | -1.034 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 14 | 7.1 % | 86 % | -26.46 $ | -27.37 $ | -1.955 $ | -4.8 |
| Copia anti-scam v2 · espejo | 13 | 30.8 % | 66 % | -13.15 $ | -13.77 $ | -1.059 $ | -1.8 |
| Confluencia anti-scam v2 · plan | 545 | 11.9 % | 32 % | -906.49 $ | -949.47 $ | -1.742 $ | -9.8 |
| Confluencia (3+ top) · plan | 636 | 11.9 % | 32 % | -1064.92 $ | -1114.66 $ | -1.753 $ | -10.1 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.07 $ · 9 % (nec. 70 %) · t -22.8 · 292 | -2.07 $ · 14 % (nec. 62 %) · t -11.9 · 163 | -2.51 $ · 10 % (nec. 58 %) · t -9.3 · 79 | -1.14 $ · 15 % (nec. 38 %) · t -9.5 · 357 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.89 $ · 38 % (nec. 57 %) · t -1.4 · 21 | -1.34 $ · 15 % (nec. 36 %) · t -2.0 · 27 | -0.88 $ · 0 % · t -2.2 · 4 |
| todo a +20 %, stop −30 % | -1.12 $ · 61 % (nec. 86 %) · t -8.1 · 292 | -0.52 $ · 66 % (nec. 82 %) · t -3.8 · 163 | -0.82 $ · 61 % (nec. 84 %) · t -3.6 · 79 | -0.80 $ · 44 % (nec. 77 %) · t -10.8 · 357 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.36 $ · 76 % (nec. 86 %) · t -0.9 · 21 | -1.23 $ · 56 % (nec. 86 %) · t -2.6 · 27 | -0.88 $ · 0 % · t -2.2 · 4 |
| todo a +30 %, stop −20 % | -1.48 $ · 41 % (nec. 75 %) · t -9.8 · 292 | -0.69 $ · 45 % (nec. 67 %) · t -4.5 · 163 | -1.09 $ · 39 % (nec. 70 %) · t -4.4 · 79 | -0.71 $ · 31 % (nec. 59 %) · t -9.9 · 357 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.17 $ · 67 % (nec. 72 %) · t -0.4 · 21 | -1.38 $ · 37 % (nec. 73 %) · t -2.9 · 27 | -0.77 $ · 0 % · t -2.5 · 4 |
| todo a +50 %, stop −30 % | -2.00 $ · 30 % (nec. 65 %) · t -11.7 · 292 | -1.08 $ · 35 % (nec. 58 %) · t -5.4 · 163 | -1.69 $ · 28 % (nec. 62 %) · t -5.7 · 79 | -0.82 $ · 27 % (nec. 49 %) · t -8.5 · 357 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.14 $ · 57 % (nec. 60 %) · t -0.3 · 21 | -0.75 $ · 48 % (nec. 63 %) · t -1.3 · 27 | -0.88 $ · 0 % · t -2.2 · 4 |
| mitad a +30 %, resto a 2x o a 0 % | -1.98 $ · 32 % (nec. 77 %) · t -13.5 · 292 | -0.96 $ · 47 % (nec. 75 %) · t -5.7 · 163 | -1.63 $ · 33 % (nec. 78 %) · t -6.6 · 79 | -0.90 $ · 36 % (nec. 70 %) · t -10.7 · 357 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.25 $ · 57 % (nec. 63 %) · t -0.5 · 21 | -0.64 $ · 48 % (nec. 60 %) · t -1.0 · 27 | -0.88 $ · 0 % · t -2.2 · 4 |
| salir a los 30 min (stop −30 %) | -3.18 $ · 9 % (nec. 70 %) · t -22.2 · 292 | -2.10 $ · 14 % (nec. 60 %) · t -10.7 · 163 | -2.50 $ · 8 % (nec. 52 %) · t -8.8 · 79 | -0.65 $ · 15 % (nec. 23 %) · t -1.9 · 357 | -0.10 $ · 0 % · t – · 2 | -1.72 $ · 14 % (nec. 87 %) · t -3.4 · 21 | -2.59 $ · 11 % (nec. 37 %) · t -2.8 · 27 | -0.86 $ · 0 % · t -2.3 · 4 |
| mitad a 2x, resto trailing 40 % | -2.84 $ · 12 % (nec. 54 %) · t -17.5 · 292 | -1.72 $ · 17 % (nec. 45 %) · t -7.8 · 163 | -2.41 $ · 11 % (nec. 52 %) · t -8.4 · 79 | -1.06 $ · 15 % (nec. 34 %) · t -9.2 · 357 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.75 $ · 38 % (nec. 53 %) · t -1.1 · 21 | -1.55 $ · 15 % (nec. 46 %) · t -2.9 · 27 | -0.88 $ · 0 % · t -2.2 · 4 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.35 $ · 1 % (nec. 79 %) · t -29.5 · 131 | -3.53 $ · 0 % · t -6.2 · 11 | -3.81 $ · 0 % · t -12.3 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.14 $ · 0 % · t -538.8 · 10 | -3.51 $ · 1 % (nec. 73 %) · t -13.2 · 76 | – |
| todo a +20 %, stop −30 % | -1.51 $ · 60 % (nec. 88 %) · t -6.3 · 131 | -2.19 $ · 36 % (nec. 88 %) · t -2.9 · 11 | -1.43 $ · 59 % (nec. 87 %) · t -3.5 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -1.72 $ · 60 % (nec. 90 %) · t -1.9 · 10 | -2.38 $ · 47 % (nec. 89 %) · t -7.1 · 76 | – |
| todo a +30 %, stop −20 % | -2.13 $ · 43 % (nec. 80 %) · t -8.1 · 131 | -2.89 $ · 9 % (nec. 77 %) · t -4.3 · 11 | -1.67 $ · 46 % (nec. 78 %) · t -3.7 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -2.05 $ · 50 % (nec. 83 %) · t -2.0 · 10 | -2.35 $ · 43 % (nec. 81 %) · t -6.6 · 76 | – |
| todo a +50 %, stop −30 % | -2.85 $ · 29 % (nec. 70 %) · t -10.0 · 131 | -2.67 $ · 18 % (nec. 65 %) · t -3.2 · 11 | -1.91 $ · 39 % (nec. 68 %) · t -3.6 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.72 $ · 20 % (nec. 73 %) · t -3.9 · 10 | -2.27 $ · 39 % (nec. 71 %) · t -5.6 · 76 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.94 $ · 18 % (nec. 70 %) · t -13.0 · 131 | -2.99 $ · 18 % (nec. 95 %) · t -4.6 · 11 | -2.30 $ · 24 % (nec. 65 %) · t -5.1 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.62 $ · 0 % · t -7.1 · 10 | -2.20 $ · 36 % (nec. 66 %) · t -5.3 · 76 | – |
| salir a los 30 min (stop −30 %) | -4.93 $ · 0 % · t -76.7 · 131 | -4.26 $ · 0 % · t -9.4 · 11 | -4.71 $ · 0 % · t -27.9 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.14 $ · 0 % · t -538.8 · 10 | -5.07 $ · 0 % · t -116.3 · 76 | – |
| mitad a 2x, resto trailing 40 % | -4.16 $ · 5 % (nec. 57 %) · t -21.1 · 131 | -3.23 $ · 9 % (nec. 57 %) · t -4.1 · 11 | -3.53 $ · 7 % (nec. 53 %) · t -8.5 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.14 $ · 0 % · t -538.8 · 10 | -3.37 $ · 4 % (nec. 50 %) · t -11.2 · 76 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
