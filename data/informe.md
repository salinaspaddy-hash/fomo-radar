# Prueba en papel del radar

Actualizado: 2026-12-26 17:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1973** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1973 | 12.4 % | 70 % | 14.1 % | -6982.13 $ | -7040.76 $ | -3.569 $ | -61.2 |
| Alertas de explosión | 1305 | 9.7 % | 72 % | 12.6 % | -4995.45 $ | -5032.64 $ | -3.856 $ | -60.0 |
| Momentum | 643 | 16.6 % | 67 % | 17.4 % | -1971.91 $ | -1993.02 $ | -3.100 $ | -26.5 |
| Smart money | 25 | 44.0 % | 64 % | 8.0 % | -14.77 $ | -15.11 $ | -0.604 $ | -1.5 |
| Filtro ENTRAR YA | 125 | 18.4 % | 53 % | 21.6 % | -257.74 $ | -268.70 $ | -2.150 $ | -6.9 |
| Sin filtro ENTRAR YA | 1848 | 12.0 % | 72 % | 13.6 % | -6724.39 $ | -6772.06 $ | -3.665 $ | -63.3 |
| Anti-scam (todas) | 700 | 15.6 % | 60 % | 15.4 % | -1795.48 $ | -1842.82 $ | -2.633 $ | -24.6 |
| **Anti-scam desde 17/12 17:00** | 681 | 15.3 % | 60 % | 15.4 % | -1773.28 $ | -1819.75 $ | -2.672 $ | -24.9 |
| Rechazadas por anti-scam | 1273 | 10.6 % | 78 % | 13.4 % | -5186.64 $ | -5197.95 $ | -4.083 $ | -63.5 |
| **Anti-scam v2 desde 17/12 18:50** | 479 | 14.8 % | 60 % | 14.4 % | -1223.36 $ | -1255.31 $ | -2.621 $ | -20.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 1434 | 11.5 % | 75 % | 14.2 % | -5595.09 $ | -5619.70 $ | -3.919 $ | -61.4 |

Cierres: liquidez desaparecida (rug): 1382, stop -30 %: 435, TP hecho; resto al stop: 81, cierre a las 24h: 75

