# Prueba en papel del radar

Actualizado: 2026-12-19 07:17 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **398** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 398 | 7.3 % | 70 % | 7.8 % | -1497.43 $ | -1510.49 $ | -3.795 $ | -34.6 |
| Alertas de explosión | 272 | 7.0 % | 76 % | 8.5 % | -1079.25 $ | -1086.65 $ | -3.995 $ | -32.6 |
| Momentum | 117 | 6.8 % | 57 % | 6.8 % | -406.23 $ | -411.68 $ | -3.519 $ | -15.4 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 32 | 9.4 % | 74 % | 9.4 % | -97.56 $ | -99.92 $ | -3.122 $ | -8.7 |
| Sin filtro ENTRAR YA | 366 | 7.1 % | 70 % | 7.7 % | -1399.87 $ | -1410.57 $ | -3.854 $ | -33.6 |
| Anti-scam (todas) | 206 | 11.7 % | 65 % | 10.7 % | -620.79 $ | -632.15 $ | -3.069 $ | -17.6 |
| **Anti-scam desde 17/12 17:00** | 187 | 10.2 % | 68 % | 10.2 % | -598.59 $ | -609.08 $ | -3.257 $ | -19.3 |
| Rechazadas por anti-scam | 192 | 2.6 % | 89 % | 4.7 % | -876.64 $ | -878.34 $ | -4.575 $ | -44.0 |
| **Anti-scam v2 desde 17/12 18:50** | 119 | 10.1 % | 73 % | 9.2 % | -393.58 $ | -400.67 $ | -3.367 $ | -16.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 219 | 4.1 % | 72 % | 6.8 % | -940.18 $ | -944.06 $ | -4.311 $ | -34.7 |

