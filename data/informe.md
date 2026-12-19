# Prueba en papel del radar

Actualizado: 2026-12-19 14:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **450** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 450 | 7.6 % | 72 % | 8.2 % | -1700.92 $ | -1714.92 $ | -3.811 $ | -37.4 |
| Alertas de explosión | 299 | 7.4 % | 77 % | 9.0 % | -1188.33 $ | -1196.02 $ | -4.000 $ | -34.1 |
| Momentum | 142 | 7.0 % | 62 % | 7.0 % | -500.63 $ | -506.74 $ | -3.569 $ | -18.0 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 33 | 9.1 % | 74 % | 9.1 % | -102.69 $ | -105.11 $ | -3.185 $ | -9.0 |
| Sin filtro ENTRAR YA | 417 | 7.4 % | 72 % | 8.2 % | -1598.22 $ | -1609.81 $ | -3.860 $ | -36.4 |
| Anti-scam (todas) | 219 | 11.4 % | 65 % | 10.5 % | -658.85 $ | -670.93 $ | -3.064 $ | -18.5 |
| **Anti-scam desde 17/12 17:00** | 200 | 10.0 % | 68 % | 10.0 % | -636.65 $ | -647.86 $ | -3.239 $ | -20.1 |
| Rechazadas por anti-scam | 231 | 3.9 % | 88 % | 6.1 % | -1042.07 $ | -1043.99 $ | -4.519 $ | -44.6 |
| **Anti-scam v2 desde 17/12 18:50** | 126 | 9.5 % | 73 % | 8.7 % | -415.20 $ | -422.47 $ | -3.353 $ | -17.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 264 | 5.3 % | 77 % | 8.0 % | -1122.04 $ | -1126.70 $ | -4.268 $ | -37.1 |

