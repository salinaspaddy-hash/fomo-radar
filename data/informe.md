# Prueba en papel del radar

Actualizado: 2026-12-27 22:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2176** · abiertas: **15**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2176 | 13.1 % | 70 % | 15.0 % | -7566.84 $ | -7631.44 $ | -3.507 $ | -61.6 |
| Alertas de explosión | 1442 | 10.6 % | 73 % | 13.7 % | -5433.33 $ | -5473.88 $ | -3.796 $ | -61.0 |
| Momentum | 706 | 17.3 % | 66 % | 17.8 % | -2117.70 $ | -2141.29 $ | -3.033 $ | -26.2 |
| Smart money | 28 | 39.3 % | 60 % | 7.1 % | -15.81 $ | -16.28 $ | -0.581 $ | -1.6 |
| Filtro ENTRAR YA | 137 | 18.2 % | 53 % | 21.2 % | -283.51 $ | -295.57 $ | -2.157 $ | -7.5 |
| Sin filtro ENTRAR YA | 2039 | 12.8 % | 72 % | 14.6 % | -7283.33 $ | -7335.88 $ | -3.598 $ | -63.1 |
| Anti-scam (todas) | 750 | 16.1 % | 58 % | 15.9 % | -1842.63 $ | -1894.21 $ | -2.526 $ | -23.5 |
| **Anti-scam desde 17/12 17:00** | 731 | 15.9 % | 58 % | 15.9 % | -1820.43 $ | -1871.14 $ | -2.560 $ | -23.7 |
| Rechazadas por anti-scam | 1426 | 11.6 % | 79 % | 14.5 % | -5724.22 $ | -5737.24 $ | -4.023 $ | -65.2 |
| **Anti-scam v2 desde 17/12 18:50** | 510 | 15.1 % | 57 % | 14.3 % | -1245.25 $ | -1279.61 $ | -2.509 $ | -19.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 1606 | 12.5 % | 76 % | 15.4 % | -6157.91 $ | -6186.08 $ | -3.852 $ | -63.0 |

