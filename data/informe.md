# Prueba en papel del radar

Actualizado: 2026-12-19 08:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **405** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 405 | 7.2 % | 70 % | 7.7 % | -1529.85 $ | -1543.08 $ | -3.810 $ | -35.2 |
| Alertas de explosión | 276 | 6.9 % | 76 % | 8.3 % | -1099.65 $ | -1107.05 $ | -4.011 $ | -33.2 |
| Momentum | 120 | 6.7 % | 57 % | 6.7 % | -418.25 $ | -423.87 $ | -3.532 $ | -15.8 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 32 | 9.4 % | 74 % | 9.4 % | -97.56 $ | -99.92 $ | -3.122 $ | -8.7 |
| Sin filtro ENTRAR YA | 373 | 7.0 % | 70 % | 7.5 % | -1432.29 $ | -1443.16 $ | -3.869 $ | -34.3 |
| Anti-scam (todas) | 208 | 11.5 % | 65 % | 10.6 % | -627.71 $ | -639.24 $ | -3.073 $ | -17.8 |
| **Anti-scam desde 17/12 17:00** | 189 | 10.1 % | 68 % | 10.1 % | -605.51 $ | -616.17 $ | -3.260 $ | -19.5 |
| Rechazadas por anti-scam | 197 | 2.5 % | 89 % | 4.6 % | -902.14 $ | -903.84 $ | -4.588 $ | -45.2 |
| **Anti-scam v2 desde 17/12 18:50** | 120 | 10.0 % | 73 % | 9.2 % | -398.68 $ | -405.84 $ | -3.382 $ | -17.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 225 | 4.0 % | 72 % | 6.7 % | -967.50 $ | -971.49 $ | -4.318 $ | -35.5 |