Cierres: liquidez desaparecida (rug): 282, stop -30 %: 137, cierre a las 24h: 18, TP hecho; resto al stop: 13

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts), HALO (+2.57 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 25 | 4.0 % | 81 % | -82.20 $ | -84.12 $ | -3.365 $ | -8.8 |
| Azar + anti-scam v1 · plan | 21 | 4.8 % | 80 % | -61.80 $ | -63.59 $ | -3.028 $ | -7.3 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 91 | 20.9 % | 69 % | -269.14 $ | -270.89 $ | -2.977 $ | -6.9 |
| 20 holders + anti-scam v2 · plan | 30 | 3.3 % | 98 % | -113.17 $ | -114.70 $ | -3.823 $ | -13.2 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 13 · confluencia 94

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 12 | 8.3 % | 85 % | -19.18 $ | -19.90 $ | -1.659 $ | -3.3 |
| Copia top semanal · espejo | 12 | 33.3 % | 61 % | -7.99 $ | -8.54 $ | -0.711 $ | -1.2 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 10 | 40.0 % | 65 % | -6.94 $ | -7.25 $ | -0.725 $ | -1.0 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 10 | 10.0 % | 87 % | -18.33 $ | -18.94 $ | -1.894 $ | -3.3 |
| Copia anti-scam v2 · espejo | 10 | 40.0 % | 66 % | -7.14 $ | -7.57 $ | -0.757 $ | -1.0 |
| Confluencia anti-scam v2 · plan | 457 | 10.9 % | 32 % | -804.08 $ | -838.96 $ | -1.836 $ | -10.7 |
| Confluencia (3+ top) · plan | 536 | 11.0 % | 31 % | -937.75 $ | -978.71 $ | -1.826 $ | -10.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.31 $ · 7 % (nec. 68 %) · t -23.3 · 258 | -2.22 $ · 13 % (nec. 61 %) · t -11.1 · 137 | -2.75 $ · 9 % (nec. 55 %) · t -8.5 · 64 | -1.13 $ · 14 % (nec. 35 %) · t -7.8 · 283 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.24 $ · 59 % (nec. 87 %) · t -8.1 · 258 | -0.58 $ · 66 % (nec. 83 %) · t -3.7 · 137 | -0.96 $ · 59 % (nec. 85 %) · t -3.5 · 64 | -0.90 $ · 42 % (nec. 78 %) · t -10.5 · 283 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.58 $ · 43 % (nec. 77 %) · t -9.4 · 258 | -0.68 $ · 49 % (nec. 69 %) · t -3.9 · 137 | -1.13 $ · 44 % (nec. 73 %) · t -3.8 · 64 | -0.81 $ · 28 % (nec. 60 %) · t -9.9 · 283 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.18 $ · 29 % (nec. 66 %) · t -11.6 · 258 | -1.15 $ · 36 % (nec. 59 %) · t -5.0 · 137 | -1.87 $ · 28 % (nec. 64 %) · t -5.3 · 64 | -0.90 $ · 26 % (nec. 49 %) · t -8.1 · 283 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.16 $ · 29 % (nec. 77 %) · t -13.5 · 258 | -1.01 $ · 47 % (nec. 75 %) · t -5.2 · 137 | -1.75 $ · 33 % (nec. 77 %) · t -5.9 · 64 | -0.97 $ · 33 % (nec. 68 %) · t -9.9 · 283 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.49 $ · 8 % (nec. 68 %) · t -23.5 · 258 | -2.36 $ · 13 % (nec. 60 %) · t -10.5 · 137 | -2.81 $ · 9 % (nec. 56 %) · t -8.3 · 64 | -0.59 $ · 14 % (nec. 21 %) · t -1.4 · 283 | -0.10 $ · 0 % · t – · 2 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.11 $ · 10 % (nec. 54 %) · t -18.2 · 258 | -1.87 $ · 17 % (nec. 46 %) · t -7.5 · 137 | -2.65 $ · 11 % (nec. 51 %) · t -7.8 · 64 | -1.08 $ · 14 % (nec. 33 %) · t -7.9 · 283 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.42 $ · 0 % · t -24.6 · 77 | -3.28 $ · 0 % · t -3.8 · 6 | -4.22 $ · 0 % · t -13.7 · 29 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -390.2 · 6 | -3.36 $ · 2 % (nec. 73 %) · t -9.4 · 45 | – |
| todo a +20 %, stop −30 % | -1.92 $ · 53 % (nec. 88 %) · t -6.0 · 77 | -1.77 $ · 50 % (nec. 89 %) · t -1.6 · 6 | -2.20 $ · 45 % (nec. 88 %) · t -4.3 · 29 | -5.13 $ · 0 % · t – · 2 | – | -1.34 $ · 67 % (nec. 90 %) · t -1.1 · 6 | -2.03 $ · 53 % (nec. 89 %) · t -4.7 · 45 | – |
| todo a +30 %, stop −20 % | -2.29 $ · 39 % (nec. 80 %) · t -6.8 · 77 | -2.26 $ · 17 % (nec. 74 %) · t -2.3 · 6 | -2.54 $ · 31 % (nec. 79 %) · t -4.8 · 29 | -5.13 $ · 0 % · t – · 2 | – | -2.05 $ · 50 % (nec. 83 %) · t -1.5 · 6 | -1.97 $ · 49 % (nec. 81 %) · t -4.2 · 45 | – |
| todo a +50 %, stop −30 % | -3.22 $ · 23 % (nec. 70 %) · t -9.3 · 77 | -1.70 $ · 33 % (nec. 64 %) · t -1.3 · 6 | -2.93 $ · 24 % (nec. 69 %) · t -5.1 · 29 | -5.13 $ · 0 % · t – · 2 | – | -3.96 $ · 17 % (nec. 73 %) · t -3.3 · 6 | -2.06 $ · 42 % (nec. 71 %) · t -3.8 · 45 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.08 $ · 18 % (nec. 78 %) · t -10.9 · 77 | -2.29 $ · 33 % (nec. 95 %) · t -2.3 · 6 | -3.14 $ · 17 % (nec. 76 %) · t -6.7 · 29 | -5.13 $ · 0 % · t – · 2 | – | -3.61 $ · 0 % · t -5.3 · 6 | -1.84 $ · 40 % (nec. 66 %) · t -3.4 · 45 | – |
| salir a los 30 min (stop −30 %) | -4.90 $ · 0 % · t -52.7 · 77 | -4.61 $ · 0 % · t -8.5 · 6 | -4.66 $ · 0 % · t -21.8 · 29 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -390.2 · 6 | -5.03 $ · 0 % · t -68.6 · 45 | – |
| mitad a 2x, resto trailing 40 % | -4.28 $ · 4 % (nec. 58 %) · t -18.4 · 77 | -2.72 $ · 17 % (nec. 57 %) · t -2.1 · 6 | -4.07 $ · 3 % (nec. 51 %) · t -10.1 · 29 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -390.2 · 6 | -3.23 $ · 4 % (nec. 50 %) · t -8.1 · 45 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
