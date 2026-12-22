# Prueba en papel del radar

Actualizado: 2026-12-22 21:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1181** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1181 | 10.9 % | 70 % | 12.8 % | -4272.99 $ | -4307.51 $ | -3.647 $ | -50.0 |
| Alertas de explosión | 778 | 8.6 % | 73 % | 11.4 % | -3048.18 $ | -3068.27 $ | -3.944 $ | -49.4 |
| Momentum | 391 | 15.1 % | 66 % | 15.9 % | -1208.57 $ | -1222.79 $ | -3.127 $ | -21.2 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 71 | 19.7 % | 50 % | 21.1 % | -147.12 $ | -153.31 $ | -2.159 $ | -4.5 |
| Sin filtro ENTRAR YA | 1110 | 10.4 % | 73 % | 12.3 % | -4125.86 $ | -4154.20 $ | -3.743 $ | -53.2 |
| Anti-scam (todas) | 443 | 14.7 % | 61 % | 14.0 % | -1190.85 $ | -1219.12 $ | -2.752 $ | -20.3 |
| **Anti-scam desde 17/12 17:00** | 424 | 14.2 % | 62 % | 13.9 % | -1168.65 $ | -1196.05 $ | -2.821 $ | -20.7 |
| Rechazadas por anti-scam | 738 | 8.7 % | 78 % | 12.1 % | -3082.14 $ | -3088.39 $ | -4.185 $ | -54.0 |
| **Anti-scam v2 desde 17/12 18:50** | 295 | 14.2 % | 61 % | 13.2 % | -795.18 $ | -814.47 $ | -2.761 $ | -16.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 826 | 9.6 % | 75 % | 13.0 % | -3314.13 $ | -3327.29 $ | -4.028 $ | -51.9 |

