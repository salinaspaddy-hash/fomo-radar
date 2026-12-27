# Prueba en papel del radar

Actualizado: 2026-12-27 03:02 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2048** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2048 | 12.7 % | 70 % | 14.5 % | -7173.96 $ | -7235.79 $ | -3.533 $ | -60.4 |
| Alertas de explosión | 1355 | 10.0 % | 73 % | 13.0 % | -5151.92 $ | -5190.89 $ | -3.831 $ | -60.5 |
| Momentum | 665 | 17.0 % | 66 % | 17.7 % | -2006.23 $ | -2028.62 $ | -3.051 $ | -25.4 |
| Smart money | 28 | 39.3 % | 60 % | 7.1 % | -15.81 $ | -16.28 $ | -0.581 $ | -1.6 |
| Filtro ENTRAR YA | 131 | 19.1 % | 53 % | 22.1 % | -264.22 $ | -275.87 $ | -2.106 $ | -7.0 |
| Sin filtro ENTRAR YA | 1917 | 12.3 % | 72 % | 13.9 % | -6909.75 $ | -6959.92 $ | -3.631 $ | -62.1 |
| Anti-scam (todas) | 725 | 16.1 % | 59 % | 15.9 % | -1805.33 $ | -1855.22 $ | -2.559 $ | -23.3 |
| **Anti-scam desde 17/12 17:00** | 706 | 15.9 % | 59 % | 15.9 % | -1783.13 $ | -1832.15 $ | -2.595 $ | -23.5 |
| Rechazadas por anti-scam | 1323 | 10.8 % | 78 % | 13.7 % | -5368.63 $ | -5380.57 $ | -4.067 $ | -64.4 |
| **Anti-scam v2 desde 17/12 18:50** | 494 | 15.0 % | 57 % | 14.4 % | -1224.88 $ | -1258.30 $ | -2.547 $ | -18.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 1494 | 11.9 % | 75 % | 14.7 % | -5785.41 $ | -5811.73 $ | -3.890 $ | -62.0 |

