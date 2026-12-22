# Prueba en papel del radar

Actualizado: 2026-12-22 04:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1055** · abiertas: **18**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1055 | 10.7 % | 70 % | 12.4 % | -3843.56 $ | -3874.91 $ | -3.673 $ | -47.7 |
| Alertas de explosión | 698 | 8.5 % | 74 % | 10.9 % | -2768.22 $ | -2785.95 $ | -3.991 $ | -48.5 |
| Momentum | 346 | 15.0 % | 65 % | 15.9 % | -1057.89 $ | -1071.30 $ | -3.096 $ | -19.4 |
| Smart money | 11 | 18.2 % | 76 % | 0.0 % | -17.45 $ | -17.66 $ | -1.605 $ | -3.2 |
| Filtro ENTRAR YA | 64 | 15.6 % | 48 % | 17.2 % | -149.83 $ | -155.08 $ | -2.423 $ | -4.8 |
| Sin filtro ENTRAR YA | 991 | 10.4 % | 73 % | 12.1 % | -3693.73 $ | -3719.83 $ | -3.754 $ | -50.4 |
| Anti-scam (todas) | 404 | 14.1 % | 62 % | 13.4 % | -1117.82 $ | -1143.46 $ | -2.830 $ | -19.9 |
| **Anti-scam desde 17/12 17:00** | 385 | 13.5 % | 62 % | 13.2 % | -1095.62 $ | -1120.39 $ | -2.910 $ | -20.4 |
| Rechazadas por anti-scam | 651 | 8.6 % | 78 % | 11.8 % | -2725.73 $ | -2731.45 $ | -4.196 $ | -51.1 |
| **Anti-scam v2 desde 17/12 18:50** | 270 | 13.7 % | 61 % | 12.6 % | -749.61 $ | -767.38 $ | -2.842 $ | -16.0 |
| Rechazadas por v2 (desde 17/12 18:50) | 725 | 9.4 % | 76 % | 12.7 % | -2930.27 $ | -2941.77 $ | -4.058 $ | -49.7 |

