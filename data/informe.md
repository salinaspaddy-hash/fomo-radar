# Prueba en papel del radar

Actualizado: 2026-12-19 22:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **540** · abiertas: **18**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 540 | 8.3 % | 72 % | 8.7 % | -2033.68 $ | -2050.17 $ | -3.797 $ | -39.5 |
| Alertas de explosión | 358 | 7.3 % | 74 % | 8.4 % | -1444.77 $ | -1453.57 $ | -4.060 $ | -37.1 |
| Momentum | 173 | 9.8 % | 66 % | 9.8 % | -576.96 $ | -584.44 $ | -3.378 $ | -18.0 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 505 | 8.3 % | 71 % | 8.7 % | -1927.77 $ | -1941.62 $ | -3.845 $ | -38.5 |
| Anti-scam (todas) | 245 | 11.8 % | 65 % | 11.0 % | -719.90 $ | -734.07 $ | -2.996 $ | -19.0 |
| **Anti-scam desde 17/12 17:00** | 226 | 10.6 % | 68 % | 10.6 % | -697.70 $ | -711.00 $ | -3.146 $ | -20.4 |
| Rechazadas por anti-scam | 295 | 5.4 % | 80 % | 6.8 % | -1313.78 $ | -1316.11 $ | -4.461 $ | -43.4 |
| **Anti-scam v2 desde 17/12 18:50** | 145 | 11.0 % | 70 % | 9.7 % | -455.00 $ | -463.93 $ | -3.200 $ | -17.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 335 | 6.3 % | 74 % | 8.4 % | -1415.00 $ | -1420.49 $ | -4.240 $ | -39.0 |

