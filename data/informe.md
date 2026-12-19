# Prueba en papel del radar

Actualizado: 2026-12-19 13:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **444** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 444 | 7.4 % | 73 % | 7.9 % | -1685.44 $ | -1699.45 $ | -3.828 $ | -37.6 |
| Alertas de explosión | 296 | 7.1 % | 78 % | 8.4 % | -1185.20 $ | -1192.89 $ | -4.030 $ | -34.8 |
| Momentum | 139 | 7.2 % | 62 % | 7.2 % | -488.29 $ | -494.39 $ | -3.557 $ | -17.6 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 33 | 9.1 % | 74 % | 9.1 % | -102.69 $ | -105.11 $ | -3.185 $ | -9.0 |
| Sin filtro ENTRAR YA | 411 | 7.3 % | 72 % | 7.8 % | -1582.75 $ | -1594.33 $ | -3.879 $ | -36.6 |
| Anti-scam (todas) | 219 | 11.4 % | 65 % | 10.5 % | -658.85 $ | -670.93 $ | -3.064 $ | -18.5 |
| **Anti-scam desde 17/12 17:00** | 200 | 10.0 % | 68 % | 10.0 % | -636.65 $ | -647.86 $ | -3.239 $ | -20.1 |
| Rechazadas por anti-scam | 225 | 3.6 % | 92 % | 5.3 % | -1026.60 $ | -1028.52 $ | -4.571 $ | -47.0 |
| **Anti-scam v2 desde 17/12 18:50** | 126 | 9.5 % | 73 % | 8.7 % | -415.20 $ | -422.47 $ | -3.353 $ | -17.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 258 | 5.0 % | 77 % | 7.4 % | -1106.56 $ | -1111.23 $ | -4.307 $ | -37.9 |

