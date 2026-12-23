# Prueba en papel del radar

Actualizado: 2026-12-23 01:35 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1212** · abiertas: **23**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1212 | 11.0 % | 70 % | 13.0 % | -4369.14 $ | -4404.99 $ | -3.634 $ | -50.5 |
| Alertas de explosión | 796 | 8.9 % | 73 % | 11.7 % | -3095.19 $ | -3116.42 $ | -3.915 $ | -49.3 |
| Momentum | 404 | 14.6 % | 66 % | 15.8 % | -1257.71 $ | -1272.12 $ | -3.149 $ | -21.9 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 76 | 18.4 % | 50 % | 19.7 % | -160.02 $ | -166.68 $ | -2.193 $ | -4.8 |
| Sin filtro ENTRAR YA | 1136 | 10.5 % | 73 % | 12.5 % | -4209.12 $ | -4238.31 $ | -3.731 $ | -53.5 |
| Anti-scam (todas) | 459 | 14.4 % | 61 % | 13.9 % | -1232.88 $ | -1262.14 $ | -2.750 $ | -20.8 |
| **Anti-scam desde 17/12 17:00** | 440 | 13.9 % | 61 % | 13.9 % | -1210.68 $ | -1239.07 $ | -2.816 $ | -21.2 |
| Rechazadas por anti-scam | 753 | 8.9 % | 79 % | 12.4 % | -3136.26 $ | -3142.86 $ | -4.174 $ | -54.1 |
| **Anti-scam v2 desde 17/12 18:50** | 310 | 13.9 % | 60 % | 13.2 % | -832.11 $ | -852.32 $ | -2.749 $ | -16.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 842 | 9.7 % | 76 % | 13.2 % | -3373.35 $ | -3386.92 $ | -4.022 $ | -52.2 |

