# Prueba en papel del radar

Actualizado: 2026-12-26 12:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1939** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1939 | 12.5 % | 70 % | 14.2 % | -6841.51 $ | -6899.76 $ | -3.558 $ | -60.3 |
| Alertas de explosión | 1280 | 9.8 % | 72 % | 12.7 % | -4887.82 $ | -4924.70 $ | -3.847 $ | -59.1 |
| Momentum | 636 | 16.8 % | 67 % | 17.6 % | -1938.84 $ | -1959.85 $ | -3.082 $ | -26.1 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 124 | 18.5 % | 53 % | 21.8 % | -255.56 $ | -266.42 $ | -2.149 $ | -6.8 |
| Sin filtro ENTRAR YA | 1815 | 12.1 % | 72 % | 13.7 % | -6585.96 $ | -6633.34 $ | -3.655 $ | -62.4 |
| Anti-scam (todas) | 696 | 15.7 % | 60 % | 15.5 % | -1781.21 $ | -1828.21 $ | -2.627 $ | -24.5 |
| **Anti-scam desde 17/12 17:00** | 677 | 15.4 % | 60 % | 15.5 % | -1759.02 $ | -1805.15 $ | -2.666 $ | -24.7 |
| Rechazadas por anti-scam | 1243 | 10.7 % | 78 % | 13.5 % | -5060.30 $ | -5071.54 $ | -4.080 $ | -62.6 |
| **Anti-scam v2 desde 17/12 18:50** | 475 | 14.9 % | 60 % | 14.5 % | -1209.09 $ | -1240.71 $ | -2.612 $ | -20.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 1404 | 11.6 % | 75 % | 14.4 % | -5468.74 $ | -5493.29 $ | -3.913 $ | -60.5 |

Cierres: liquidez desaparecida (rug): 1355, stop -30 %: 430, TP hecho; resto al stop: 81, cierre a las 24h: 73