Cierres: liquidez desaparecida (rug): 277, stop -30 %: 136, cierre a las 24h: 18, TP hecho; resto al stop: 13

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts), HALO (+2.57 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 24 | 4.2 % | 81 % | -77.10 $ | -79.02 $ | -3.292 $ | -8.4 |
| Azar + anti-scam v1 · plan | 21 | 4.8 % | 80 % | -61.80 $ | -63.59 $ | -3.028 $ | -7.3 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 90 | 20.0 % | 68 % | -269.57 $ | -271.32 $ | -3.015 $ | -7.0 |
| 20 holders + anti-scam v2 · plan | 30 | 3.3 % | 98 % | -113.17 $ | -114.70 $ | -3.823 $ | -13.2 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 13 · confluencia 96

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
| Confluencia anti-scam v2 · plan | 456 | 11.0 % | 32 % | -802.18 $ | -837.06 $ | -1.836 $ | -10.6 |
| Confluencia (3+ top) · plan | 535 | 11.0 % | 31 % | -935.84 $ | -976.81 $ | -1.826 $ | -10.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.33 $ · 7 % (nec. 68 %) · t -23.5 · 257 | -2.24 $ · 12 % (nec. 61 %) · t -11.2 · 136 | -2.75 $ · 9 % (nec. 55 %) · t -8.5 · 64 | -1.13 $ · 14 % (nec. 35 %) · t -7.8 · 282 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.25 $ · 59 % (nec. 87 %) · t -8.2 · 257 | -0.59 $ · 65 % (nec. 83 %) · t -3.8 · 136 | -0.96 $ · 59 % (nec. 85 %) · t -3.5 · 64 | -0.91 $ · 41 % (nec. 78 %) · t -10.6 · 282 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.59 $ · 43 % (nec. 77 %) · t -9.4 · 257 | -0.69 $ · 49 % (nec. 69 %) · t -3.9 · 136 | -1.13 $ · 44 % (nec. 73 %) · t -3.8 · 64 | -0.82 $ · 28 % (nec. 60 %) · t -10.0 · 282 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.19 $ · 29 % (nec. 66 %) · t -11.6 · 257 | -1.17 $ · 35 % (nec. 59 %) · t -5.1 · 136 | -1.87 $ · 28 % (nec. 64 %) · t -5.3 · 64 | -0.91 $ · 26 % (nec. 50 %) · t -8.2 · 282 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.18 $ · 29 % (nec. 77 %) · t -13.7 · 257 | -1.04 $ · 47 % (nec. 76 %) · t -5.4 · 136 | -1.75 $ · 33 % (nec. 77 %) · t -5.9 · 64 | -0.98 $ · 33 % (nec. 68 %) · t -9.9 · 282 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.51 $ · 7 % (nec. 68 %) · t -23.6 · 257 | -2.38 $ · 12 % (nec. 59 %) · t -10.6 · 136 | -2.81 $ · 9 % (nec. 56 %) · t -8.3 · 64 | -0.60 $ · 14 % (nec. 21 %) · t -1.4 · 282 | -0.10 $ · 0 % · t – · 2 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.13 $ · 10 % (nec. 54 %) · t -18.5 · 257 | -1.91 $ · 16 % (nec. 46 %) · t -7.7 · 136 | -2.65 $ · 11 % (nec. 51 %) · t -7.8 · 64 | -1.08 $ · 14 % (nec. 33 %) · t -7.9 · 282 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.51 $ · 0 % · t -26.5 · 73 | -3.28 $ · 0 % · t -3.8 · 6 | -4.19 $ · 0 % · t -13.2 · 28 | -5.13 $ · 0 % · t – · 2 | – | -5.15 $ · 0 % · t -412.0 · 5 | -3.43 $ · 2 % (nec. 73 %) · t -9.6 · 44 | – |
| todo a +20 %, stop −30 % | -1.98 $ · 52 % (nec. 88 %) · t -6.0 · 73 | -1.77 $ · 50 % (nec. 89 %) · t -1.6 · 6 | -2.10 $ · 46 % (nec. 88 %) · t -4.0 · 28 | -5.13 $ · 0 % · t – · 2 | – | -0.58 $ · 80 % (nec. 90 %) · t -0.5 · 5 | -2.09 $ · 52 % (nec. 89 %) · t -4.8 · 44 | – |
| todo a +30 %, stop −20 % | -2.39 $ · 37 % (nec. 80 %) · t -7.0 · 73 | -2.26 $ · 17 % (nec. 74 %) · t -2.3 · 6 | -2.44 $ · 32 % (nec. 79 %) · t -4.5 · 28 | -5.13 $ · 0 % · t – · 2 | – | -1.44 $ · 60 % (nec. 83 %) · t -0.9 · 5 | -2.04 $ · 48 % (nec. 81 %) · t -4.3 · 44 | – |
| todo a +50 %, stop −30 % | -3.31 $ · 22 % (nec. 70 %) · t -9.5 · 73 | -1.70 $ · 33 % (nec. 64 %) · t -1.3 · 6 | -2.85 $ · 25 % (nec. 69 %) · t -4.9 · 28 | -5.13 $ · 0 % · t – · 2 | – | -3.73 $ · 20 % (nec. 73 %) · t -2.6 · 5 | -2.16 $ · 41 % (nec. 71 %) · t -4.0 · 44 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.19 $ · 16 % (nec. 79 %) · t -11.4 · 73 | -2.29 $ · 33 % (nec. 95 %) · t -2.3 · 6 | -3.07 $ · 18 % (nec. 76 %) · t -6.4 · 28 | -5.13 $ · 0 % · t – · 2 | – | -3.31 $ · 0 % · t -4.4 · 5 | -1.95 $ · 39 % (nec. 66 %) · t -3.6 · 44 | – |
| salir a los 30 min (stop −30 %) | -4.89 $ · 0 % · t -49.9 · 73 | -4.61 $ · 0 % · t -8.5 · 6 | -4.65 $ · 0 % · t -21.0 · 28 | -5.13 $ · 0 % · t – · 2 | – | -5.15 $ · 0 % · t -412.0 · 5 | -5.03 $ · 0 % · t -67.0 · 44 | – |
| mitad a 2x, resto trailing 40 % | -4.41 $ · 3 % (nec. 57 %) · t -20.3 · 73 | -2.72 $ · 17 % (nec. 57 %) · t -2.1 · 6 | -4.03 $ · 4 % (nec. 51 %) · t -9.7 · 28 | -5.13 $ · 0 % · t – · 2 | – | -5.15 $ · 0 % · t -412.0 · 5 | -3.29 $ · 5 % (nec. 51 %) · t -8.2 · 44 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