Cierres: liquidez desaparecida (rug): 827, stop -30 %: 263, cierre a las 24h: 46, TP hecho; resto al stop: 45

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 131 | 16.0 % | 70 % | -399.02 $ | -408.72 $ | -3.120 $ | -13.2 |
| Azar + anti-scam v1 · plan | 115 | 18.3 % | 69 % | -322.45 $ | -331.66 $ | -2.884 $ | -11.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 526 | 18.4 % | 67 % | -1518.39 $ | -1533.91 $ | -2.916 $ | -20.4 |
| 20 holders + anti-scam v2 · plan | 209 | 16.7 % | 54 % | -475.44 $ | -487.48 $ | -2.332 $ | -10.2 |
| Control sin filtro · plan | 284 | 0.0 % | – | -1151.59 $ | -1167.63 $ | -4.111 $ | -35.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 22 · confluencia 114

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 87 | 17.2 % | 38 % | -98.30 $ | -105.01 $ | -1.207 $ | -3.5 |
| Copia top semanal · espejo | 94 | 23.4 % | 37 % | -62.66 $ | -70.30 $ | -0.748 $ | -2.1 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 92 | 23.9 % | 38 % | -61.61 $ | -69.01 $ | -0.750 $ | -2.0 |
| Copia con 2+ traders vigilados · plan | 1 | 100.0 % | – | +1.56 $ | +1.41 $ | +1.410 $ | – |
| Copia anti-scam v2 · plan | 75 | 14.7 % | 42 % | -101.75 $ | -107.02 $ | -1.427 $ | -5.1 |
| Copia anti-scam v2 · espejo | 83 | 21.7 % | 39 % | -67.11 $ | -73.41 $ | -0.885 $ | -2.7 |
| Confluencia anti-scam v2 · plan | 1355 | 15.0 % | 32 % | -1885.95 $ | -1991.53 $ | -1.470 $ | -12.5 |
| Confluencia (3+ top) · plan | 1577 | 14.3 % | 33 % | -2323.83 $ | -2446.13 $ | -1.551 $ | -14.4 |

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
| plan actual (−30 %, mitad a 2x) | -3.43 $ · 6 % (nec. 66 %) · t -36.5 · 669 | -1.73 $ · 19 % (nec. 56 %) · t -8.0 · 172 | -2.73 $ · 8 % (nec. 54 %) · t -14.4 · 222 | -1.01 $ · 17 % (nec. 35 %) · t -8.9 · 674 | -1.14 $ · 20 % (nec. 50 %) · t -4.1 · 45 | -3.11 $ · 10 % (nec. 70 %) · t -12.6 · 96 | -2.81 $ · 8 % (nec. 72 %) · t -23.1 · 385 | -0.56 $ · 6 % (nec. 39 %) · t -3.0 · 31 |
| todo a +20 %, stop −30 % | -1.37 $ · 58 % (nec. 87 %) · t -13.8 · 669 | -0.83 $ · 56 % (nec. 82 %) · t -6.0 · 172 | -0.91 $ · 63 % (nec. 85 %) · t -6.1 · 222 | -0.81 $ · 47 % (nec. 78 %) · t -13.9 · 674 | -0.77 $ · 47 % (nec. 77 %) · t -3.8 · 45 | -1.00 $ · 65 % (nec. 88 %) · t -4.3 · 96 | -1.66 $ · 46 % (nec. 85 %) · t -12.9 · 385 | -0.53 $ · 10 % (nec. 61 %) · t -3.1 · 31 |
| todo a +30 %, stop −20 % | -1.65 $ · 45 % (nec. 78 %) · t -15.2 · 669 | -0.90 $ · 40 % (nec. 68 %) · t -5.9 · 172 | -0.98 $ · 50 % (nec. 74 %) · t -5.9 · 222 | -0.83 $ · 29 % (nec. 61 %) · t -14.7 · 674 | -0.74 $ · 29 % (nec. 59 %) · t -3.9 · 45 | -1.11 $ · 53 % (nec. 78 %) · t -4.2 · 96 | -1.64 $ · 38 % (nec. 76 %) · t -12.1 · 385 | -0.56 $ · 6 % (nec. 52 %) · t -3.3 · 31 |
| todo a +50 %, stop −30 % | -2.09 $ · 35 % (nec. 68 %) · t -16.7 · 669 | -0.98 $ · 36 % (nec. 57 %) · t -5.1 · 172 | -1.24 $ · 43 % (nec. 64 %) · t -5.9 · 222 | -0.92 $ · 27 % (nec. 51 %) · t -12.3 · 674 | -0.73 $ · 33 % (nec. 55 %) · t -2.8 · 45 | -1.65 $ · 40 % (nec. 69 %) · t -5.3 · 96 | -1.87 $ · 32 % (nec. 66 %) · t -12.1 · 385 | -0.55 $ · 6 % (nec. 38 %) · t -2.9 · 31 |
| mitad a +30 %, resto a 2x o a 0 % | -2.21 $ · 28 % (nec. 71 %) · t -20.7 · 669 | -1.14 $ · 41 % (nec. 73 %) · t -6.9 · 172 | -1.40 $ · 36 % (nec. 66 %) · t -7.6 · 222 | -0.89 $ · 37 % (nec. 67 %) · t -13.0 · 674 | -0.84 $ · 42 % (nec. 75 %) · t -3.7 · 45 | -1.95 $ · 29 % (nec. 74 %) · t -7.9 · 96 | -1.77 $ · 30 % (nec. 64 %) · t -12.0 · 385 | -0.53 $ · 6 % (nec. 32 %) · t -2.7 · 31 |
| salir a los 30 min (stop −30 %) | -3.90 $ · 5 % (nec. 53 %) · t -37.6 · 669 | -1.48 $ · 16 % (nec. 39 %) · t -5.1 · 172 | -3.37 $ · 6 % (nec. 43 %) · t -14.5 · 222 | -0.74 $ · 18 % (nec. 31 %) · t -4.7 · 674 | -0.55 $ · 31 % (nec. 61 %) · t -2.8 · 45 | -3.43 $ · 6 % (nec. 82 %) · t -14.8 · 96 | -3.66 $ · 5 % (nec. 80 %) · t -33.8 · 385 | -0.52 $ · 0 % · t -3.3 · 31 |
| mitad a 2x, resto trailing 40 % | -3.18 $ · 9 % (nec. 48 %) · t -27.3 · 669 | -1.32 $ · 20 % (nec. 39 %) · t -5.4 · 172 | -2.45 $ · 11 % (nec. 43 %) · t -11.6 · 222 | -0.91 $ · 17 % (nec. 32 %) · t -7.9 · 674 | -1.09 $ · 20 % (nec. 47 %) · t -3.9 · 45 | -3.15 $ · 10 % (nec. 76 %) · t -13.5 · 96 | -2.66 $ · 9 % (nec. 54 %) · t -19.0 · 385 | -0.54 $ · 6 % (nec. 34 %) · t -2.7 · 31 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