Cierres: liquidez desaparecida (rug): 1428, stop -30 %: 452, TP hecho; resto al stop: 87, cierre a las 24h: 81

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 259 | 12.7 % | 71 % | -830.18 $ | -849.15 $ | -3.279 $ | -21.4 |
| Azar + anti-scam v1 · plan | 236 | 14.0 % | 71 % | -722.87 $ | -741.09 $ | -3.140 $ | -19.3 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 924 | 18.6 % | 65 % | -2497.23 $ | -2527.51 $ | -2.735 $ | -26.0 |
| 20 holders + anti-scam v2 · plan | 385 | 15.6 % | 51 % | -826.74 $ | -849.84 $ | -2.207 $ | -13.5 |
| Control sin filtro · plan | 675 | 0.7 % | 33 % | -2774.66 $ | -2810.75 $ | -4.164 $ | -47.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 34 · confluencia 118

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 189 | 22.2 % | 39 % | -162.29 $ | -175.73 $ | -0.930 $ | -4.2 |
| Copia top semanal · espejo | 179 | 22.9 % | 40 % | -143.81 $ | -156.46 $ | -0.874 $ | -3.6 |
| Copia backtest+ · plan | 17 | 11.8 % | 30 % | -21.24 $ | -22.59 $ | -1.329 $ | -1.9 |
| Copia backtest+ · espejo | 16 | 12.5 % | 25 % | -13.18 $ | -14.43 $ | -0.902 $ | -1.2 |
| Copia resto del top · espejo | 163 | 23.9 % | 41 % | -130.63 $ | -142.03 $ | -0.871 $ | -3.4 |
| Copia con 2+ traders vigilados · plan | 8 | 37.5 % | 41 % | -1.48 $ | -1.87 $ | -0.233 $ | -0.2 |
| Copia anti-scam v2 · plan | 165 | 21.8 % | 40 % | -150.18 $ | -161.34 $ | -0.978 $ | -4.6 |
| Copia anti-scam v2 · espejo | 158 | 22.8 % | 43 % | -138.65 $ | -149.20 $ | -0.944 $ | -4.2 |
| Confluencia anti-scam v2 · plan | 2538 | 15.2 % | 33 % | -3445.60 $ | -3639.89 $ | -1.434 $ | -17.8 |
| Confluencia (3+ top) · plan | 3032 | 15.0 % | 34 % | -4332.10 $ | -4562.58 $ | -1.505 $ | -20.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 18. Con backtest positivo (copia a 60 s, 7 días): CryptoHood55 (+13 %), TermiApes (+24 %), Manmemes (+5 %)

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
| plan actual (−30 %, mitad a 2x) | -3.20 $ · 8 % (nec. 65 %) · t -48.6 · 1400 | -1.64 $ · 19 % (nec. 56 %) · t -13.4 · 415 | -2.47 $ · 10 % (nec. 52 %) · t -18.3 · 441 | -1.03 $ · 16 % (nec. 37 %) · t -16.6 · 1823 | -0.85 $ · 24 % (nec. 46 %) · t -5.0 · 141 | -2.96 $ · 12 % (nec. 72 %) · t -18.1 · 207 | -2.48 $ · 9 % (nec. 64 %) · t -26.7 · 727 | -0.49 $ · 8 % (nec. 34 %) · t -3.6 · 62 |
| todo a +20 %, stop −30 % | -1.15 $ · 61 % (nec. 86 %) · t -17.7 · 1400 | -0.78 $ · 56 % (nec. 82 %) · t -9.1 · 415 | -0.87 $ · 63 % (nec. 85 %) · t -8.3 · 441 | -0.80 $ · 45 % (nec. 77 %) · t -23.9 · 1823 | -0.77 $ · 44 % (nec. 76 %) · t -7.1 · 141 | -0.94 $ · 65 % (nec. 87 %) · t -6.0 · 207 | -1.50 $ · 45 % (nec. 84 %) · t -16.7 · 727 | -0.51 $ · 11 % (nec. 56 %) · t -4.1 · 62 |
| todo a +30 %, stop −20 % | -1.40 $ · 47 % (nec. 77 %) · t -19.4 · 1400 | -0.82 $ · 40 % (nec. 66 %) · t -9.0 · 415 | -0.93 $ · 51 % (nec. 73 %) · t -8.0 · 441 | -0.77 $ · 29 % (nec. 60 %) · t -23.8 · 1823 | -0.71 $ · 29 % (nec. 59 %) · t -7.0 · 141 | -1.11 $ · 50 % (nec. 77 %) · t -6.4 · 207 | -1.47 $ · 39 % (nec. 75 %) · t -15.4 · 727 | -0.50 $ · 10 % (nec. 47 %) · t -4.0 · 62 |
| todo a +50 %, stop −30 % | -1.94 $ · 35 % (nec. 67 %) · t -22.9 · 1400 | -0.86 $ · 37 % (nec. 56 %) · t -7.2 · 415 | -1.24 $ · 42 % (nec. 64 %) · t -8.5 · 441 | -0.87 $ · 27 % (nec. 49 %) · t -20.1 · 1823 | -0.66 $ · 33 % (nec. 51 %) · t -4.4 · 141 | -1.45 $ · 40 % (nec. 67 %) · t -7.1 · 207 | -1.63 $ · 34 % (nec. 65 %) · t -14.8 · 727 | -0.46 $ · 10 % (nec. 32 %) · t -3.2 · 62 |
| mitad a +30 %, resto a 2x o a 0 % | -1.95 $ · 29 % (nec. 69 %) · t -26.8 · 1400 | -0.97 $ · 42 % (nec. 70 %) · t -9.1 · 415 | -1.21 $ · 40 % (nec. 65 %) · t -9.2 · 441 | -0.85 $ · 36 % (nec. 66 %) · t -21.4 · 1823 | -0.73 $ · 39 % (nec. 65 %) · t -5.5 · 141 | -1.85 $ · 30 % (nec. 75 %) · t -11.2 · 207 | -1.55 $ · 31 % (nec. 62 %) · t -14.5 · 727 | -0.45 $ · 10 % (nec. 32 %) · t -3.1 · 62 |
| salir a los 30 min (stop −30 %) | -3.67 $ · 6 % (nec. 54 %) · t -51.1 · 1400 | -1.58 $ · 15 % (nec. 42 %) · t -10.1 · 415 | -3.24 $ · 7 % (nec. 47 %) · t -20.8 · 441 | -0.80 $ · 16 % (nec. 31 %) · t -10.2 · 1823 | -0.39 $ · 29 % (nec. 42 %) · t -2.3 · 141 | -3.09 $ · 10 % (nec. 81 %) · t -18.7 · 207 | -3.32 $ · 7 % (nec. 72 %) · t -37.9 · 727 | -0.51 $ · 2 % (nec. 75 %) · t -4.6 · 62 |
| mitad a 2x, resto trailing 40 % | -2.94 $ · 11 % (nec. 50 %) · t -36.7 · 1400 | -1.26 $ · 20 % (nec. 40 %) · t -8.7 · 415 | -2.16 $ · 14 % (nec. 44 %) · t -14.3 · 441 | -0.93 $ · 17 % (nec. 33 %) · t -15.1 · 1823 | -0.68 $ · 25 % (nec. 40 %) · t -3.6 · 141 | -2.89 $ · 12 % (nec. 65 %) · t -16.8 · 207 | -2.32 $ · 11 % (nec. 51 %) · t -22.0 · 727 | -0.44 $ · 8 % (nec. 25 %) · t -2.8 · 62 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
