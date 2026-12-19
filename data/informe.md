# Prueba en papel del radar

Actualizado: 2026-12-19 16:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **480** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 480 | 7.7 % | 71 % | 8.5 % | -1804.52 $ | -1819.15 $ | -3.790 $ | -37.5 |
| Alertas de explosión | 316 | 7.3 % | 74 % | 8.9 % | -1258.92 $ | -1266.77 $ | -4.009 $ | -33.9 |
| Momentum | 155 | 7.7 % | 65 % | 8.4 % | -533.64 $ | -540.21 $ | -3.485 $ | -18.3 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 445 | 7.6 % | 71 % | 8.5 % | -1698.60 $ | -1710.59 $ | -3.844 $ | -36.5 |
| Anti-scam (todas) | 225 | 11.1 % | 65 % | 10.7 % | -667.22 $ | -679.87 $ | -3.022 $ | -18.6 |
| **Anti-scam desde 17/12 17:00** | 206 | 9.7 % | 68 % | 10.2 % | -645.02 $ | -656.80 $ | -3.188 $ | -20.2 |
| Rechazadas por anti-scam | 255 | 4.7 % | 80 % | 6.7 % | -1137.30 $ | -1139.28 $ | -4.468 $ | -41.1 |
| **Anti-scam v2 desde 17/12 18:50** | 130 | 9.2 % | 72 % | 8.5 % | -421.35 $ | -429.05 $ | -3.300 $ | -17.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 290 | 5.9 % | 73 % | 8.6 % | -1219.49 $ | -1224.34 $ | -4.222 $ | -36.0 |

