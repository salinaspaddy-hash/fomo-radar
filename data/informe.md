# Prueba en papel del radar

Actualizado: 2026-12-20 18:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **743** · abiertas: **30**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 743 | 10.0 % | 74 % | 11.3 % | -2762.28 $ | -2783.91 $ | -3.747 $ | -44.3 |
| Alertas de explosión | 487 | 7.6 % | 75 % | 9.9 % | -1966.19 $ | -1977.49 $ | -4.061 $ | -42.8 |
| Momentum | 246 | 14.2 % | 71 % | 14.6 % | -783.74 $ | -793.86 $ | -3.227 $ | -19.7 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 46 | 10.9 % | 68 % | 13.0 % | -131.05 $ | -134.77 $ | -2.930 $ | -9.0 |
| Sin filtro ENTRAR YA | 697 | 9.9 % | 74 % | 11.2 % | -2631.23 $ | -2649.14 $ | -3.801 $ | -43.6 |
| Anti-scam (todas) | 295 | 13.6 % | 65 % | 12.9 % | -842.28 $ | -860.58 $ | -2.917 $ | -19.6 |
| **Anti-scam desde 17/12 17:00** | 276 | 12.7 % | 67 % | 12.7 % | -820.08 $ | -837.52 $ | -3.034 $ | -20.6 |
| Rechazadas por anti-scam | 448 | 7.6 % | 81 % | 10.3 % | -1920.00 $ | -1923.33 $ | -4.293 $ | -46.7 |
| **Anti-scam v2 desde 17/12 18:50** | 186 | 13.4 % | 69 % | 12.4 % | -551.98 $ | -564.37 $ | -3.034 $ | -17.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 497 | 8.2 % | 78 % | 11.3 % | -2046.62 $ | -2053.78 $ | -4.132 $ | -44.1 |