Cierres: liquidez desaparecida (rug): 1522, stop -30 %: 471, TP hecho; resto al stop: 96, cierre a las 24h: 87

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 282 | 12.8 % | 71 % | -912.76 $ | -933.50 $ | -3.310 $ | -22.5 |
| Azar + anti-scam v1 · plan | 258 | 14.0 % | 70 % | -800.36 $ | -820.28 $ | -3.179 $ | -20.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 978 | 19.3 % | 64 % | -2569.76 $ | -2602.66 $ | -2.661 $ | -24.6 |
| 20 holders + anti-scam v2 · plan | 408 | 15.9 % | 50 % | -862.19 $ | -887.18 $ | -2.174 $ | -13.5 |
| Control sin filtro · plan | 751 | 0.7 % | 34 % | -3113.31 $ | -3153.21 $ | -4.199 $ | -51.4 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 22 · confluencia 92

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 216 | 22.7 % | 41 % | -200.12 $ | -215.15 $ | -0.996 $ | -4.8 |
| Copia top semanal · espejo | 210 | 23.8 % | 41 % | -170.80 $ | -185.46 $ | -0.883 $ | -3.9 |
| Copia backtest+ · plan | 22 | 13.6 % | 29 % | -24.76 $ | -26.49 $ | -1.204 $ | -1.8 |
| Copia backtest+ · espejo | 21 | 14.3 % | 23 % | -14.11 $ | -15.81 $ | -0.753 $ | -0.9 |
| Copia resto del top · espejo | 189 | 24.9 % | 43 % | -156.68 $ | -169.65 $ | -0.898 $ | -3.9 |
| Copia con 2+ traders vigilados · plan | 11 | 27.3 % | 36 % | -5.93 $ | -6.31 $ | -0.574 $ | -0.6 |
| Copia anti-scam v2 · plan | 188 | 22.9 % | 42 % | -170.90 $ | -183.50 $ | -0.976 $ | -4.9 |
| Copia anti-scam v2 · espejo | 184 | 24.5 % | 42 % | -146.14 $ | -158.62 $ | -0.862 $ | -4.0 |
| Confluencia anti-scam v2 · plan | 2720 | 15.1 % | 33 % | -3718.44 $ | -3928.14 $ | -1.444 $ | -18.8 |
| Confluencia (3+ top) · plan | 3251 | 15.0 % | 34 % | -4643.41 $ | -4892.00 $ | -1.505 $ | -21.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Deestar (+10 %)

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
| plan actual (−30 %, mitad a 2x) | -3.16 $ · 8 % (nec. 66 %) · t -50.2 · 1539 | -1.62 $ · 18 % (nec. 56 %) · t -14.1 · 449 | -2.45 $ · 10 % (nec. 53 %) · t -19.3 · 483 | -1.05 $ · 16 % (nec. 37 %) · t -18.3 · 2021 | -0.92 $ · 24 % (nec. 48 %) · t -6.1 · 172 | -2.93 $ · 12 % (nec. 71 %) · t -18.8 · 228 | -2.42 $ · 9 % (nec. 61 %) · t -26.4 · 784 | -0.49 $ · 8 % (nec. 33 %) · t -3.8 · 66 |
| todo a +20 %, stop −30 % | -1.07 $ · 63 % (nec. 86 %) · t -17.5 · 1539 | -0.73 $ · 58 % (nec. 82 %) · t -8.9 · 449 | -0.83 $ · 64 % (nec. 85 %) · t -8.4 · 483 | -0.80 $ · 45 % (nec. 77 %) · t -25.3 · 2021 | -0.73 $ · 47 % (nec. 77 %) · t -7.0 · 172 | -0.93 $ · 64 % (nec. 87 %) · t -6.3 · 228 | -1.44 $ · 46 % (nec. 84 %) · t -16.8 · 784 | -0.50 $ · 11 % (nec. 56 %) · t -4.4 · 66 |
| todo a +30 %, stop −20 % | -1.33 $ · 48 % (nec. 76 %) · t -19.5 · 1539 | -0.77 $ · 40 % (nec. 66 %) · t -9.0 · 449 | -0.91 $ · 51 % (nec. 73 %) · t -8.2 · 483 | -0.77 $ · 29 % (nec. 59 %) · t -25.1 · 2021 | -0.71 $ · 28 % (nec. 58 %) · t -7.9 · 172 | -1.12 $ · 50 % (nec. 76 %) · t -6.8 · 228 | -1.41 $ · 40 % (nec. 74 %) · t -15.4 · 784 | -0.49 $ · 9 % (nec. 46 %) · t -4.2 · 66 |
| todo a +50 %, stop −30 % | -1.89 $ · 36 % (nec. 67 %) · t -23.4 · 1539 | -0.84 $ · 37 % (nec. 56 %) · t -7.4 · 449 | -1.23 $ · 42 % (nec. 64 %) · t -8.8 · 483 | -0.87 $ · 26 % (nec. 49 %) · t -21.2 · 2021 | -0.63 $ · 34 % (nec. 52 %) · t -4.4 · 172 | -1.47 $ · 39 % (nec. 67 %) · t -7.6 · 228 | -1.56 $ · 34 % (nec. 64 %) · t -14.7 · 784 | -0.45 $ · 9 % (nec. 32 %) · t -3.4 · 66 |
| mitad a +30 %, resto a 2x o a 0 % | -1.89 $ · 30 % (nec. 69 %) · t -27.2 · 1539 | -0.93 $ · 43 % (nec. 70 %) · t -9.3 · 449 | -1.20 $ · 40 % (nec. 65 %) · t -9.5 · 483 | -0.85 $ · 36 % (nec. 67 %) · t -22.9 · 2021 | -0.75 $ · 40 % (nec. 67 %) · t -6.0 · 172 | -1.85 $ · 31 % (nec. 75 %) · t -11.7 · 228 | -1.49 $ · 32 % (nec. 62 %) · t -14.5 · 784 | -0.45 $ · 9 % (nec. 31 %) · t -3.3 · 66 |
| salir a los 30 min (stop −30 %) | -3.28 $ · 7 % (nec. 33 %) · t -8.9 · 1539 | -1.56 $ · 15 % (nec. 43 %) · t -10.7 · 449 | -3.22 $ · 8 % (nec. 50 %) · t -22.0 · 483 | -0.83 $ · 16 % (nec. 31 %) · t -11.5 · 2021 | -0.52 $ · 27 % (nec. 45 %) · t -3.6 · 172 | -3.06 $ · 10 % (nec. 82 %) · t -19.5 · 228 | -3.24 $ · 7 % (nec. 64 %) · t -35.1 · 784 | -0.50 $ · 2 % (nec. 74 %) · t -4.8 · 66 |
| mitad a 2x, resto trailing 40 % | -2.72 $ · 11 % (nec. 41 %) · t -13.8 · 1539 | -1.25 $ · 20 % (nec. 40 %) · t -9.2 · 449 | -2.16 $ · 14 % (nec. 45 %) · t -15.2 · 483 | -0.94 $ · 16 % (nec. 32 %) · t -16.4 · 2021 | -0.75 $ · 25 % (nec. 42 %) · t -4.4 · 172 | -2.87 $ · 12 % (nec. 64 %) · t -17.4 · 228 | -2.22 $ · 11 % (nec. 47 %) · t -20.5 · 784 | -0.44 $ · 8 % (nec. 25 %) · t -3.0 · 66 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
