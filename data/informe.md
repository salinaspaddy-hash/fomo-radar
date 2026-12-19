# Prueba en papel del radar

Actualizado: 2026-12-19 14:47 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **458** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 458 | 7.6 % | 70 % | 8.5 % | -1717.55 $ | -1731.79 $ | -3.781 $ | -36.4 |
| Alertas de explosión | 304 | 7.6 % | 73 % | 9.2 % | -1197.72 $ | -1205.51 $ | -3.965 $ | -32.5 |
| Momentum | 145 | 6.9 % | 62 % | 7.6 % | -507.88 $ | -514.12 $ | -3.546 $ | -18.1 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 33 | 9.1 % | 74 % | 9.1 % | -102.69 $ | -105.11 $ | -3.185 $ | -9.0 |
| Sin filtro ENTRAR YA | 425 | 7.5 % | 70 % | 8.5 % | -1614.86 $ | -1626.67 $ | -3.827 $ | -35.3 |
| Anti-scam (todas) | 221 | 11.3 % | 65 % | 10.9 % | -661.05 $ | -673.36 $ | -3.047 $ | -18.5 |
| **Anti-scam desde 17/12 17:00** | 202 | 9.9 % | 68 % | 10.4 % | -638.85 $ | -650.30 $ | -3.219 $ | -20.1 |
| Rechazadas por anti-scam | 237 | 4.2 % | 78 % | 6.3 % | -1056.50 $ | -1058.42 $ | -4.466 $ | -39.6 |
| **Anti-scam v2 desde 17/12 18:50** | 127 | 9.4 % | 72 % | 8.7 % | -417.34 $ | -424.70 $ | -3.344 $ | -17.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 271 | 5.5 % | 71 % | 8.5 % | -1136.54 $ | -1141.33 $ | -4.212 $ | -34.4 |

