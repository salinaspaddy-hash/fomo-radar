# Prueba en papel del radar

Actualizado: 2026-12-22 21:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1177** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1177 | 11.0 % | 70 % | 12.8 % | -4256.77 $ | -4291.11 $ | -3.646 $ | -49.8 |
| Alertas de explosión | 775 | 8.6 % | 73 % | 11.5 % | -3037.06 $ | -3056.97 $ | -3.944 $ | -49.2 |
| Momentum | 390 | 15.1 % | 66 % | 15.9 % | -1203.47 $ | -1217.69 $ | -3.122 $ | -21.1 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 71 | 19.7 % | 50 % | 21.1 % | -147.12 $ | -153.31 $ | -2.159 $ | -4.5 |
| Sin filtro ENTRAR YA | 1106 | 10.4 % | 73 % | 12.3 % | -4109.65 $ | -4137.80 $ | -3.741 $ | -53.0 |
| Anti-scam (todas) | 441 | 14.7 % | 61 % | 14.1 % | -1184.83 $ | -1212.92 $ | -2.750 $ | -20.2 |
| **Anti-scam desde 17/12 17:00** | 422 | 14.2 % | 62 % | 14.0 % | -1162.64 $ | -1189.86 $ | -2.820 $ | -20.6 |
| Rechazadas por anti-scam | 736 | 8.7 % | 78 % | 12.1 % | -3071.94 $ | -3078.19 $ | -4.182 $ | -53.8 |
| **Anti-scam v2 desde 17/12 18:50** | 295 | 14.2 % | 61 % | 13.2 % | -795.18 $ | -814.47 $ | -2.761 $ | -16.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 822 | 9.6 % | 75 % | 13.0 % | -3297.91 $ | -3310.89 $ | -4.028 $ | -51.6 |

