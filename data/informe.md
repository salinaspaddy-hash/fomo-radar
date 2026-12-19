# Prueba en papel del radar

Actualizado: 2026-12-19 09:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **410** · abiertas: **15**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 410 | 7.1 % | 70 % | 7.6 % | -1547.94 $ | -1561.25 $ | -3.808 $ | -35.6 |
| Alertas de explosión | 277 | 6.9 % | 76 % | 8.3 % | -1104.75 $ | -1112.15 $ | -4.015 $ | -33.3 |
| Momentum | 124 | 6.5 % | 57 % | 6.5 % | -431.23 $ | -436.94 $ | -3.524 $ | -16.2 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 32 | 9.4 % | 74 % | 9.4 % | -97.56 $ | -99.92 $ | -3.122 $ | -8.7 |
| Sin filtro ENTRAR YA | 378 | 6.9 % | 70 % | 7.4 % | -1450.38 $ | -1461.33 $ | -3.866 $ | -34.6 |
| Anti-scam (todas) | 211 | 11.4 % | 65 % | 10.4 % | -635.59 $ | -647.20 $ | -3.067 $ | -18.0 |
| **Anti-scam desde 17/12 17:00** | 192 | 9.9 % | 68 % | 9.9 % | -613.40 $ | -624.14 $ | -3.251 $ | -19.7 |
| Rechazadas por anti-scam | 199 | 2.5 % | 89 % | 4.5 % | -912.34 $ | -914.04 $ | -4.593 $ | -45.7 |
| **Anti-scam v2 desde 17/12 18:50** | 122 | 9.8 % | 73 % | 9.0 % | -403.11 $ | -410.27 $ | -3.363 $ | -17.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 228 | 3.9 % | 72 % | 6.6 % | -981.15 $ | -985.23 $ | -4.321 $ | -36.0 |