Cierres: liquidez desaparecida (rug): 517, stop -30 %: 173, cierre a las 24h: 29, TP hecho; resto al stop: 24

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), ESCAPE (+4.52 $, new_alerts), MISANTHROPIC (+4.52 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 67 | 16.4 % | 70 % | -199.88 $ | -204.81 $ | -3.057 $ | -9.3 |
| Azar + anti-scam v1 · plan | 56 | 19.6 % | 69 % | -143.78 $ | -148.33 $ | -2.649 $ | -7.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 263 | 18.6 % | 66 % | -771.48 $ | -778.52 $ | -2.960 $ | -13.6 |
| 20 holders + anti-scam v2 · plan | 99 | 18.2 % | 56 % | -243.24 $ | -248.88 $ | -2.514 $ | -7.3 |
| Control sin filtro · plan | 92 | 0.0 % | – | -359.53 $ | -365.07 $ | -3.968 $ | -18.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 103

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 26 | 19.2 % | 73 % | -36.62 $ | -38.23 $ | -1.470 $ | -4.5 |
| Copia top semanal · espejo | 23 | 34.8 % | 73 % | -22.13 $ | -23.71 $ | -1.031 $ | -2.4 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 21 | 38.1 % | 75 % | -21.08 $ | -22.42 $ | -1.068 $ | -2.3 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 21 | 9.5 % | 58 % | -36.65 $ | -37.75 $ | -1.797 $ | -4.9 |
| Copia anti-scam v2 · espejo | 18 | 27.8 % | 67 % | -22.16 $ | -23.23 $ | -1.290 $ | -2.4 |
| Confluencia anti-scam v2 · plan | 765 | 12.5 % | 31 % | -1170.57 $ | -1229.59 $ | -1.607 $ | -10.3 |
| Confluencia (3+ top) · plan | 886 | 12.5 % | 31 % | -1389.05 $ | -1457.32 $ | -1.645 $ | -11.2 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 10. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.83 $ · 4 % (nec. 75 %) · t -32.8 · 313 | -2.20 $ · 17 % (nec. 69 %) · t -7.4 · 58 | -3.11 $ · 6 % (nec. 70 %) · t -14.1 · 110 | -1.00 $ · 16 % (nec. 32 %) · t -3.5 · 178 | -1.12 $ · 23 % (nec. 58 %) · t -2.5 · 13 | -3.64 $ · 6 % (nec. 79 %) · t -10.3 · 36 | -3.11 $ · 5 % (nec. 65 %) · t -16.6 · 172 | -1.19 $ · 17 % (nec. 98 %) · t -1.5 · 6 |
| todo a +20 %, stop −30 % | -1.41 $ · 60 % (nec. 87 %) · t -9.5 · 313 | -1.46 $ · 47 % (nec. 85 %) · t -4.9 · 58 | -1.02 $ · 65 % (nec. 87 %) · t -4.4 · 110 | -1.04 $ · 41 % (nec. 79 %) · t -8.6 · 178 | -0.17 $ · 69 % (nec. 76 %) · t -0.5 · 13 | -0.85 $ · 72 % (nec. 89 %) · t -2.1 · 36 | -1.90 $ · 45 % (nec. 86 %) · t -9.3 · 172 | -1.19 $ · 17 % (nec. 98 %) · t -1.5 · 6 |
| todo a +30 %, stop −20 % | -1.88 $ · 43 % (nec. 79 %) · t -11.5 · 313 | -1.68 $ · 26 % (nec. 72 %) · t -5.7 · 58 | -1.11 $ · 53 % (nec. 76 %) · t -4.4 · 110 | -1.03 $ · 25 % (nec. 62 %) · t -8.8 · 178 | +0.12 $ · 62 % (nec. 57 %) · t +0.3 · 13 | -1.26 $ · 53 % (nec. 79 %) · t -2.8 · 36 | -1.90 $ · 38 % (nec. 77 %) · t -8.8 · 172 | -1.19 $ · 17 % (nec. 98 %) · t -1.5 · 6 |
| todo a +50 %, stop −30 % | -2.41 $ · 33 % (nec. 69 %) · t -13.0 · 313 | -1.43 $ · 33 % (nec. 61 %) · t -3.9 · 58 | -1.30 $ · 46 % (nec. 67 %) · t -4.1 · 110 | -1.09 $ · 25 % (nec. 52 %) · t -7.4 · 178 | -0.34 $ · 46 % (nec. 57 %) · t -0.7 · 13 | -2.19 $ · 33 % (nec. 70 %) · t -4.2 · 36 | -1.97 $ · 35 % (nec. 67 %) · t -8.0 · 172 | -1.19 $ · 17 % (nec. 98 %) · t -1.5 · 6 |
| mitad a +30 %, resto a 2x o a 0 % | -2.49 $ · 23 % (nec. 68 %) · t -15.8 · 313 | -1.63 $ · 33 % (nec. 69 %) · t -4.8 · 58 | -1.50 $ · 38 % (nec. 67 %) · t -5.4 · 110 | -1.12 $ · 32 % (nec. 68 %) · t -8.2 · 178 | -0.20 $ · 69 % (nec. 77 %) · t -0.5 · 13 | -2.20 $ · 25 % (nec. 70 %) · t -5.1 · 36 | -1.94 $ · 31 % (nec. 65 %) · t -8.1 · 172 | -1.19 $ · 17 % (nec. 98 %) · t -1.5 · 6 |
| salir a los 30 min (stop −30 %) | -4.48 $ · 2 % (nec. 70 %) · t -51.3 · 313 | -2.70 $ · 9 % (nec. 61 %) · t -8.9 · 58 | -4.14 $ · 5 % (nec. 72 %) · t -23.0 · 110 | -0.99 $ · 16 % (nec. 35 %) · t -4.2 · 178 | -0.25 $ · 38 % (nec. 54 %) · t -0.9 · 13 | -3.94 $ · 8 % (nec. 87 %) · t -10.9 · 36 | -4.14 $ · 3 % (nec. 78 %) · t -28.1 · 172 | -1.23 $ · 0 % · t -1.6 · 6 |
| mitad a 2x, resto trailing 40 % | -3.65 $ · 6 % (nec. 54 %) · t -25.6 · 313 | -1.83 $ · 19 % (nec. 49 %) · t -4.9 · 58 | -2.84 $ · 10 % (nec. 50 %) · t -10.5 · 110 | -1.16 $ · 16 % (nec. 37 %) · t -6.5 · 178 | -1.12 $ · 23 % (nec. 58 %) · t -2.5 · 13 | -3.64 $ · 6 % (nec. 79 %) · t -10.3 · 36 | -3.01 $ · 6 % (nec. 55 %) · t -14.9 · 172 | -1.19 $ · 17 % (nec. 98 %) · t -1.5 · 6 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