Cierres: liquidez desaparecida (rug): 825, stop -30 %: 261, cierre a las 24h: 46, TP hecho; resto al stop: 45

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
| 20 holders · plan | 524 | 18.5 % | 67 % | -1517.98 $ | -1533.37 $ | -2.926 $ | -20.5 |
| 20 holders + anti-scam v2 · plan | 207 | 16.9 % | 54 % | -475.03 $ | -486.95 $ | -2.352 $ | -10.3 |
| Control sin filtro · plan | 283 | 0.0 % | – | -1146.49 $ | -1162.47 $ | -4.108 $ | -35.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 24 · confluencia 110

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 85 | 16.5 % | 40 % | -101.88 $ | -108.50 $ | -1.276 $ | -3.8 |
| Copia top semanal · espejo | 93 | 23.7 % | 37 % | -59.54 $ | -67.09 $ | -0.721 $ | -2.0 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 91 | 24.2 % | 38 % | -58.50 $ | -65.81 $ | -0.723 $ | -1.9 |
| Copia con 2+ traders vigilados · plan | 1 | 100.0 % | – | +1.56 $ | +1.41 $ | +1.410 $ | – |
| Copia anti-scam v2 · plan | 74 | 13.5 % | 45 % | -108.04 $ | -113.30 $ | -1.531 $ | -5.8 |
| Copia anti-scam v2 · espejo | 82 | 22.0 % | 39 % | -64.00 $ | -70.21 $ | -0.856 $ | -2.6 |
| Confluencia anti-scam v2 · plan | 1348 | 14.9 % | 32 % | -1880.02 $ | -1985.51 $ | -1.473 $ | -12.5 |
| Confluencia (3+ top) · plan | 1568 | 14.2 % | 33 % | -2310.90 $ | -2433.01 $ | -1.552 $ | -14.4 |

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
| plan actual (−30 %, mitad a 2x) | -3.44 $ · 6 % (nec. 66 %) · t -36.4 · 666 | -1.72 $ · 19 % (nec. 56 %) · t -7.9 · 170 | -2.73 $ · 8 % (nec. 54 %) · t -14.4 · 222 | -1.01 $ · 17 % (nec. 35 %) · t -8.8 · 669 | -1.16 $ · 19 % (nec. 49 %) · t -4.0 · 43 | -3.11 $ · 10 % (nec. 70 %) · t -12.6 · 96 | -2.83 $ · 8 % (nec. 72 %) · t -23.2 · 383 | -0.56 $ · 6 % (nec. 39 %) · t -3.0 · 31 |
| todo a +20 %, stop −30 % | -1.37 $ · 59 % (nec. 87 %) · t -13.8 · 666 | -0.82 $ · 56 % (nec. 82 %) · t -5.8 · 170 | -0.91 $ · 63 % (nec. 85 %) · t -6.1 · 222 | -0.81 $ · 47 % (nec. 78 %) · t -13.8 · 669 | -0.83 $ · 44 % (nec. 77 %) · t -3.9 · 43 | -1.00 $ · 65 % (nec. 88 %) · t -4.3 · 96 | -1.66 $ · 46 % (nec. 85 %) · t -12.9 · 383 | -0.53 $ · 10 % (nec. 61 %) · t -3.1 · 31 |
| todo a +30 %, stop −20 % | -1.64 $ · 45 % (nec. 78 %) · t -15.1 · 666 | -0.89 $ · 41 % (nec. 68 %) · t -5.8 · 170 | -0.98 $ · 50 % (nec. 74 %) · t -5.9 · 222 | -0.83 $ · 29 % (nec. 61 %) · t -14.7 · 669 | -0.71 $ · 30 % (nec. 59 %) · t -3.6 · 43 | -1.11 $ · 53 % (nec. 78 %) · t -4.2 · 96 | -1.65 $ · 39 % (nec. 76 %) · t -12.1 · 383 | -0.56 $ · 6 % (nec. 52 %) · t -3.3 · 31 |
| todo a +50 %, stop −30 % | -2.09 $ · 35 % (nec. 68 %) · t -16.6 · 666 | -0.97 $ · 36 % (nec. 57 %) · t -5.0 · 170 | -1.24 $ · 43 % (nec. 64 %) · t -5.9 · 222 | -0.92 $ · 27 % (nec. 51 %) · t -12.4 · 669 | -0.74 $ · 33 % (nec. 54 %) · t -2.7 · 43 | -1.65 $ · 40 % (nec. 69 %) · t -5.3 · 96 | -1.88 $ · 33 % (nec. 66 %) · t -12.1 · 383 | -0.55 $ · 6 % (nec. 38 %) · t -2.9 · 31 |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 28 % (nec. 71 %) · t -20.6 · 666 | -1.13 $ · 41 % (nec. 73 %) · t -6.7 · 170 | -1.40 $ · 36 % (nec. 66 %) · t -7.6 · 222 | -0.90 $ · 37 % (nec. 67 %) · t -13.1 · 669 | -0.85 $ · 42 % (nec. 75 %) · t -3.7 · 43 | -1.95 $ · 29 % (nec. 74 %) · t -7.9 · 96 | -1.78 $ · 30 % (nec. 64 %) · t -12.0 · 383 | -0.53 $ · 6 % (nec. 32 %) · t -2.7 · 31 |
| salir a los 30 min (stop −30 %) | -3.90 $ · 5 % (nec. 53 %) · t -37.5 · 666 | -1.48 $ · 16 % (nec. 39 %) · t -5.0 · 170 | -3.37 $ · 6 % (nec. 43 %) · t -14.5 · 222 | -0.74 $ · 18 % (nec. 31 %) · t -4.6 · 669 | -0.55 $ · 30 % (nec. 61 %) · t -2.7 · 43 | -3.43 $ · 6 % (nec. 82 %) · t -14.8 · 96 | -3.68 $ · 5 % (nec. 80 %) · t -34.0 · 383 | -0.52 $ · 0 % · t -3.3 · 31 |
| mitad a 2x, resto trailing 40 % | -3.18 $ · 9 % (nec. 48 %) · t -27.2 · 666 | -1.31 $ · 20 % (nec. 40 %) · t -5.3 · 170 | -2.45 $ · 11 % (nec. 43 %) · t -11.6 · 222 | -0.91 $ · 17 % (nec. 32 %) · t -7.9 · 669 | -1.11 $ · 19 % (nec. 46 %) · t -3.9 · 43 | -3.15 $ · 10 % (nec. 76 %) · t -13.5 · 96 | -2.68 $ · 9 % (nec. 54 %) · t -19.0 · 383 | -0.54 $ · 6 % (nec. 34 %) · t -2.7 · 31 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