Cierres: liquidez desaparecida (rug): 248, stop -30 %: 127, cierre a las 24h: 18, TP hecho; resto al stop: 12

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts), HALO (+2.57 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 21 | 4.8 % | 80 % | -64.61 $ | -66.31 $ | -3.158 $ | -7.4 |
| Azar + anti-scam v1 · plan | 19 | 5.3 % | 79 % | -54.41 $ | -56.05 $ | -2.950 $ | -6.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 57 | 21.1 % | 60 % | -158.71 $ | -160.06 $ | -2.808 $ | -4.4 |
| 20 holders + anti-scam v2 · plan | 21 | 4.8 % | 98 % | -79.98 $ | -81.17 $ | -3.865 $ | -11.2 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 7 · confluencia 96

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
| Confluencia anti-scam v2 · plan | 396 | 9.3 % | 34 % | -785.89 $ | -816.36 $ | -2.062 $ | -12.9 |
| Confluencia (3+ top) · plan | 461 | 9.3 % | 32 % | -896.99 $ | -932.66 $ | -2.023 $ | -11.7 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.35 $ · 7 % (nec. 68 %) · t -23.4 · 254 | -2.25 $ · 13 % (nec. 61 %) · t -11.0 · 133 | -2.78 $ · 10 % (nec. 56 %) · t -8.3 · 62 | -1.31 $ · 13 % (nec. 41 %) · t -9.2 · 224 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.26 $ · 59 % (nec. 87 %) · t -8.2 · 254 | -0.60 $ · 65 % (nec. 83 %) · t -3.7 · 133 | -1.00 $ · 58 % (nec. 85 %) · t -3.6 · 62 | -0.96 $ · 42 % (nec. 79 %) · t -9.5 · 224 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.61 $ · 43 % (nec. 77 %) · t -9.5 · 254 | -0.72 $ · 48 % (nec. 69 %) · t -4.0 · 133 | -1.20 $ · 42 % (nec. 73 %) · t -3.9 · 62 | -0.89 $ · 27 % (nec. 61 %) · t -9.3 · 224 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.21 $ · 29 % (nec. 66 %) · t -11.7 · 254 | -1.18 $ · 35 % (nec. 59 %) · t -5.1 · 133 | -1.93 $ · 27 % (nec. 64 %) · t -5.4 · 62 | -0.95 $ · 26 % (nec. 50 %) · t -7.4 · 224 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 29 % (nec. 77 %) · t -13.7 · 254 | -1.06 $ · 47 % (nec. 75 %) · t -5.4 · 133 | -1.82 $ · 31 % (nec. 75 %) · t -6.0 · 62 | -1.05 $ · 32 % (nec. 68 %) · t -9.2 · 224 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.53 $ · 7 % (nec. 68 %) · t -23.5 · 254 | -2.39 $ · 13 % (nec. 59 %) · t -10.4 · 133 | -2.84 $ · 10 % (nec. 56 %) · t -8.1 · 62 | -1.06 $ · 14 % (nec. 33 %) · t -4.8 · 224 | -0.10 $ · 0 % · t – · 2 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.15 $ · 10 % (nec. 54 %) · t -18.4 · 254 | -1.91 $ · 17 % (nec. 47 %) · t -7.6 · 133 | -2.67 $ · 11 % (nec. 52 %) · t -7.6 · 62 | -1.20 $ · 13 % (nec. 35 %) · t -8.2 · 224 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.70 $ · 0 % · t -26.2 · 47 | -3.16 $ · 0 % · t -2.7 · 4 | -4.41 $ · 0 % · t -11.3 · 16 | – | – | -5.14 $ · 0 % · t -246.8 · 3 | -3.67 $ · 0 % · t -7.3 · 20 | – |
| todo a +20 %, stop −30 % | -1.92 $ · 53 % (nec. 89 %) · t -4.7 · 47 | -1.50 $ · 50 % (nec. 87 %) · t -1.1 · 4 | -2.21 $ · 44 % (nec. 88 %) · t -3.2 · 16 | – | – | -1.32 $ · 67 % (nec. 90 %) · t -0.7 · 3 | -2.23 $ · 50 % (nec. 89 %) · t -3.4 · 20 | – |
| todo a +30 %, stop −20 % | -2.51 $ · 34 % (nec. 80 %) · t -5.9 · 47 | -1.76 $ · 25 % (nec. 73 %) · t -1.4 · 4 | -2.48 $ · 31 % (nec. 79 %) · t -3.5 · 16 | – | – | -3.06 $ · 33 % (nec. 82 %) · t -1.5 · 3 | -2.30 $ · 45 % (nec. 82 %) · t -3.2 · 20 | – |
| todo a +50 %, stop −30 % | -3.38 $ · 21 % (nec. 70 %) · t -7.8 · 47 | -0.79 $ · 50 % (nec. 64 %) · t -0.5 · 4 | -2.92 $ · 25 % (nec. 69 %) · t -3.7 · 16 | – | – | -5.14 $ · 0 % · t -246.8 · 3 | -2.23 $ · 40 % (nec. 71 %) · t -2.7 · 20 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.45 $ · 13 % (nec. 86 %) · t -11.1 · 47 | -1.68 $ · 50 % (nec. 95 %) · t -1.3 · 4 | -3.31 $ · 12 % (nec. 73 %) · t -5.5 · 16 | – | – | -4.11 $ · 0 % · t -3.9 · 3 | -2.16 $ · 35 % (nec. 66 %) · t -2.7 · 20 | – |
| salir a los 30 min (stop −30 %) | -4.90 $ · 0 % · t -41.5 · 47 | -4.35 $ · 0 % · t -5.3 · 4 | -4.71 $ · 0 % · t -16.9 · 16 | – | – | -5.14 $ · 0 % · t -246.8 · 3 | -5.11 $ · 0 % · t -1187.1 · 20 | – |
| mitad a 2x, resto trailing 40 % | -4.53 $ · 4 % (nec. 58 %) · t -16.3 · 47 | -2.32 $ · 25 % (nec. 58 %) · t -1.2 · 4 | -4.14 $ · 6 % (nec. 53 %) · t -6.7 · 16 | – | – | -5.14 $ · 0 % · t -246.8 · 3 | -3.67 $ · 0 % · t -7.3 · 20 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