Cierres: liquidez desaparecida (rug): 242, stop -30 %: 126, cierre a las 24h: 18, TP hecho; resto al stop: 12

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
| 20 holders · plan | 53 | 20.8 % | 91 % | -175.13 $ | -176.39 $ | -3.328 $ | -10.4 |
| 20 holders + anti-scam v2 · plan | 20 | 5.0 % | 98 % | -77.54 $ | -78.64 $ | -3.932 $ | -11.0 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 102

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 7 | 0.0 % | – | -15.97 $ | -16.35 $ | -2.336 $ | -3.3 |
| Copia top semanal · espejo | 5 | 0.0 % | – | -10.65 $ | -10.95 $ | -2.190 $ | -2.2 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 3 | 0.0 % | – | -9.60 $ | -9.66 $ | -3.221 $ | -2.4 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 6 | 0.0 % | – | -15.14 $ | -15.40 $ | -2.567 $ | -3.2 |
| Copia anti-scam v2 · espejo | 4 | 0.0 % | – | -9.81 $ | -10.00 $ | -2.501 $ | -2.1 |
| Confluencia anti-scam v2 · plan | 389 | 9.3 % | 35 % | -785.08 $ | -814.78 $ | -2.095 $ | -13.3 |
| Confluencia (3+ top) · plan | 451 | 9.1 % | 32 % | -894.26 $ | -928.80 $ | -2.059 $ | -11.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.36 $ · 7 % (nec. 68 %) · t -23.4 · 252 | -2.26 $ · 13 % (nec. 61 %) · t -10.9 · 131 | -2.81 $ · 10 % (nec. 56 %) · t -8.2 · 60 | -1.29 $ · 14 % (nec. 41 %) · t -8.7 · 214 | -0.36 $ · 0 % · t – · 1 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.27 $ · 59 % (nec. 87 %) · t -8.1 · 252 | -0.60 $ · 66 % (nec. 83 %) · t -3.7 · 131 | -1.02 $ · 58 % (nec. 85 %) · t -3.6 · 60 | -0.95 $ · 43 % (nec. 79 %) · t -9.1 · 214 | -0.36 $ · 0 % · t – · 1 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.61 $ · 43 % (nec. 77 %) · t -9.4 · 252 | -0.71 $ · 49 % (nec. 69 %) · t -3.9 · 131 | -1.19 $ · 43 % (nec. 74 %) · t -3.8 · 60 | -0.88 $ · 28 % (nec. 61 %) · t -8.8 · 214 | -0.36 $ · 0 % · t – · 1 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.23 $ · 29 % (nec. 66 %) · t -11.7 · 252 | -1.20 $ · 35 % (nec. 60 %) · t -5.1 · 131 | -2.00 $ · 27 % (nec. 64 %) · t -5.5 · 60 | -0.94 $ · 27 % (nec. 50 %) · t -7.0 · 214 | -0.36 $ · 0 % · t – · 1 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.21 $ · 29 % (nec. 77 %) · t -13.7 · 252 | -1.06 $ · 47 % (nec. 75 %) · t -5.3 · 131 | -1.85 $ · 30 % (nec. 75 %) · t -5.9 · 60 | -1.03 $ · 33 % (nec. 68 %) · t -8.7 · 214 | -0.36 $ · 0 % · t – · 1 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.55 $ · 8 % (nec. 68 %) · t -23.6 · 252 | -2.41 $ · 13 % (nec. 59 %) · t -10.4 · 131 | -2.90 $ · 10 % (nec. 57 %) · t -8.1 · 60 | -1.06 $ · 14 % (nec. 32 %) · t -4.6 · 214 | -0.04 $ · 0 % · t – · 1 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.16 $ · 10 % (nec. 54 %) · t -18.3 · 252 | -1.91 $ · 17 % (nec. 47 %) · t -7.4 · 131 | -2.70 $ · 12 % (nec. 52 %) · t -7.5 · 60 | -1.18 $ · 14 % (nec. 35 %) · t -7.7 · 214 | -0.36 $ · 0 % · t – · 1 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.64 $ · 0 % · t -22.8 · 41 | -2.50 $ · 0 % · t -1.8 · 3 | -4.31 $ · 0 % · t -9.8 · 14 | – | – | -5.14 $ · 0 % · t -246.8 · 3 | -3.70 $ · 0 % · t -6.7 · 17 | – |
| todo a +20 %, stop −30 % | -1.73 $ · 56 % (nec. 88 %) · t -4.0 · 41 | -0.29 $ · 67 % (nec. 78 %) · t -0.4 · 3 | -1.79 $ · 50 % (nec. 87 %) · t -2.5 · 14 | – | – | -1.32 $ · 67 % (nec. 90 %) · t -0.7 · 3 | -2.06 $ · 53 % (nec. 89 %) · t -2.9 · 17 | – |
| todo a +30 %, stop −20 % | -2.44 $ · 34 % (nec. 79 %) · t -5.4 · 41 | -0.62 $ · 33 % (nec. 59 %) · t -0.8 · 3 | -2.10 $ · 36 % (nec. 78 %) · t -2.7 · 14 | – | – | -3.06 $ · 33 % (nec. 82 %) · t -1.5 · 3 | -2.17 $ · 47 % (nec. 82 %) · t -2.8 · 17 | – |
| todo a +50 %, stop −30 % | -3.30 $ · 22 % (nec. 70 %) · t -7.1 · 41 | +0.66 $ · 67 % (nec. 49 %) · t +0.5 · 3 | -2.61 $ · 29 % (nec. 69 %) · t -3.0 · 14 | – | – | -5.14 $ · 0 % · t -246.8 · 3 | -2.14 $ · 41 % (nec. 71 %) · t -2.4 · 17 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.36 $ · 15 % (nec. 86 %) · t -9.7 · 41 | -0.52 $ · 67 % (nec. 92 %) · t -0.7 · 3 | -3.05 $ · 14 % (nec. 72 %) · t -4.6 · 14 | – | – | -4.11 $ · 0 % · t -3.9 · 3 | -2.11 $ · 35 % (nec. 66 %) · t -2.4 · 17 | – |
| salir a los 30 min (stop −30 %) | -4.87 $ · 0 % · t -36.1 · 41 | -4.08 $ · 0 % · t -3.8 · 3 | -4.65 $ · 0 % · t -14.7 · 14 | – | – | -5.14 $ · 0 % · t -246.8 · 3 | -5.11 $ · 0 % · t -1014.5 · 17 | – |
| mitad a 2x, resto trailing 40 % | -4.45 $ · 5 % (nec. 58 %) · t -14.0 · 41 | -1.38 $ · 33 % (nec. 55 %) · t -0.6 · 3 | -3.99 $ · 7 % (nec. 53 %) · t -5.7 · 14 | – | – | -5.14 $ · 0 % · t -246.8 · 3 | -3.70 $ · 0 % · t -6.7 · 17 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