Cierres: liquidez desaparecida (rug): 842, stop -30 %: 275, TP hecho; resto al stop: 48, cierre a las 24h: 47

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 142 | 15.5 % | 69 % | -426.45 $ | -436.98 $ | -3.077 $ | -13.6 |
| Azar + anti-scam v1 · plan | 125 | 17.6 % | 68 % | -344.79 $ | -354.81 $ | -2.839 $ | -11.5 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 543 | 18.0 % | 67 % | -1573.30 $ | -1589.47 $ | -2.927 $ | -21.1 |
| 20 holders + anti-scam v2 · plan | 220 | 15.9 % | 54 % | -511.47 $ | -523.97 $ | -2.382 $ | -10.9 |
| Control sin filtro · plan | 299 | 0.3 % | 97 % | -1213.73 $ | -1230.59 $ | -4.116 $ | -36.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 15 · confluencia 125

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 92 | 18.5 % | 37 % | -90.93 $ | -97.76 $ | -1.063 $ | -3.1 |
| Copia top semanal · espejo | 98 | 22.4 % | 37 % | -70.93 $ | -78.77 $ | -0.804 $ | -2.3 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 96 | 22.9 % | 38 % | -69.88 $ | -77.48 $ | -0.807 $ | -2.3 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 80 | 16.2 % | 39 % | -94.39 $ | -99.77 $ | -1.247 $ | -4.3 |
| Copia anti-scam v2 · espejo | 87 | 20.7 % | 40 % | -75.38 $ | -81.89 $ | -0.941 $ | -3.0 |
| Confluencia anti-scam v2 · plan | 1419 | 15.1 % | 33 % | -1976.13 $ | -2085.13 $ | -1.469 $ | -12.8 |
| Confluencia (3+ top) · plan | 1663 | 14.5 % | 33 % | -2453.59 $ | -2580.15 $ | -1.552 $ | -14.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): TermiApes (+27 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.04 $ · 9 % (nec. 70 %) · t -22.9 · 296 | -2.05 $ · 14 % (nec. 62 %) · t -12.1 · 167 | -2.46 $ · 10 % (nec. 57 %) · t -9.2 · 81 | -1.13 $ · 15 % (nec. 38 %) · t -9.8 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.89 $ · 38 % (nec. 57 %) · t -1.4 · 21 | -1.31 $ · 17 % (nec. 41 %) · t -2.1 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |
| todo a +20 %, stop −30 % | -1.10 $ · 60 % (nec. 86 %) · t -8.1 · 296 | -0.51 $ · 66 % (nec. 82 %) · t -3.8 · 167 | -0.82 $ · 59 % (nec. 83 %) · t -3.7 · 81 | -0.78 $ · 45 % (nec. 77 %) · t -10.9 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.36 $ · 76 % (nec. 86 %) · t -0.9 · 21 | -1.12 $ · 59 % (nec. 86 %) · t -2.5 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |
| todo a +30 %, stop −20 % | -1.47 $ · 41 % (nec. 75 %) · t -9.9 · 296 | -0.70 $ · 44 % (nec. 67 %) · t -4.7 · 167 | -1.08 $ · 38 % (nec. 70 %) · t -4.5 · 81 | -0.69 $ · 31 % (nec. 59 %) · t -10.0 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.17 $ · 67 % (nec. 72 %) · t -0.4 · 21 | -1.38 $ · 34 % (nec. 72 %) · t -3.1 · 29 | -0.60 $ · 0 % · t -2.7 · 6 |
| todo a +50 %, stop −30 % | -1.99 $ · 29 % (nec. 65 %) · t -11.7 · 296 | -1.08 $ · 34 % (nec. 58 %) · t -5.6 · 167 | -1.67 $ · 27 % (nec. 62 %) · t -5.7 · 81 | -0.83 $ · 27 % (nec. 49 %) · t -8.9 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.14 $ · 57 % (nec. 60 %) · t -0.3 · 21 | -0.76 $ · 48 % (nec. 64 %) · t -1.4 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |
| mitad a +30 %, resto a 2x o a 0 % | -1.97 $ · 31 % (nec. 77 %) · t -13.6 · 296 | -0.97 $ · 46 % (nec. 75 %) · t -5.9 · 167 | -1.61 $ · 32 % (nec. 77 %) · t -6.6 · 81 | -0.88 $ · 37 % (nec. 70 %) · t -10.8 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.25 $ · 57 % (nec. 63 %) · t -0.5 · 21 | -0.66 $ · 48 % (nec. 61 %) · t -1.1 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |
| salir a los 30 min (stop −30 %) | -3.15 $ · 9 % (nec. 70 %) · t -22.2 · 296 | -2.07 $ · 14 % (nec. 60 %) · t -10.7 · 167 | -2.46 $ · 7 % (nec. 52 %) · t -8.8 · 81 | -0.64 $ · 15 % (nec. 24 %) · t -2.0 · 378 | -0.10 $ · 0 % · t – · 2 | -1.72 $ · 14 % (nec. 87 %) · t -3.4 · 21 | -2.47 $ · 14 % (nec. 43 %) · t -2.9 · 29 | -0.69 $ · 0 % · t -2.6 · 6 |
| mitad a 2x, resto trailing 40 % | -2.81 $ · 11 % (nec. 54 %) · t -17.6 · 296 | -1.71 $ · 17 % (nec. 45 %) · t -7.9 · 167 | -2.36 $ · 11 % (nec. 52 %) · t -8.4 · 81 | -1.06 $ · 15 % (nec. 35 %) · t -9.6 · 378 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.75 $ · 38 % (nec. 53 %) · t -1.1 · 21 | -1.51 $ · 17 % (nec. 51 %) · t -3.0 · 29 | -0.67 $ · 0 % · t -2.4 · 6 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.41 $ · 6 % (nec. 66 %) · t -37.0 · 692 | -1.76 $ · 18 % (nec. 56 %) · t -8.8 · 186 | -2.72 $ · 8 % (nec. 54 %) · t -14.8 · 234 | -1.00 $ · 17 % (nec. 36 %) · t -9.1 · 717 | -1.00 $ · 20 % (nec. 44 %) · t -3.5 · 55 | -3.05 $ · 11 % (nec. 70 %) · t -12.7 · 103 | -2.80 $ · 8 % (nec. 72 %) · t -23.4 · 399 | -0.55 $ · 6 % (nec. 39 %) · t -3.0 · 32 |
| todo a +20 %, stop −30 % | -1.36 $ · 58 % (nec. 87 %) · t -14.1 · 692 | -0.85 $ · 54 % (nec. 82 %) · t -6.5 · 186 | -0.93 $ · 62 % (nec. 85 %) · t -6.4 · 234 | -0.82 $ · 47 % (nec. 78 %) · t -14.5 · 717 | -0.76 $ · 45 % (nec. 77 %) · t -4.2 · 55 | -0.95 $ · 66 % (nec. 88 %) · t -4.2 · 103 | -1.66 $ · 45 % (nec. 85 %) · t -13.2 · 399 | -0.52 $ · 9 % (nec. 60 %) · t -3.1 · 32 |
| todo a +30 %, stop −20 % | -1.63 $ · 45 % (nec. 78 %) · t -15.3 · 692 | -0.92 $ · 39 % (nec. 68 %) · t -6.3 · 186 | -1.00 $ · 50 % (nec. 74 %) · t -6.2 · 234 | -0.84 $ · 29 % (nec. 61 %) · t -15.4 · 717 | -0.79 $ · 25 % (nec. 58 %) · t -4.8 · 55 | -1.09 $ · 54 % (nec. 78 %) · t -4.3 · 103 | -1.63 $ · 38 % (nec. 76 %) · t -12.3 · 399 | -0.55 $ · 6 % (nec. 52 %) · t -3.3 · 32 |
| todo a +50 %, stop −30 % | -2.08 $ · 34 % (nec. 67 %) · t -17.0 · 692 | -1.04 $ · 34 % (nec. 57 %) · t -5.7 · 186 | -1.28 $ · 42 % (nec. 64 %) · t -6.3 · 234 | -0.91 $ · 27 % (nec. 51 %) · t -12.7 · 717 | -0.68 $ · 33 % (nec. 52 %) · t -2.9 · 55 | -1.54 $ · 42 % (nec. 69 %) · t -5.1 · 103 | -1.85 $ · 33 % (nec. 66 %) · t -12.2 · 399 | -0.54 $ · 6 % (nec. 38 %) · t -3.0 · 32 |
| mitad a +30 %, resto a 2x o a 0 % | -2.19 $ · 28 % (nec. 71 %) · t -20.9 · 692 | -1.17 $ · 40 % (nec. 74 %) · t -7.5 · 186 | -1.41 $ · 36 % (nec. 65 %) · t -7.9 · 234 | -0.88 $ · 37 % (nec. 66 %) · t -13.2 · 717 | -0.78 $ · 40 % (nec. 69 %) · t -3.7 · 55 | -1.84 $ · 31 % (nec. 71 %) · t -7.3 · 103 | -1.76 $ · 30 % (nec. 64 %) · t -12.1 · 399 | -0.52 $ · 6 % (nec. 32 %) · t -2.7 · 32 |
| salir a los 30 min (stop −30 %) | -3.86 $ · 5 % (nec. 53 %) · t -37.9 · 692 | -1.53 $ · 15 % (nec. 38 %) · t -5.6 · 186 | -3.32 $ · 6 % (nec. 43 %) · t -14.7 · 234 | -0.73 $ · 18 % (nec. 31 %) · t -4.8 · 717 | -0.56 $ · 27 % (nec. 53 %) · t -2.7 · 55 | -3.48 $ · 7 % (nec. 81 %) · t -15.5 · 103 | -3.63 $ · 5 % (nec. 79 %) · t -33.9 · 399 | -0.52 $ · 0 % · t -3.3 · 32 |
| mitad a 2x, resto trailing 40 % | -3.16 $ · 9 % (nec. 48 %) · t -27.8 · 692 | -1.39 $ · 18 % (nec. 39 %) · t -6.1 · 186 | -2.45 $ · 11 % (nec. 43 %) · t -12.0 · 234 | -0.89 $ · 17 % (nec. 32 %) · t -8.1 · 717 | -1.00 $ · 20 % (nec. 44 %) · t -3.9 · 55 | -3.07 $ · 11 % (nec. 73 %) · t -13.3 · 103 | -2.65 $ · 9 % (nec. 54 %) · t -19.3 · 399 | -0.53 $ · 6 % (nec. 33 %) · t -2.8 · 32 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