**Mejores:** LAMPORT (+23.93 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 247 | 13.4 % | 71 % | -786.90 $ | -804.95 $ | -3.259 $ | -20.5 |
| Azar + anti-scam v1 · plan | 225 | 14.7 % | 71 % | -684.70 $ | -701.99 $ | -3.120 $ | -18.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 898 | 18.6 % | 66 % | -2437.17 $ | -2466.31 $ | -2.746 $ | -25.6 |
| 20 holders + anti-scam v2 · plan | 375 | 15.7 % | 51 % | -804.97 $ | -827.32 $ | -2.206 $ | -13.2 |
| Control sin filtro · plan | 638 | 0.8 % | 33 % | -2601.45 $ | -2635.77 $ | -4.131 $ | -44.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 21 · confluencia 91

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 161 | 24.2 % | 39 % | -113.76 $ | -126.18 $ | -0.784 $ | -3.2 |
| Copia top semanal · espejo | 156 | 23.7 % | 40 % | -117.00 $ | -128.85 $ | -0.826 $ | -3.1 |
| Copia backtest+ · plan | 13 | 7.7 % | 52 % | -21.80 $ | -22.81 $ | -1.754 $ | -3.6 |
| Copia backtest+ · espejo | 11 | 9.1 % | 44 % | -15.91 $ | -16.72 $ | -1.520 $ | -2.4 |
| Copia resto del top · espejo | 145 | 24.8 % | 40 % | -101.10 $ | -112.14 $ | -0.773 $ | -2.8 |
| Copia con 2+ traders vigilados · plan | 4 | 75.0 % | 31 % | +10.32 $ | +10.01 $ | +2.504 $ | +1.2 |
| Copia anti-scam v2 · plan | 141 | 23.4 % | 40 % | -110.88 $ | -121.11 $ | -0.859 $ | -3.7 |
| Copia anti-scam v2 · espejo | 137 | 23.4 % | 43 % | -115.35 $ | -125.17 $ | -0.914 $ | -3.8 |
| Confluencia anti-scam v2 · plan | 2438 | 15.2 % | 33 % | -3264.24 $ | -3451.18 $ | -1.416 $ | -17.0 |
| Confluencia (3+ top) · plan | 2906 | 14.9 % | 34 % | -4111.27 $ | -4332.33 $ | -1.491 $ | -20.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 20. Con backtest positivo (copia a 60 s, 7 días): CryptoHood55 (+15 %), TermiApes (+27 %), BasedShillBH (+1 %)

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
| plan actual (−30 %, mitad a 2x) | -3.23 $ · 8 % (nec. 67 %) · t -49.1 · 1344 | -1.72 $ · 18 % (nec. 59 %) · t -14.4 · 393 | -2.53 $ · 9 % (nec. 55 %) · t -19.4 · 427 | -1.03 $ · 16 % (nec. 37 %) · t -16.4 · 1753 | -0.89 $ · 23 % (nec. 47 %) · t -5.2 · 128 | -2.93 $ · 12 % (nec. 72 %) · t -17.5 · 200 | -2.50 $ · 9 % (nec. 64 %) · t -26.5 · 709 | -0.49 $ · 8 % (nec. 34 %) · t -3.5 · 61 |
| todo a +20 %, stop −30 % | -1.16 $ · 61 % (nec. 86 %) · t -17.3 · 1344 | -0.78 $ · 57 % (nec. 82 %) · t -8.7 · 393 | -0.88 $ · 63 % (nec. 85 %) · t -8.2 · 427 | -0.80 $ · 45 % (nec. 77 %) · t -23.5 · 1753 | -0.76 $ · 45 % (nec. 77 %) · t -6.8 · 128 | -0.92 $ · 65 % (nec. 87 %) · t -5.9 · 200 | -1.53 $ · 45 % (nec. 85 %) · t -16.7 · 709 | -0.51 $ · 11 % (nec. 56 %) · t -4.1 · 61 |
| todo a +30 %, stop −20 % | -1.40 $ · 47 % (nec. 77 %) · t -18.9 · 1344 | -0.81 $ · 41 % (nec. 67 %) · t -8.5 · 393 | -0.93 $ · 51 % (nec. 74 %) · t -7.8 · 427 | -0.78 $ · 29 % (nec. 59 %) · t -23.7 · 1753 | -0.68 $ · 30 % (nec. 58 %) · t -6.7 · 128 | -1.08 $ · 50 % (nec. 76 %) · t -6.2 · 200 | -1.50 $ · 38 % (nec. 75 %) · t -15.5 · 709 | -0.50 $ · 10 % (nec. 47 %) · t -4.0 · 61 |
| todo a +50 %, stop −30 % | -1.95 $ · 35 % (nec. 67 %) · t -22.5 · 1344 | -0.89 $ · 37 % (nec. 57 %) · t -7.2 · 393 | -1.24 $ · 42 % (nec. 64 %) · t -8.3 · 427 | -0.88 $ · 26 % (nec. 49 %) · t -19.8 · 1753 | -0.65 $ · 33 % (nec. 51 %) · t -4.2 · 128 | -1.41 $ · 40 % (nec. 67 %) · t -6.8 · 200 | -1.67 $ · 33 % (nec. 65 %) · t -14.9 · 709 | -0.46 $ · 10 % (nec. 33 %) · t -3.2 · 61 |
| mitad a +30 %, resto a 2x o a 0 % | -1.96 $ · 30 % (nec. 69 %) · t -26.3 · 1344 | -1.00 $ · 43 % (nec. 71 %) · t -9.0 · 393 | -1.23 $ · 39 % (nec. 65 %) · t -9.2 · 427 | -0.86 $ · 36 % (nec. 66 %) · t -21.3 · 1753 | -0.72 $ · 39 % (nec. 65 %) · t -5.2 · 128 | -1.82 $ · 30 % (nec. 74 %) · t -10.8 · 200 | -1.58 $ · 31 % (nec. 63 %) · t -14.5 · 709 | -0.45 $ · 10 % (nec. 32 %) · t -3.0 · 61 |
| salir a los 30 min (stop −30 %) | -3.70 $ · 6 % (nec. 54 %) · t -50.3 · 1344 | -1.63 $ · 15 % (nec. 42 %) · t -10.0 · 393 | -3.29 $ · 7 % (nec. 47 %) · t -20.9 · 427 | -0.79 $ · 17 % (nec. 31 %) · t -10.0 · 1753 | -0.37 $ · 27 % (nec. 39 %) · t -2.1 · 128 | -3.07 $ · 10 % (nec. 81 %) · t -18.2 · 200 | -3.34 $ · 7 % (nec. 72 %) · t -37.6 · 709 | -0.51 $ · 2 % (nec. 75 %) · t -4.5 · 61 |
| mitad a 2x, resto trailing 40 % | -2.97 $ · 10 % (nec. 50 %) · t -36.6 · 1344 | -1.31 $ · 19 % (nec. 40 %) · t -8.8 · 393 | -2.22 $ · 13 % (nec. 44 %) · t -14.7 · 427 | -0.92 $ · 16 % (nec. 33 %) · t -14.8 · 1753 | -0.70 $ · 24 % (nec. 40 %) · t -3.7 · 128 | -2.86 $ · 12 % (nec. 65 %) · t -16.2 · 200 | -2.34 $ · 11 % (nec. 51 %) · t -21.8 · 709 | -0.44 $ · 8 % (nec. 25 %) · t -2.8 · 61 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
