# Prueba en papel del radar

Actualizado: 2026-12-23 05:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1245** · abiertas: **23**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1245 | 10.8 % | 71 % | 12.9 % | -4491.41 $ | -4528.63 $ | -3.637 $ | -51.5 |
| Alertas de explosión | 815 | 8.7 % | 73 % | 11.5 % | -3167.37 $ | -3189.51 $ | -3.914 $ | -50.2 |
| Momentum | 418 | 14.6 % | 67 % | 15.8 % | -1307.80 $ | -1322.67 $ | -3.164 $ | -22.5 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 79 | 17.7 % | 49 % | 19.0 % | -165.77 $ | -172.74 $ | -2.187 $ | -5.0 |
| Sin filtro ENTRAR YA | 1166 | 10.4 % | 73 % | 12.4 % | -4325.64 $ | -4355.89 $ | -3.736 $ | -54.5 |
| Anti-scam (todas) | 474 | 13.9 % | 61 % | 13.5 % | -1283.30 $ | -1313.67 $ | -2.771 $ | -21.6 |
| **Anti-scam desde 17/12 17:00** | 455 | 13.4 % | 61 % | 13.4 % | -1261.10 $ | -1290.60 $ | -2.836 $ | -22.0 |
| Rechazadas por anti-scam | 771 | 8.9 % | 79 % | 12.5 % | -3208.11 $ | -3214.96 $ | -4.170 $ | -54.7 |
| **Anti-scam v2 desde 17/12 18:50** | 318 | 13.5 % | 60 % | 12.9 % | -851.21 $ | -872.10 $ | -2.742 $ | -17.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 867 | 9.7 % | 76 % | 13.1 % | -3476.52 $ | -3490.77 $ | -4.026 $ | -53.2 |

