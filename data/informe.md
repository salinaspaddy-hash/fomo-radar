# Prueba en papel del radar

Actualizado: 2026-12-20 00:49 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **559** · abiertas: **27**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 559 | 8.4 % | 72 % | 8.8 % | -2107.15 $ | -2124.37 $ | -3.800 $ | -40.2 |
| Alertas de explosión | 372 | 7.0 % | 74 % | 8.1 % | -1510.39 $ | -1519.65 $ | -4.085 $ | -38.5 |
| Momentum | 178 | 10.7 % | 67 % | 10.7 % | -584.80 $ | -592.55 $ | -3.329 $ | -17.8 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 39 | 7.7 % | 74 % | 7.7 % | -123.07 $ | -126.00 $ | -3.231 $ | -10.2 |
| Sin filtro ENTRAR YA | 520 | 8.5 % | 72 % | 8.8 % | -1984.08 $ | -1998.37 $ | -3.843 $ | -39.0 |
| Anti-scam (todas) | 252 | 11.9 % | 65 % | 11.1 % | -740.97 $ | -755.70 $ | -2.999 $ | -19.2 |
| **Anti-scam desde 17/12 17:00** | 233 | 10.7 % | 68 % | 10.7 % | -718.77 $ | -732.63 $ | -3.144 $ | -20.6 |
| Rechazadas por anti-scam | 307 | 5.5 % | 80 % | 6.8 % | -1366.18 $ | -1368.67 $ | -4.458 $ | -44.2 |
| **Anti-scam v2 desde 17/12 18:50** | 152 | 11.2 % | 71 % | 9.9 % | -476.07 $ | -485.56 $ | -3.194 $ | -17.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 347 | 6.3 % | 75 % | 8.4 % | -1467.41 $ | -1473.05 $ | -4.245 $ | -39.9 |

Cierres: liquidez desaparecida (rug): 365, stop -30 %: 152, cierre a las 24h: 24, TP hecho; resto al stop: 18

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), MISANTHROPIC (+4.52 $, momentum), LAURA (+4.44 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 47 | 21.3 % | 69 % | -123.39 $ | -127.25 $ | -2.708 $ | -6.5 |
| Azar + anti-scam v1 · plan | 40 | 25.0 % | 67 % | -87.69 $ | -91.30 $ | -2.283 $ | -5.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 153 | 19.6 % | 68 % | -461.93 $ | -465.67 $ | -3.044 $ | -9.8 |
| 20 holders + anti-scam v2 · plan | 57 | 14.0 % | 58 % | -163.91 $ | -167.11 $ | -2.932 $ | -6.6 |
| Control sin filtro · plan | 25 | 0.0 % | – | -84.40 $ | -85.96 $ | -3.438 $ | -7.4 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 13 · confluencia 112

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
| Confluencia anti-scam v2 · plan | 578 | 11.6 % | 32 % | -974.01 $ | -1019.18 $ | -1.763 $ | -10.4 |
| Confluencia (3+ top) · plan | 676 | 11.7 % | 32 % | -1147.06 $ | -1199.60 $ | -1.775 $ | -10.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -4.27 $ · 1 % (nec. 79 %) · t -30.0 · 150 | -3.21 $ · 5 % (nec. 75 %) · t -7.0 · 19 | -3.75 $ · 0 % · t -12.6 · 45 | -3.24 $ · 0 % · t -6.7 · 12 | – | -4.76 $ · 6 % (nec. 83 %) · t -12.3 · 16 | -3.49 $ · 1 % (nec. 73 %) · t -13.8 · 84 | – |
| todo a +20 %, stop −30 % | -1.56 $ · 59 % (nec. 88 %) · t -7.0 · 150 | -2.34 $ · 32 % (nec. 87 %) · t -4.2 · 19 | -1.43 $ · 58 % (nec. 87 %) · t -3.7 · 45 | -2.22 $ · 42 % (nec. 88 %) · t -2.8 · 12 | – | -1.23 $ · 69 % (nec. 90 %) · t -1.8 · 16 | -2.32 $ · 46 % (nec. 88 %) · t -7.4 · 84 | – |
| todo a +30 %, stop −20 % | -2.16 $ · 41 % (nec. 80 %) · t -9.0 · 150 | -2.70 $ · 5 % (nec. 74 %) · t -5.9 · 19 | -1.67 $ · 44 % (nec. 78 %) · t -3.9 · 45 | -2.55 $ · 17 % (nec. 77 %) · t -3.6 · 12 | – | -1.67 $ · 56 % (nec. 83 %) · t -2.1 · 16 | -2.34 $ · 40 % (nec. 80 %) · t -7.0 · 84 | – |
| todo a +50 %, stop −30 % | -2.77 $ · 29 % (nec. 70 %) · t -10.5 · 150 | -2.67 $ · 16 % (nec. 64 %) · t -4.6 · 19 | -1.96 $ · 38 % (nec. 68 %) · t -3.9 · 45 | -2.59 $ · 17 % (nec. 64 %) · t -3.4 · 12 | – | -3.42 $ · 25 % (nec. 75 %) · t -4.4 · 16 | -2.17 $ · 39 % (nec. 70 %) · t -5.6 · 84 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.93 $ · 17 % (nec. 70 %) · t -13.9 · 150 | -2.82 $ · 16 % (nec. 78 %) · t -5.3 · 19 | -2.30 $ · 24 % (nec. 64 %) · t -5.3 · 45 | -2.89 $ · 17 % (nec. 95 %) · t -4.7 · 12 | – | -3.23 $ · 6 % (nec. 77 %) · t -6.8 · 16 | -2.19 $ · 33 % (nec. 65 %) · t -5.7 · 84 | – |
| salir a los 30 min (stop −30 %) | -4.81 $ · 0 % · t -60.7 · 150 | -3.76 $ · 0 % · t -9.8 · 19 | -4.68 $ · 0 % · t -28.0 · 45 | -2.95 $ · 8 % (nec. 94 %) · t -5.0 · 12 | – | -4.84 $ · 0 % · t -15.9 · 16 | -4.96 $ · 0 % · t -56.7 · 84 | – |
| mitad a 2x, resto trailing 40 % | -4.09 $ · 5 % (nec. 57 %) · t -22.1 · 150 | -2.93 $ · 11 % (nec. 55 %) · t -4.9 · 19 | -3.49 $ · 7 % (nec. 53 %) · t -9.0 · 45 | -3.24 $ · 0 % · t -6.7 · 12 | – | -4.76 $ · 6 % (nec. 83 %) · t -12.3 · 16 | -3.37 $ · 4 % (nec. 49 %) · t -11.9 · 84 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