**Mejores:** LAMPORT (+23.93 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 241 | 13.3 % | 72 % | -772.97 $ | -790.49 $ | -3.280 $ | -20.4 |
| Azar + anti-scam v1 · plan | 219 | 14.6 % | 71 % | -670.76 $ | -687.53 $ | -3.139 $ | -18.3 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 881 | 18.4 % | 65 % | -2411.27 $ | -2439.53 $ | -2.769 $ | -25.6 |
| 20 holders + anti-scam v2 · plan | 365 | 15.6 % | 51 % | -788.96 $ | -810.66 $ | -2.221 $ | -13.0 |
| Control sin filtro · plan | 616 | 0.6 % | 37 % | -2518.50 $ | -2551.58 $ | -4.142 $ | -45.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 19 · confluencia 100

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 151 | 24.5 % | 39 % | -106.07 $ | -118.01 $ | -0.782 $ | -3.1 |
| Copia top semanal · espejo | 150 | 23.3 % | 39 % | -110.54 $ | -121.97 $ | -0.813 $ | -3.0 |
| Copia backtest+ · plan | 9 | 11.1 % | 47 % | -10.92 $ | -11.68 $ | -1.298 $ | -2.5 |
| Copia backtest+ · espejo | 8 | 12.5 % | 38 % | -7.03 $ | -7.69 $ | -0.961 $ | -1.4 |
| Copia resto del top · espejo | 142 | 23.9 % | 39 % | -103.51 $ | -114.28 $ | -0.805 $ | -2.8 |
| Copia con 2+ traders vigilados · plan | 4 | 75.0 % | 31 % | +10.32 $ | +10.01 $ | +2.504 $ | +1.2 |
| Copia anti-scam v2 · plan | 133 | 23.3 % | 40 % | -108.40 $ | -118.34 $ | -0.890 $ | -3.8 |
| Copia anti-scam v2 · espejo | 132 | 22.7 % | 42 % | -112.10 $ | -121.59 $ | -0.921 $ | -3.7 |
| Confluencia anti-scam v2 · plan | 2390 | 15.4 % | 32 % | -3162.51 $ | -3346.40 $ | -1.400 $ | -16.6 |
| Confluencia (3+ top) · plan | 2847 | 15.1 % | 34 % | -3979.32 $ | -4196.58 $ | -1.474 $ | -19.4 |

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
| plan actual (−30 %, mitad a 2x) | -3.23 $ · 8 % (nec. 67 %) · t -48.4 · 1315 | -1.73 $ · 18 % (nec. 59 %) · t -14.3 · 388 | -2.53 $ · 9 % (nec. 55 %) · t -19.3 · 424 | -1.02 $ · 17 % (nec. 36 %) · t -15.8 · 1701 | -0.95 $ · 23 % (nec. 48 %) · t -5.7 · 123 | -2.96 $ · 12 % (nec. 72 %) · t -17.3 · 192 | -2.53 $ · 9 % (nec. 64 %) · t -26.5 · 694 | -0.47 $ · 8 % (nec. 33 %) · t -3.3 · 59 |
| todo a +20 %, stop −30 % | -1.18 $ · 61 % (nec. 87 %) · t -17.4 · 1315 | -0.79 $ · 57 % (nec. 82 %) · t -8.7 · 388 | -0.88 $ · 63 % (nec. 85 %) · t -8.1 · 424 | -0.80 $ · 45 % (nec. 77 %) · t -23.2 · 1701 | -0.78 $ · 44 % (nec. 77 %) · t -6.9 · 123 | -0.93 $ · 66 % (nec. 87 %) · t -5.7 · 192 | -1.54 $ · 45 % (nec. 85 %) · t -16.6 · 694 | -0.49 $ · 12 % (nec. 56 %) · t -3.9 · 59 |
| todo a +30 %, stop −20 % | -1.43 $ · 47 % (nec. 77 %) · t -19.1 · 1315 | -0.82 $ · 40 % (nec. 67 %) · t -8.5 · 388 | -0.93 $ · 51 % (nec. 74 %) · t -7.8 · 424 | -0.78 $ · 29 % (nec. 59 %) · t -23.4 · 1701 | -0.69 $ · 29 % (nec. 59 %) · t -6.7 · 123 | -1.07 $ · 52 % (nec. 77 %) · t -5.9 · 192 | -1.52 $ · 38 % (nec. 75 %) · t -15.4 · 694 | -0.49 $ · 10 % (nec. 46 %) · t -3.8 · 59 |
| todo a +50 %, stop −30 % | -1.97 $ · 35 % (nec. 67 %) · t -22.4 · 1315 | -0.90 $ · 37 % (nec. 57 %) · t -7.2 · 388 | -1.23 $ · 42 % (nec. 64 %) · t -8.2 · 424 | -0.88 $ · 26 % (nec. 49 %) · t -19.6 · 1701 | -0.70 $ · 32 % (nec. 52 %) · t -4.5 · 123 | -1.41 $ · 41 % (nec. 67 %) · t -6.6 · 192 | -1.69 $ · 33 % (nec. 65 %) · t -14.9 · 694 | -0.44 $ · 10 % (nec. 32 %) · t -3.0 · 59 |
| mitad a +30 %, resto a 2x o a 0 % | -1.97 $ · 30 % (nec. 69 %) · t -26.1 · 1315 | -1.01 $ · 43 % (nec. 71 %) · t -9.1 · 388 | -1.23 $ · 39 % (nec. 65 %) · t -9.1 · 424 | -0.86 $ · 36 % (nec. 66 %) · t -21.0 · 1701 | -0.75 $ · 38 % (nec. 65 %) · t -5.2 · 123 | -1.82 $ · 31 % (nec. 75 %) · t -10.5 · 192 | -1.60 $ · 31 % (nec. 63 %) · t -14.6 · 694 | -0.43 $ · 10 % (nec. 31 %) · t -2.8 · 59 |
| salir a los 30 min (stop −30 %) | -3.69 $ · 6 % (nec. 54 %) · t -49.5 · 1315 | -1.64 $ · 15 % (nec. 42 %) · t -9.9 · 388 | -3.29 $ · 7 % (nec. 47 %) · t -20.7 · 424 | -0.77 $ · 17 % (nec. 31 %) · t -9.5 · 1701 | -0.37 $ · 28 % (nec. 39 %) · t -2.0 · 123 | -3.11 $ · 11 % (nec. 81 %) · t -18.0 · 192 | -3.35 $ · 7 % (nec. 72 %) · t -37.5 · 694 | -0.53 $ · 0 % · t -4.5 · 59 |
| mitad a 2x, resto trailing 40 % | -2.97 $ · 10 % (nec. 50 %) · t -36.0 · 1315 | -1.32 $ · 19 % (nec. 40 %) · t -8.8 · 388 | -2.22 $ · 13 % (nec. 44 %) · t -14.6 · 424 | -0.92 $ · 17 % (nec. 32 %) · t -14.3 · 1701 | -0.76 $ · 24 % (nec. 40 %) · t -3.9 · 123 | -2.89 $ · 12 % (nec. 65 %) · t -15.9 · 192 | -2.37 $ · 11 % (nec. 51 %) · t -21.8 · 694 | -0.42 $ · 8 % (nec. 25 %) · t -2.6 · 59 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