Cierres: liquidez desaparecida (rug): 737, stop -30 %: 239, cierre a las 24h: 40, TP hecho; resto al stop: 39

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 115 | 14.8 % | 72 % | -365.80 $ | -374.20 $ | -3.254 $ | -13.6 |
| Azar + anti-scam v1 · plan | 99 | 17.2 % | 71 % | -289.23 $ | -297.14 $ | -3.001 $ | -11.3 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 419 | 19.3 % | 67 % | -1225.07 $ | -1237.07 $ | -2.952 $ | -18.1 |
| 20 holders + anti-scam v2 · plan | 163 | 19.6 % | 58 % | -377.79 $ | -387.21 $ | -2.376 $ | -9.2 |
| Control sin filtro · plan | 220 | 0.0 % | – | -910.49 $ | -922.62 $ | -4.194 $ | -32.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 37 · confluencia 100

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 60 | 15.0 % | 50 % | -86.51 $ | -90.76 $ | -1.513 $ | -5.0 |
| Copia top semanal · espejo | 70 | 22.9 % | 39 % | -47.45 $ | -52.43 $ | -0.749 $ | -1.9 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 68 | 23.5 % | 39 % | -46.40 $ | -51.14 $ | -0.752 $ | -1.8 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 52 | 11.5 % | 41 % | -78.56 $ | -82.02 $ | -1.577 $ | -4.7 |
| Copia anti-scam v2 · espejo | 62 | 19.4 % | 45 % | -59.55 $ | -63.48 $ | -1.024 $ | -3.3 |
| Confluencia anti-scam v2 · plan | 1149 | 14.6 % | 31 % | -1543.34 $ | -1634.02 $ | -1.422 $ | -10.6 |
| Confluencia (3+ top) · plan | 1344 | 13.9 % | 31 % | -1942.46 $ | -2047.50 $ | -1.523 $ | -12.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.47 $ · 6 % (nec. 66 %) · t -33.7 · 569 | -1.77 $ · 20 % (nec. 57 %) · t -7.1 · 141 | -2.73 $ · 8 % (nec. 53 %) · t -12.7 · 190 | -1.02 $ · 16 % (nec. 34 %) · t -7.4 · 533 | -1.03 $ · 21 % (nec. 46 %) · t -2.5 · 28 | -3.36 $ · 8 % (nec. 79 %) · t -13.9 · 79 | -2.90 $ · 8 % (nec. 71 %) · t -20.9 · 302 | -0.58 $ · 9 % (nec. 42 %) · t -2.3 · 23 |
| todo a +20 %, stop −30 % | -1.36 $ · 59 % (nec. 87 %) · t -12.6 · 569 | -0.86 $ · 57 % (nec. 83 %) · t -5.4 · 141 | -0.89 $ · 64 % (nec. 85 %) · t -5.4 · 190 | -0.85 $ · 47 % (nec. 79 %) · t -12.6 · 533 | -0.78 $ · 46 % (nec. 77 %) · t -2.8 · 28 | -1.10 $ · 63 % (nec. 88 %) · t -4.1 · 79 | -1.70 $ · 47 % (nec. 86 %) · t -11.5 · 302 | -0.64 $ · 9 % (nec. 68 %) · t -2.8 · 23 |
| todo a +30 %, stop −20 % | -1.64 $ · 46 % (nec. 78 %) · t -13.9 · 569 | -0.99 $ · 40 % (nec. 69 %) · t -5.6 · 141 | -1.00 $ · 52 % (nec. 75 %) · t -5.4 · 190 | -0.87 $ · 29 % (nec. 61 %) · t -13.3 · 533 | -0.60 $ · 36 % (nec. 59 %) · t -2.2 · 28 | -1.28 $ · 51 % (nec. 79 %) · t -4.3 · 79 | -1.67 $ · 40 % (nec. 77 %) · t -10.8 · 302 | -0.60 $ · 9 % (nec. 55 %) · t -2.6 · 23 |
| todo a +50 %, stop −30 % | -2.11 $ · 35 % (nec. 68 %) · t -15.5 · 569 | -1.05 $ · 36 % (nec. 58 %) · t -4.8 · 141 | -1.26 $ · 43 % (nec. 65 %) · t -5.5 · 190 | -1.00 $ · 26 % (nec. 51 %) · t -11.9 · 533 | -0.72 $ · 36 % (nec. 57 %) · t -2.0 · 28 | -1.92 $ · 35 % (nec. 69 %) · t -5.6 · 79 | -1.90 $ · 34 % (nec. 67 %) · t -10.6 · 302 | -0.58 $ · 9 % (nec. 41 %) · t -2.3 · 23 |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 27 % (nec. 70 %) · t -19.0 · 569 | -1.16 $ · 41 % (nec. 73 %) · t -6.0 · 141 | -1.37 $ · 37 % (nec. 66 %) · t -6.8 · 190 | -0.96 $ · 36 % (nec. 67 %) · t -12.3 · 533 | -0.84 $ · 46 % (nec. 81 %) · t -3.0 · 28 | -2.11 $ · 27 % (nec. 73 %) · t -7.6 · 79 | -1.81 $ · 31 % (nec. 65 %) · t -10.6 · 302 | -0.55 $ · 9 % (nec. 34 %) · t -2.1 · 23 |
| salir a los 30 min (stop −30 %) | -3.99 $ · 5 % (nec. 51 %) · t -35.6 · 569 | -1.66 $ · 15 % (nec. 38 %) · t -4.9 · 141 | -3.42 $ · 7 % (nec. 42 %) · t -12.9 · 190 | -0.77 $ · 17 % (nec. 30 %) · t -4.0 · 533 | -0.63 $ · 25 % (nec. 62 %) · t -2.6 · 28 | -3.68 $ · 4 % (nec. 86 %) · t -15.4 · 79 | -3.78 $ · 5 % (nec. 80 %) · t -31.4 · 302 | -0.55 $ · 0 % · t -2.6 · 23 |
| mitad a 2x, resto trailing 40 % | -3.20 $ · 9 % (nec. 48 %) · t -24.8 · 569 | -1.34 $ · 21 % (nec. 40 %) · t -4.8 · 141 | -2.43 $ · 12 % (nec. 42 %) · t -10.2 · 190 | -0.96 $ · 16 % (nec. 32 %) · t -7.2 · 533 | -1.16 $ · 21 % (nec. 53 %) · t -3.4 · 28 | -3.36 $ · 8 % (nec. 79 %) · t -13.9 · 79 | -2.75 $ · 9 % (nec. 55 %) · t -17.2 · 302 | -0.56 $ · 9 % (nec. 36 %) · t -2.1 · 23 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
