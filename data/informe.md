# Prueba en papel del radar

Actualizado: 2026-12-23 09:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1265** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1265 | 11.0 % | 71 % | 13.0 % | -4560.68 $ | -4598.45 $ | -3.635 $ | -51.8 |
| Alertas de explosión | 831 | 8.9 % | 73 % | 11.8 % | -3224.79 $ | -3247.29 $ | -3.908 $ | -50.3 |
| Momentum | 422 | 14.7 % | 67 % | 15.6 % | -1319.65 $ | -1334.72 $ | -3.163 $ | -22.7 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 80 | 18.8 % | 49 % | 20.0 % | -162.18 $ | -169.33 $ | -2.117 $ | -4.8 |
| Sin filtro ENTRAR YA | 1185 | 10.5 % | 74 % | 12.5 % | -4398.49 $ | -4429.13 $ | -3.738 $ | -55.1 |
| Anti-scam (todas) | 480 | 14.2 % | 61 % | 13.5 % | -1296.66 $ | -1327.52 $ | -2.766 $ | -21.6 |
| **Anti-scam desde 17/12 17:00** | 461 | 13.7 % | 62 % | 13.4 % | -1274.46 $ | -1304.46 $ | -2.830 $ | -22.0 |
| Rechazadas por anti-scam | 785 | 9.0 % | 79 % | 12.6 % | -3264.01 $ | -3270.93 $ | -4.167 $ | -55.2 |
| **Anti-scam v2 desde 17/12 18:50** | 323 | 13.9 % | 60 % | 13.0 % | -859.48 $ | -880.80 $ | -2.727 $ | -17.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 882 | 9.8 % | 76 % | 13.3 % | -3537.52 $ | -3551.90 $ | -4.027 $ | -53.8 |