Cierres: liquidez desaparecida (rug): 287, stop -30 %: 139, cierre a las 24h: 18, TP hecho; resto al stop: 14

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 27 | 3.7 % | 82 % | -92.45 $ | -94.50 $ | -3.500 $ | -9.6 |
| Azar + anti-scam v1 · plan | 23 | 4.3 % | 80 % | -72.05 $ | -73.97 $ | -3.216 $ | -8.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 97 | 19.6 % | 70 % | -297.65 $ | -299.41 $ | -3.087 $ | -7.6 |
| 20 holders + anti-scam v2 · plan | 32 | 3.1 % | 98 % | -123.37 $ | -124.90 $ | -3.903 $ | -14.1 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 12 · confluencia 95

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 13 | 7.7 % | 85 % | -21.82 $ | -22.63 $ | -1.741 $ | -3.7 |
| Copia top semanal · espejo | 13 | 30.8 % | 63 % | -10.62 $ | -11.27 $ | -0.867 $ | -1.5 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 11 | 36.4 % | 67 % | -9.58 $ | -9.98 $ | -0.907 $ | -1.3 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 11 | 9.1 % | 87 % | -20.97 $ | -21.67 $ | -1.970 $ | -3.7 |
| Copia anti-scam v2 · espejo | 11 | 36.4 % | 67 % | -9.78 $ | -10.30 $ | -0.937 $ | -1.4 |
| Confluencia anti-scam v2 · plan | 462 | 11.0 % | 32 % | -808.98 $ | -844.44 $ | -1.828 $ | -10.7 |
| Confluencia (3+ top) · plan | 541 | 11.1 % | 31 % | -942.65 $ | -984.19 $ | -1.819 $ | -10.5 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.30 $ · 7 % (nec. 68 %) · t -23.3 · 260 | -2.22 $ · 13 % (nec. 61 %) · t -11.2 · 138 | -2.74 $ · 9 % (nec. 55 %) · t -8.6 · 65 | -1.12 $ · 14 % (nec. 35 %) · t -7.8 · 287 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.25 $ · 59 % (nec. 87 %) · t -8.2 · 260 | -0.59 $ · 65 % (nec. 83 %) · t -3.8 · 138 | -0.97 $ · 58 % (nec. 84 %) · t -3.7 · 65 | -0.88 $ · 43 % (nec. 78 %) · t -10.4 · 287 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.58 $ · 43 % (nec. 77 %) · t -9.5 · 260 | -0.69 $ · 49 % (nec. 69 %) · t -3.9 · 138 | -1.13 $ · 43 % (nec. 73 %) · t -3.9 · 65 | -0.80 $ · 29 % (nec. 60 %) · t -9.8 · 287 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.17 $ · 29 % (nec. 66 %) · t -11.6 · 260 | -1.15 $ · 36 % (nec. 59 %) · t -5.1 · 138 | -1.87 $ · 28 % (nec. 63 %) · t -5.4 · 65 | -0.89 $ · 26 % (nec. 49 %) · t -8.0 · 287 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.16 $ · 29 % (nec. 77 %) · t -13.6 · 260 | -1.02 $ · 47 % (nec. 75 %) · t -5.3 · 138 | -1.76 $ · 32 % (nec. 77 %) · t -6.0 · 65 | -0.97 $ · 33 % (nec. 68 %) · t -10.0 · 287 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.48 $ · 8 % (nec. 68 %) · t -23.4 · 260 | -2.35 $ · 13 % (nec. 60 %) · t -10.6 · 138 | -2.79 $ · 9 % (nec. 56 %) · t -8.4 · 65 | -0.60 $ · 14 % (nec. 22 %) · t -1.5 · 287 | -0.10 $ · 0 % · t – · 2 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.09 $ · 10 % (nec. 54 %) · t -18.3 · 260 | -1.87 $ · 17 % (nec. 46 %) · t -7.6 · 138 | -2.63 $ · 11 % (nec. 51 %) · t -7.9 · 65 | -1.07 $ · 14 % (nec. 33 %) · t -7.9 · 287 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.44 $ · 0 % · t -25.3 · 79 | -3.28 $ · 0 % · t -3.8 · 6 | -4.22 $ · 0 % · t -13.7 · 29 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.51 $ · 2 % (nec. 74 %) · t -10.5 · 49 | – |
| todo a +20 %, stop −30 % | -1.93 $ · 53 % (nec. 88 %) · t -6.1 · 79 | -1.77 $ · 50 % (nec. 89 %) · t -1.6 · 6 | -2.20 $ · 45 % (nec. 88 %) · t -4.3 · 29 | -5.13 $ · 0 % · t – · 2 | – | -1.07 $ · 71 % (nec. 90 %) · t -1.0 · 7 | -2.28 $ · 49 % (nec. 89 %) · t -5.5 · 49 | – |
| todo a +30 %, stop −20 % | -2.36 $ · 38 % (nec. 80 %) · t -7.1 · 79 | -2.26 $ · 17 % (nec. 74 %) · t -2.3 · 6 | -2.54 $ · 31 % (nec. 79 %) · t -4.8 · 29 | -5.13 $ · 0 % · t – · 2 | – | -1.61 $ · 57 % (nec. 83 %) · t -1.3 · 7 | -2.23 $ · 45 % (nec. 81 %) · t -5.0 · 49 | – |
| todo a +50 %, stop −30 % | -3.27 $ · 23 % (nec. 70 %) · t -9.6 · 79 | -1.70 $ · 33 % (nec. 64 %) · t -1.3 · 6 | -2.93 $ · 24 % (nec. 69 %) · t -5.1 · 29 | -5.13 $ · 0 % · t – · 2 | – | -3.11 $ · 29 % (nec. 73 %) · t -2.4 · 7 | -2.31 $ · 39 % (nec. 71 %) · t -4.6 · 49 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.13 $ · 18 % (nec. 78 %) · t -11.3 · 79 | -2.29 $ · 33 % (nec. 95 %) · t -2.3 · 6 | -3.14 $ · 17 % (nec. 76 %) · t -6.7 · 29 | -5.13 $ · 0 % · t – · 2 | – | -3.40 $ · 0 % · t -5.5 · 7 | -2.11 $ · 37 % (nec. 67 %) · t -4.1 · 49 | – |
| salir a los 30 min (stop −30 %) | -4.90 $ · 0 % · t -54.1 · 79 | -4.61 $ · 0 % · t -8.5 · 6 | -4.66 $ · 0 % · t -21.8 · 29 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -5.04 $ · 0 % · t -74.7 · 49 | – |
| mitad a 2x, resto trailing 40 % | -4.30 $ · 4 % (nec. 58 %) · t -18.9 · 79 | -2.72 $ · 17 % (nec. 57 %) · t -2.1 · 6 | -4.07 $ · 3 % (nec. 51 %) · t -10.1 · 29 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.38 $ · 4 % (nec. 51 %) · t -9.1 · 49 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