Cierres: liquidez desaparecida (rug): 250, stop -30 %: 130, cierre a las 24h: 18, TP hecho; resto al stop: 12

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts), HALO (+2.57 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 22 | 4.5 % | 80 % | -66.90 $ | -68.69 $ | -3.122 $ | -7.6 |
| Azar + anti-scam v1 · plan | 20 | 5.0 % | 79 % | -56.70 $ | -58.43 $ | -2.922 $ | -6.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 63 | 20.6 % | 62 % | -183.60 $ | -185.01 $ | -2.937 $ | -5.0 |
| 20 holders + anti-scam v2 · plan | 24 | 4.2 % | 98 % | -95.28 $ | -96.54 $ | -4.022 $ | -12.8 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 7 · confluencia 97

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 9 | 11.1 % | 86 % | -15.52 $ | -16.03 $ | -1.781 $ | -2.7 |
| Copia top semanal · espejo | 7 | 14.3 % | 85 % | -10.20 $ | -10.63 $ | -1.519 $ | -1.9 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 5 | 20.0 % | 88 % | -9.15 $ | -9.35 $ | -1.869 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 7 | 14.3 % | 88 % | -14.67 $ | -15.07 $ | -2.153 $ | -2.7 |
| Copia anti-scam v2 · espejo | 5 | 20.0 % | 88 % | -9.35 $ | -9.67 $ | -1.934 $ | -1.8 |
| Confluencia anti-scam v2 · plan | 410 | 10.2 % | 35 % | -788.82 $ | -820.58 $ | -2.001 $ | -12.6 |
| Confluencia (3+ top) · plan | 477 | 10.3 % | 33 % | -904.19 $ | -941.28 $ | -1.973 $ | -11.5 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.35 $ · 7 % (nec. 68 %) · t -23.4 · 254 | -2.25 $ · 13 % (nec. 61 %) · t -11.0 · 133 | -2.78 $ · 10 % (nec. 56 %) · t -8.3 · 62 | -1.31 $ · 13 % (nec. 41 %) · t -9.7 · 239 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.26 $ · 59 % (nec. 87 %) · t -8.2 · 254 | -0.60 $ · 65 % (nec. 83 %) · t -3.7 · 133 | -1.00 $ · 58 % (nec. 85 %) · t -3.6 · 62 | -0.96 $ · 41 % (nec. 79 %) · t -10.0 · 239 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.61 $ · 43 % (nec. 77 %) · t -9.5 · 254 | -0.72 $ · 48 % (nec. 69 %) · t -4.0 · 133 | -1.20 $ · 42 % (nec. 73 %) · t -3.9 · 62 | -0.88 $ · 27 % (nec. 61 %) · t -9.6 · 239 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.21 $ · 29 % (nec. 66 %) · t -11.7 · 254 | -1.18 $ · 35 % (nec. 59 %) · t -5.1 · 133 | -1.93 $ · 27 % (nec. 64 %) · t -5.4 · 62 | -0.94 $ · 26 % (nec. 50 %) · t -7.6 · 239 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 29 % (nec. 77 %) · t -13.7 · 254 | -1.06 $ · 47 % (nec. 75 %) · t -5.4 · 133 | -1.82 $ · 31 % (nec. 75 %) · t -6.0 · 62 | -1.03 $ · 32 % (nec. 68 %) · t -9.4 · 239 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.53 $ · 7 % (nec. 68 %) · t -23.5 · 254 | -2.39 $ · 13 % (nec. 59 %) · t -10.4 · 133 | -2.84 $ · 10 % (nec. 56 %) · t -8.1 · 62 | -1.08 $ · 13 % (nec. 33 %) · t -5.2 · 239 | -0.10 $ · 0 % · t – · 2 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.15 $ · 10 % (nec. 54 %) · t -18.4 · 254 | -1.91 $ · 17 % (nec. 47 %) · t -7.6 · 133 | -2.67 $ · 11 % (nec. 52 %) · t -7.6 · 62 | -1.19 $ · 13 % (nec. 35 %) · t -8.5 · 239 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.72 $ · 0 % · t -27.4 · 49 | -3.16 $ · 0 % · t -2.7 · 4 | -4.45 $ · 0 % · t -12.1 · 17 | -5.10 $ · 0 % · t – · 1 | – | -5.14 $ · 0 % · t -246.8 · 3 | -3.81 $ · 0 % · t -8.9 · 26 | – |
| todo a +20 %, stop −30 % | -1.93 $ · 53 % (nec. 89 %) · t -4.8 · 49 | -1.50 $ · 50 % (nec. 87 %) · t -1.1 · 4 | -2.38 $ · 41 % (nec. 88 %) · t -3.5 · 17 | -5.10 $ · 0 % · t – · 1 | – | -1.32 $ · 67 % (nec. 90 %) · t -0.7 · 3 | -2.45 $ · 46 % (nec. 89 %) · t -4.3 · 26 | – |
| todo a +30 %, stop −20 % | -2.49 $ · 35 % (nec. 80 %) · t -6.0 · 49 | -1.76 $ · 25 % (nec. 73 %) · t -1.4 · 4 | -2.63 $ · 29 % (nec. 79 %) · t -3.8 · 17 | -5.10 $ · 0 % · t – · 1 | – | -3.06 $ · 33 % (nec. 82 %) · t -1.5 · 3 | -2.47 $ · 42 % (nec. 82 %) · t -4.0 · 26 | – |
| todo a +50 %, stop −30 % | -3.45 $ · 20 % (nec. 70 %) · t -8.3 · 49 | -0.79 $ · 50 % (nec. 64 %) · t -0.5 · 4 | -3.05 $ · 24 % (nec. 69 %) · t -4.1 · 17 | -5.10 $ · 0 % · t – · 1 | – | -5.14 $ · 0 % · t -246.8 · 3 | -2.34 $ · 38 % (nec. 71 %) · t -3.3 · 26 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.45 $ · 12 % (nec. 86 %) · t -11.4 · 49 | -1.68 $ · 50 % (nec. 95 %) · t -1.3 · 4 | -3.42 $ · 12 % (nec. 73 %) · t -5.9 · 17 | -5.10 $ · 0 % · t – · 1 | – | -4.11 $ · 0 % · t -3.9 · 3 | -2.42 $ · 31 % (nec. 65 %) · t -3.5 · 26 | – |
| salir a los 30 min (stop −30 %) | -4.91 $ · 0 % · t -43.4 · 49 | -4.35 $ · 0 % · t -5.3 · 4 | -4.74 $ · 0 % · t -18.0 · 17 | -5.10 $ · 0 % · t – · 1 | – | -5.14 $ · 0 % · t -246.8 · 3 | -5.11 $ · 0 % · t -1278.9 · 26 | – |
| mitad a 2x, resto trailing 40 % | -4.56 $ · 4 % (nec. 58 %) · t -17.1 · 49 | -2.32 $ · 25 % (nec. 58 %) · t -1.2 · 4 | -4.19 $ · 6 % (nec. 53 %) · t -7.2 · 17 | -5.10 $ · 0 % · t – · 1 | – | -5.14 $ · 0 % · t -246.8 · 3 | -3.81 $ · 0 % · t -8.9 · 26 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