Cierres: liquidez desaparecida (rug): 305, stop -30 %: 141, cierre a las 24h: 20, TP hecho; resto al stop: 14

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 28 | 7.1 % | 59 % | -87.92 $ | -90.15 $ | -3.220 $ | -7.2 |
| Azar + anti-scam v1 · plan | 24 | 8.3 % | 57 % | -67.52 $ | -69.63 $ | -2.901 $ | -5.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 107 | 20.6 % | 71 % | -327.29 $ | -329.17 $ | -3.076 $ | -8.2 |
| 20 holders + anti-scam v2 · plan | 34 | 5.9 % | 96 % | -128.28 $ | -129.87 $ | -3.820 $ | -13.2 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 101

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 15 | 6.7 % | 85 % | -25.30 $ | -26.22 $ | -1.748 $ | -4.3 |
| Copia top semanal · espejo | 13 | 30.8 % | 63 % | -10.62 $ | -11.27 $ | -0.867 $ | -1.5 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 11 | 36.4 % | 67 % | -9.58 $ | -9.98 $ | -0.907 $ | -1.3 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 13 | 7.7 % | 86 % | -24.45 $ | -25.26 $ | -1.943 $ | -4.4 |
| Copia anti-scam v2 · espejo | 11 | 36.4 % | 67 % | -9.78 $ | -10.30 $ | -0.937 $ | -1.4 |
| Confluencia anti-scam v2 · plan | 477 | 10.9 % | 32 % | -838.51 $ | -875.29 $ | -1.835 $ | -11.1 |
| Confluencia (3+ top) · plan | 561 | 10.9 % | 31 % | -985.53 $ | -1028.57 $ | -1.833 $ | -10.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.25 $ · 8 % (nec. 69 %) · t -23.0 · 265 | -2.18 $ · 13 % (nec. 61 %) · t -11.2 · 142 | -2.69 $ · 9 % (nec. 55 %) · t -8.8 · 68 | -1.13 $ · 14 % (nec. 35 %) · t -8.0 · 293 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -2.45 $ · 14 % (nec. 45 %) · t -1.7 · 7 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.22 $ · 59 % (nec. 87 %) · t -8.2 · 265 | -0.58 $ · 65 % (nec. 83 %) · t -3.8 · 142 | -0.94 $ · 59 % (nec. 84 %) · t -3.7 · 68 | -0.87 $ · 43 % (nec. 78 %) · t -10.4 · 293 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.10 $ · 71 % (nec. 91 %) · t -1.0 · 7 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.57 $ · 42 % (nec. 76 %) · t -9.6 · 265 | -0.71 $ · 47 % (nec. 68 %) · t -4.1 · 142 | -1.14 $ · 41 % (nec. 72 %) · t -4.1 · 68 | -0.78 $ · 29 % (nec. 60 %) · t -9.7 · 293 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.76 $ · 71 % (nec. 84 %) · t -0.7 · 7 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.14 $ · 29 % (nec. 66 %) · t -11.6 · 265 | -1.14 $ · 35 % (nec. 59 %) · t -5.2 · 142 | -1.87 $ · 26 % (nec. 63 %) · t -5.7 · 68 | -0.87 $ · 27 % (nec. 49 %) · t -8.0 · 293 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.08 $ · 71 % (nec. 73 %) · t -0.1 · 7 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.13 $ · 29 % (nec. 77 %) · t -13.6 · 265 | -1.01 $ · 46 % (nec. 74 %) · t -5.4 · 142 | -1.76 $ · 31 % (nec. 76 %) · t -6.3 · 68 | -0.96 $ · 34 % (nec. 69 %) · t -10.0 · 293 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.96 $ · 43 % (nec. 58 %) · t -0.7 · 7 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.41 $ · 8 % (nec. 69 %) · t -23.0 · 265 | -2.29 $ · 13 % (nec. 60 %) · t -10.5 · 142 | -2.70 $ · 9 % (nec. 55 %) · t -8.4 · 68 | -0.62 $ · 14 % (nec. 22 %) · t -1.5 · 293 | -0.10 $ · 0 % · t – · 2 | -4.45 $ · 0 % · t -6.3 · 7 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.04 $ · 11 % (nec. 54 %) · t -18.0 · 265 | -1.84 $ · 17 % (nec. 46 %) · t -7.6 · 142 | -2.60 $ · 10 % (nec. 51 %) · t -8.1 · 68 | -1.08 $ · 14 % (nec. 33 %) · t -8.1 · 293 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -2.45 $ · 14 % (nec. 45 %) · t -1.7 · 7 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.40 $ · 0 % · t -26.8 · 96 | -3.28 $ · 0 % · t -3.8 · 6 | -3.96 $ · 0 % · t -12.3 · 35 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.51 $ · 2 % (nec. 73 %) · t -11.5 · 58 | – |
| todo a +20 %, stop −30 % | -1.83 $ · 55 % (nec. 88 %) · t -6.4 · 96 | -1.77 $ · 50 % (nec. 89 %) · t -1.6 · 6 | -1.71 $ · 54 % (nec. 88 %) · t -3.7 · 35 | -5.13 $ · 0 % · t – · 2 | – | -1.07 $ · 71 % (nec. 90 %) · t -1.0 · 7 | -2.32 $ · 48 % (nec. 89 %) · t -6.1 · 58 | – |
| todo a +30 %, stop −20 % | -2.20 $ · 42 % (nec. 80 %) · t -7.2 · 96 | -2.26 $ · 17 % (nec. 74 %) · t -2.3 · 6 | -1.91 $ · 43 % (nec. 79 %) · t -3.8 · 35 | -5.13 $ · 0 % · t – · 2 | – | -1.61 $ · 57 % (nec. 83 %) · t -1.3 · 7 | -2.24 $ · 45 % (nec. 81 %) · t -5.5 · 58 | – |
| todo a +50 %, stop −30 % | -2.92 $ · 28 % (nec. 70 %) · t -8.9 · 96 | -1.70 $ · 33 % (nec. 64 %) · t -1.3 · 6 | -2.07 $ · 37 % (nec. 68 %) · t -3.6 · 35 | -5.13 $ · 0 % · t – · 2 | – | -3.11 $ · 29 % (nec. 73 %) · t -2.4 · 7 | -2.25 $ · 40 % (nec. 71 %) · t -4.8 · 58 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.01 $ · 18 % (nec. 73 %) · t -11.6 · 96 | -2.29 $ · 33 % (nec. 95 %) · t -2.3 · 6 | -2.53 $ · 23 % (nec. 68 %) · t -5.3 · 35 | -5.13 $ · 0 % · t – · 2 | – | -3.40 $ · 0 % · t -5.5 · 7 | -2.11 $ · 36 % (nec. 66 %) · t -4.5 · 58 | – |
| salir a los 30 min (stop −30 %) | -4.94 $ · 0 % · t -66.0 · 96 | -4.61 $ · 0 % · t -8.5 · 6 | -4.74 $ · 0 % · t -26.5 · 35 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -5.05 $ · 0 % · t -88.6 · 58 | – |
| mitad a 2x, resto trailing 40 % | -4.25 $ · 4 % (nec. 58 %) · t -19.9 · 96 | -2.72 $ · 17 % (nec. 57 %) · t -2.1 · 6 | -3.73 $ · 6 % (nec. 53 %) · t -8.8 · 35 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.33 $ · 5 % (nec. 50 %) · t -9.3 · 58 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