Cierres: liquidez desaparecida (rug): 880, stop -30 %: 286, TP hecho; resto al stop: 50, cierre a las 24h: 49

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 148 | 14.9 % | 69 % | -451.13 $ | -462.05 $ | -3.122 $ | -14.3 |
| Azar + anti-scam v1 · plan | 131 | 16.8 % | 68 % | -369.46 $ | -379.88 $ | -2.900 $ | -12.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 576 | 18.1 % | 66 % | -1651.34 $ | -1668.54 $ | -2.897 $ | -21.2 |
| 20 holders + anti-scam v2 · plan | 230 | 16.1 % | 53 % | -526.75 $ | -539.75 $ | -2.347 $ | -11.0 |
| Control sin filtro · plan | 328 | 0.3 % | 97 % | -1347.03 $ | -1365.26 $ | -4.162 $ | -39.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 109

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 102 | 24.5 % | 36 % | -60.24 $ | -68.50 $ | -0.672 $ | -2.0 |
| Copia top semanal · espejo | 102 | 21.6 % | 37 % | -77.02 $ | -85.18 $ | -0.835 $ | -2.5 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 100 | 22.0 % | 38 % | -75.97 $ | -83.90 $ | -0.839 $ | -2.5 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 90 | 23.3 % | 37 % | -63.70 $ | -70.50 $ | -0.783 $ | -2.5 |
| Copia anti-scam v2 · espejo | 91 | 19.8 % | 39 % | -81.47 $ | -88.30 $ | -0.970 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 1516 | 15.5 % | 33 % | -2064.51 $ | -2181.22 $ | -1.439 $ | -13.2 |
| Confluencia (3+ top) · plan | 1778 | 14.8 % | 34 % | -2583.18 $ | -2718.59 $ | -1.529 $ | -15.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 6. Con backtest positivo (copia a 60 s, 7 días): TermiApes (+36 %)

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
| plan actual (−30 %, mitad a 2x) | -3.41 $ · 6 % (nec. 66 %) · t -38.5 · 738 | -1.81 $ · 18 % (nec. 57 %) · t -9.5 · 202 | -2.72 $ · 8 % (nec. 56 %) · t -15.5 · 252 | -1.00 $ · 17 % (nec. 36 %) · t -10.0 · 804 | -1.06 $ · 19 % (nec. 47 %) · t -4.9 · 77 | -3.09 $ · 10 % (nec. 70 %) · t -13.5 · 110 | -2.74 $ · 8 % (nec. 66 %) · t -23.1 · 438 | -0.54 $ · 6 % (nec. 38 %) · t -3.1 · 33 |
| todo a +20 %, stop −30 % | -1.38 $ · 58 % (nec. 87 %) · t -14.7 · 738 | -0.89 $ · 54 % (nec. 83 %) · t -6.8 · 202 | -0.96 $ · 62 % (nec. 85 %) · t -6.7 · 252 | -0.78 $ · 48 % (nec. 78 %) · t -14.9 · 804 | -0.75 $ · 45 % (nec. 77 %) · t -5.1 · 77 | -1.01 $ · 65 % (nec. 88 %) · t -4.6 · 110 | -1.69 $ · 44 % (nec. 85 %) · t -14.2 · 438 | -0.52 $ · 9 % (nec. 60 %) · t -3.2 · 33 |
| todo a +30 %, stop −20 % | -1.63 $ · 45 % (nec. 78 %) · t -15.8 · 738 | -0.92 $ · 40 % (nec. 68 %) · t -6.5 · 202 | -1.01 $ · 50 % (nec. 74 %) · t -6.4 · 252 | -0.81 $ · 29 % (nec. 60 %) · t -16.1 · 804 | -0.71 $ · 29 % (nec. 58 %) · t -5.2 · 77 | -1.13 $ · 53 % (nec. 78 %) · t -4.6 · 110 | -1.66 $ · 37 % (nec. 76 %) · t -13.2 · 438 | -0.55 $ · 6 % (nec. 51 %) · t -3.4 · 33 |
| todo a +50 %, stop −30 % | -2.10 $ · 34 % (nec. 67 %) · t -17.7 · 738 | -1.02 $ · 36 % (nec. 58 %) · t -5.7 · 202 | -1.29 $ · 42 % (nec. 64 %) · t -6.5 · 252 | -0.89 $ · 27 % (nec. 50 %) · t -13.3 · 804 | -0.78 $ · 30 % (nec. 52 %) · t -4.0 · 77 | -1.62 $ · 40 % (nec. 69 %) · t -5.6 · 110 | -1.86 $ · 32 % (nec. 66 %) · t -12.9 · 438 | -0.54 $ · 6 % (nec. 38 %) · t -3.1 · 33 |
| mitad a +30 %, resto a 2x o a 0 % | -2.19 $ · 28 % (nec. 70 %) · t -21.5 · 738 | -1.18 $ · 40 % (nec. 73 %) · t -7.6 · 202 | -1.40 $ · 36 % (nec. 65 %) · t -8.1 · 252 | -0.86 $ · 37 % (nec. 66 %) · t -13.9 · 804 | -0.81 $ · 39 % (nec. 70 %) · t -4.7 · 77 | -1.88 $ · 30 % (nec. 72 %) · t -7.9 · 110 | -1.79 $ · 29 % (nec. 64 %) · t -13.0 · 438 | -0.52 $ · 6 % (nec. 31 %) · t -2.8 · 33 |
| salir a los 30 min (stop −30 %) | -3.88 $ · 5 % (nec. 53 %) · t -40.1 · 738 | -1.64 $ · 14 % (nec. 40 %) · t -6.5 · 202 | -3.34 $ · 6 % (nec. 44 %) · t -15.7 · 252 | -0.76 $ · 17 % (nec. 30 %) · t -5.5 · 804 | -0.60 $ · 27 % (nec. 54 %) · t -3.6 · 77 | -3.49 $ · 6 % (nec. 81 %) · t -16.2 · 110 | -3.56 $ · 6 % (nec. 77 %) · t -34.1 · 438 | -0.50 $ · 0 % · t -3.3 · 33 |
| mitad a 2x, resto trailing 40 % | -3.17 $ · 9 % (nec. 48 %) · t -29.0 · 738 | -1.43 $ · 19 % (nec. 40 %) · t -6.5 · 202 | -2.45 $ · 11 % (nec. 44 %) · t -12.5 · 252 | -0.91 $ · 17 % (nec. 32 %) · t -9.0 · 804 | -1.04 $ · 19 % (nec. 46 %) · t -5.2 · 77 | -3.11 $ · 10 % (nec. 73 %) · t -14.1 · 110 | -2.60 $ · 9 % (nec. 52 %) · t -19.4 · 438 | -0.53 $ · 6 % (nec. 33 %) · t -2.9 · 33 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