Cierres: liquidez desaparecida (rug): 863, stop -30 %: 285, TP hecho; resto al stop: 49, cierre a las 24h: 48

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 143 | 15.4 % | 69 % | -431.55 $ | -442.15 $ | -3.092 $ | -13.7 |
| Azar + anti-scam v1 · plan | 126 | 17.5 % | 68 % | -349.89 $ | -359.98 $ | -2.857 $ | -11.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 557 | 18.0 % | 67 % | -1609.91 $ | -1626.58 $ | -2.920 $ | -21.3 |
| 20 holders + anti-scam v2 · plan | 224 | 16.1 % | 53 % | -512.15 $ | -525.03 $ | -2.344 $ | -10.8 |
| Control sin filtro · plan | 317 | 0.3 % | 97 % | -1295.81 $ | -1313.73 $ | -4.144 $ | -38.4 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 7 · confluencia 110

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 98 | 22.4 % | 37 % | -74.44 $ | -82.00 $ | -0.837 $ | -2.5 |
| Copia top semanal · espejo | 101 | 21.8 % | 37 % | -76.49 $ | -84.54 $ | -0.837 $ | -2.5 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 99 | 22.2 % | 38 % | -75.45 $ | -83.25 $ | -0.841 $ | -2.4 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 86 | 20.9 % | 39 % | -77.90 $ | -84.01 $ | -0.977 $ | -3.3 |
| Copia anti-scam v2 · espejo | 90 | 20.0 % | 39 % | -80.95 $ | -87.65 $ | -0.974 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 1475 | 15.5 % | 33 % | -2009.25 $ | -2122.23 $ | -1.439 $ | -12.9 |
| Confluencia (3+ top) · plan | 1730 | 14.8 % | 33 % | -2512.10 $ | -2643.17 $ | -1.528 $ | -15.0 |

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
| plan actual (−30 %, mitad a 2x) | -3.41 $ · 6 % (nec. 66 %) · t -37.8 · 718 | -1.80 $ · 18 % (nec. 57 %) · t -9.3 · 196 | -2.74 $ · 8 % (nec. 56 %) · t -15.4 · 248 | -1.00 $ · 17 % (nec. 35 %) · t -9.5 · 764 | -1.06 $ · 20 % (nec. 47 %) · t -4.6 · 71 | -3.05 $ · 10 % (nec. 70 %) · t -13.0 · 106 | -2.76 $ · 8 % (nec. 70 %) · t -23.5 · 417 | -0.55 $ · 6 % (nec. 39 %) · t -3.0 · 32 |
| todo a +20 %, stop −30 % | -1.35 $ · 58 % (nec. 87 %) · t -14.2 · 718 | -0.86 $ · 55 % (nec. 82 %) · t -6.6 · 196 | -0.95 $ · 62 % (nec. 85 %) · t -6.6 · 248 | -0.79 $ · 48 % (nec. 78 %) · t -14.7 · 764 | -0.74 $ · 46 % (nec. 77 %) · t -4.8 · 71 | -1.01 $ · 64 % (nec. 88 %) · t -4.5 · 106 | -1.67 $ · 44 % (nec. 85 %) · t -13.6 · 417 | -0.52 $ · 9 % (nec. 60 %) · t -3.1 · 32 |
| todo a +30 %, stop −20 % | -1.61 $ · 45 % (nec. 78 %) · t -15.4 · 718 | -0.92 $ · 40 % (nec. 68 %) · t -6.4 · 196 | -1.00 $ · 50 % (nec. 74 %) · t -6.3 · 248 | -0.82 $ · 29 % (nec. 61 %) · t -15.7 · 764 | -0.73 $ · 28 % (nec. 59 %) · t -5.1 · 71 | -1.13 $ · 53 % (nec. 78 %) · t -4.5 · 106 | -1.65 $ · 37 % (nec. 75 %) · t -12.8 · 417 | -0.55 $ · 6 % (nec. 52 %) · t -3.3 · 32 |
| todo a +50 %, stop −30 % | -2.10 $ · 34 % (nec. 67 %) · t -17.5 · 718 | -1.02 $ · 35 % (nec. 57 %) · t -5.7 · 196 | -1.29 $ · 42 % (nec. 64 %) · t -6.5 · 248 | -0.90 $ · 27 % (nec. 51 %) · t -13.0 · 764 | -0.76 $ · 31 % (nec. 53 %) · t -3.7 · 71 | -1.58 $ · 41 % (nec. 69 %) · t -5.3 · 106 | -1.85 $ · 32 % (nec. 66 %) · t -12.5 · 417 | -0.54 $ · 6 % (nec. 38 %) · t -3.0 · 32 |
| mitad a +30 %, resto a 2x o a 0 % | -2.17 $ · 28 % (nec. 70 %) · t -21.2 · 718 | -1.17 $ · 40 % (nec. 73 %) · t -7.5 · 196 | -1.41 $ · 36 % (nec. 65 %) · t -8.1 · 248 | -0.87 $ · 38 % (nec. 67 %) · t -13.7 · 764 | -0.81 $ · 39 % (nec. 70 %) · t -4.5 · 71 | -1.87 $ · 30 % (nec. 71 %) · t -7.6 · 106 | -1.76 $ · 29 % (nec. 63 %) · t -12.4 · 417 | -0.52 $ · 6 % (nec. 32 %) · t -2.7 · 32 |
| salir a los 30 min (stop −30 %) | -3.87 $ · 5 % (nec. 53 %) · t -39.1 · 718 | -1.62 $ · 15 % (nec. 40 %) · t -6.2 · 196 | -3.36 $ · 6 % (nec. 44 %) · t -15.6 · 248 | -0.74 $ · 18 % (nec. 30 %) · t -5.1 · 764 | -0.57 $ · 28 % (nec. 54 %) · t -3.3 · 71 | -3.47 $ · 7 % (nec. 81 %) · t -15.8 · 106 | -3.57 $ · 5 % (nec. 76 %) · t -33.6 · 417 | -0.52 $ · 0 % · t -3.3 · 32 |
| mitad a 2x, resto trailing 40 % | -3.16 $ · 9 % (nec. 48 %) · t -28.4 · 718 | -1.41 $ · 19 % (nec. 40 %) · t -6.3 · 196 | -2.47 $ · 11 % (nec. 44 %) · t -12.5 · 248 | -0.91 $ · 17 % (nec. 32 %) · t -8.7 · 764 | -1.04 $ · 20 % (nec. 46 %) · t -4.9 · 71 | -3.07 $ · 10 % (nec. 73 %) · t -13.6 · 106 | -2.61 $ · 9 % (nec. 53 %) · t -19.4 · 417 | -0.53 $ · 6 % (nec. 33 %) · t -2.8 · 32 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