Cierres: liquidez desaparecida (rug): 351, stop -30 %: 149, cierre a las 24h: 23, TP hecho; resto al stop: 17

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), MISANTHROPIC (+4.52 $, momentum), LAURA (+4.44 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 44 | 20.5 % | 68 % | -114.54 $ | -118.20 $ | -2.686 $ | -6.3 |
| Azar + anti-scam v1 · plan | 38 | 23.7 % | 66 % | -83.94 $ | -87.35 $ | -2.299 $ | -5.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 142 | 21.1 % | 68 % | -419.65 $ | -423.11 $ | -2.980 $ | -9.0 |
| 20 holders + anti-scam v2 · plan | 52 | 15.4 % | 59 % | -150.12 $ | -153.11 $ | -2.944 $ | -6.2 |
| Control sin filtro · plan | 20 | 0.0 % | – | -68.60 $ | -69.78 $ | -3.489 $ | -6.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 12 · confluencia 102

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 16 | 6.2 % | 85 % | -27.31 $ | -28.33 $ | -1.771 $ | -4.6 |
| Copia top semanal · espejo | 15 | 26.7 % | 63 % | -14.00 $ | -14.73 $ | -0.982 $ | -1.9 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 13 | 30.8 % | 66 % | -12.95 $ | -13.45 $ | -1.034 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 14 | 7.1 % | 86 % | -26.46 $ | -27.37 $ | -1.955 $ | -4.8 |
| Copia anti-scam v2 · espejo | 13 | 30.8 % | 66 % | -13.15 $ | -13.77 $ | -1.059 $ | -1.8 |
| Confluencia anti-scam v2 · plan | 552 | 12.1 % | 33 % | -910.76 $ | -954.36 $ | -1.729 $ | -9.8 |
| Confluencia (3+ top) · plan | 644 | 12.1 % | 32 % | -1072.08 $ | -1122.55 $ | -1.743 $ | -10.2 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.05 $ · 9 % (nec. 70 %) · t -22.9 · 294 | -2.06 $ · 14 % (nec. 62 %) · t -12.0 · 165 | -2.49 $ · 10 % (nec. 58 %) · t -9.3 · 80 | -1.13 $ · 15 % (nec. 38 %) · t -9.6 · 362 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.89 $ · 38 % (nec. 57 %) · t -1.4 · 21 | -1.29 $ · 18 % (nec. 41 %) · t -2.0 · 28 | -0.76 $ · 0 % · t -2.3 · 5 |
| todo a +20 %, stop −30 % | -1.11 $ · 61 % (nec. 86 %) · t -8.1 · 294 | -0.52 $ · 66 % (nec. 82 %) · t -3.8 · 165 | -0.83 $ · 60 % (nec. 84 %) · t -3.7 · 80 | -0.80 $ · 44 % (nec. 77 %) · t -10.8 · 362 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.36 $ · 76 % (nec. 86 %) · t -0.9 · 21 | -1.18 $ · 57 % (nec. 86 %) · t -2.5 · 28 | -0.76 $ · 0 % · t -2.3 · 5 |
| todo a +30 %, stop −20 % | -1.48 $ · 41 % (nec. 75 %) · t -9.8 · 294 | -0.70 $ · 45 % (nec. 67 %) · t -4.7 · 165 | -1.09 $ · 39 % (nec. 70 %) · t -4.5 · 80 | -0.71 $ · 31 % (nec. 59 %) · t -10.1 · 362 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.17 $ · 67 % (nec. 72 %) · t -0.4 · 21 | -1.38 $ · 36 % (nec. 73 %) · t -3.0 · 28 | -0.67 $ · 0 % · t -2.6 · 5 |
| todo a +50 %, stop −30 % | -2.00 $ · 30 % (nec. 65 %) · t -11.7 · 294 | -1.09 $ · 35 % (nec. 58 %) · t -5.5 · 165 | -1.68 $ · 28 % (nec. 62 %) · t -5.7 · 80 | -0.83 $ · 27 % (nec. 49 %) · t -8.6 · 362 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.14 $ · 57 % (nec. 60 %) · t -0.3 · 21 | -0.72 $ · 50 % (nec. 64 %) · t -1.3 · 28 | -0.76 $ · 0 % · t -2.3 · 5 |
| mitad a +30 %, resto a 2x o a 0 % | -1.98 $ · 31 % (nec. 77 %) · t -13.6 · 294 | -0.97 $ · 47 % (nec. 75 %) · t -5.8 · 165 | -1.63 $ · 32 % (nec. 78 %) · t -6.6 · 80 | -0.90 $ · 36 % (nec. 70 %) · t -10.8 · 362 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.25 $ · 57 % (nec. 63 %) · t -0.5 · 21 | -0.61 $ · 50 % (nec. 62 %) · t -1.0 · 28 | -0.76 $ · 0 % · t -2.3 · 5 |
| salir a los 30 min (stop −30 %) | -3.16 $ · 9 % (nec. 70 %) · t -22.2 · 294 | -2.09 $ · 14 % (nec. 60 %) · t -10.7 · 165 | -2.48 $ · 8 % (nec. 52 %) · t -8.8 · 80 | -0.65 $ · 14 % (nec. 23 %) · t -2.0 · 362 | -0.10 $ · 0 % · t – · 2 | -1.72 $ · 14 % (nec. 87 %) · t -3.4 · 21 | -2.49 $ · 14 % (nec. 44 %) · t -2.8 · 28 | -0.76 $ · 0 % · t -2.5 · 5 |
| mitad a 2x, resto trailing 40 % | -2.83 $ · 12 % (nec. 54 %) · t -17.5 · 294 | -1.72 $ · 17 % (nec. 45 %) · t -7.9 · 165 | -2.39 $ · 11 % (nec. 52 %) · t -8.4 · 80 | -1.06 $ · 15 % (nec. 34 %) · t -9.3 · 362 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.75 $ · 38 % (nec. 53 %) · t -1.1 · 21 | -1.49 $ · 18 % (nec. 51 %) · t -2.8 · 28 | -0.76 $ · 0 % · t -2.3 · 5 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.35 $ · 1 % (nec. 79 %) · t -29.7 · 132 | -3.53 $ · 0 % · t -6.2 · 11 | -3.81 $ · 0 % · t -12.3 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.15 $ · 0 % · t -723.9 · 14 | -3.55 $ · 1 % (nec. 74 %) · t -13.6 · 78 | – |
| todo a +20 %, stop −30 % | -1.50 $ · 61 % (nec. 88 %) · t -6.3 · 132 | -2.19 $ · 36 % (nec. 88 %) · t -2.9 · 11 | -1.43 $ · 59 % (nec. 87 %) · t -3.5 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -1.08 $ · 71 % (nec. 90 %) · t -1.5 · 14 | -2.38 $ · 47 % (nec. 89 %) · t -7.2 · 78 | – |
| todo a +30 %, stop −20 % | -2.10 $ · 43 % (nec. 80 %) · t -8.1 · 132 | -2.89 $ · 9 % (nec. 77 %) · t -4.3 · 11 | -1.67 $ · 46 % (nec. 78 %) · t -3.7 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -1.62 $ · 57 % (nec. 83 %) · t -1.9 · 14 | -2.34 $ · 44 % (nec. 82 %) · t -6.7 · 78 | – |
| todo a +50 %, stop −30 % | -2.81 $ · 30 % (nec. 70 %) · t -9.9 · 132 | -2.67 $ · 18 % (nec. 65 %) · t -3.2 · 11 | -1.91 $ · 39 % (nec. 68 %) · t -3.6 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.63 $ · 21 % (nec. 73 %) · t -4.5 · 14 | -2.25 $ · 40 % (nec. 71 %) · t -5.6 · 78 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.94 $ · 17 % (nec. 70 %) · t -13.0 · 132 | -2.99 $ · 18 % (nec. 95 %) · t -4.6 · 11 | -2.30 $ · 24 % (nec. 65 %) · t -5.1 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -3.41 $ · 0 % · t -8.2 · 14 | -2.23 $ · 35 % (nec. 66 %) · t -5.5 · 78 | – |
| salir a los 30 min (stop −30 %) | -4.94 $ · 0 % · t -77.3 · 132 | -4.26 $ · 0 % · t -9.4 · 11 | -4.71 $ · 0 % · t -27.9 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.15 $ · 0 % · t -723.9 · 14 | -5.07 $ · 0 % · t -119.4 · 78 | – |
| mitad a 2x, resto trailing 40 % | -4.17 $ · 5 % (nec. 57 %) · t -21.3 · 132 | -3.23 $ · 9 % (nec. 57 %) · t -4.1 · 11 | -3.53 $ · 7 % (nec. 53 %) · t -8.5 · 41 | -5.14 $ · 0 % · t -335.6 · 5 | – | -5.15 $ · 0 % · t -723.9 · 14 | -3.42 $ · 4 % (nec. 50 %) · t -11.6 · 78 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
