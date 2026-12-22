# Prueba en papel del radar

Actualizado: 2026-12-23 00:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1200** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1200 | 11.1 % | 70 % | 12.9 % | -4327.64 $ | -4363.16 $ | -3.636 $ | -50.1 |
| Alertas de explosión | 789 | 9.0 % | 73 % | 11.8 % | -3069.20 $ | -3090.16 $ | -3.917 $ | -49.0 |
| Momentum | 399 | 14.8 % | 66 % | 15.5 % | -1242.20 $ | -1256.55 $ | -3.149 $ | -21.7 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 74 | 18.9 % | 50 % | 20.3 % | -156.44 $ | -162.88 $ | -2.201 $ | -4.7 |
| Sin filtro ENTRAR YA | 1126 | 10.6 % | 73 % | 12.4 % | -4171.21 $ | -4200.28 $ | -3.730 $ | -53.2 |
| Anti-scam (todas) | 453 | 14.6 % | 61 % | 13.9 % | -1217.02 $ | -1245.94 $ | -2.750 $ | -20.6 |
| **Anti-scam desde 17/12 17:00** | 434 | 14.1 % | 62 % | 13.8 % | -1194.82 $ | -1222.87 $ | -2.818 $ | -21.0 |
| Rechazadas por anti-scam | 747 | 9.0 % | 79 % | 12.3 % | -3110.62 $ | -3117.22 $ | -4.173 $ | -53.9 |
| **Anti-scam v2 desde 17/12 18:50** | 304 | 14.1 % | 60 % | 13.2 % | -816.25 $ | -836.12 $ | -2.750 $ | -16.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 836 | 9.8 % | 76 % | 13.2 % | -3347.72 $ | -3361.28 $ | -4.021 $ | -51.9 |

Cierres: liquidez desaparecida (rug): 834, stop -30 %: 271, TP hecho; resto al stop: 48, cierre a las 24h: 47

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 141 | 15.6 % | 69 % | -421.35 $ | -431.88 $ | -3.063 $ | -13.5 |
| Azar + anti-scam v1 · plan | 125 | 17.6 % | 68 % | -344.79 $ | -354.81 $ | -2.839 $ | -11.5 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 536 | 18.3 % | 67 % | -1544.44 $ | -1560.48 $ | -2.911 $ | -20.7 |
| 20 holders + anti-scam v2 · plan | 215 | 16.3 % | 54 % | -487.81 $ | -500.19 $ | -2.326 $ | -10.5 |
| Control sin filtro · plan | 296 | 0.3 % | 97 % | -1198.43 $ | -1215.16 $ | -4.105 $ | -36.2 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 23 · confluencia 129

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
| Confluencia anti-scam v2 · plan | 1401 | 14.9 % | 33 % | -1980.77 $ | -2088.79 $ | -1.491 $ | -13.0 |
| Confluencia (3+ top) · plan | 1642 | 14.3 % | 33 % | -2454.67 $ | -2580.06 $ | -1.571 $ | -15.0 |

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
| plan actual (−30 %, mitad a 2x) | -3.41 $ · 6 % (nec. 66 %) · t -36.7 · 683 | -1.74 $ · 18 % (nec. 56 %) · t -8.6 · 182 | -2.72 $ · 8 % (nec. 54 %) · t -14.5 · 228 | -1.01 $ · 17 % (nec. 36 %) · t -9.1 · 703 | -1.15 $ · 20 % (nec. 50 %) · t -4.2 · 46 | -3.03 $ · 11 % (nec. 70 %) · t -12.5 · 102 | -2.80 $ · 7 % (nec. 72 %) · t -23.3 · 393 | -0.55 $ · 6 % (nec. 39 %) · t -3.0 · 32 |
| todo a +20 %, stop −30 % | -1.36 $ · 58 % (nec. 87 %) · t -13.9 · 683 | -0.83 $ · 55 % (nec. 82 %) · t -6.2 · 182 | -0.93 $ · 62 % (nec. 85 %) · t -6.2 · 228 | -0.81 $ · 47 % (nec. 78 %) · t -14.2 · 703 | -0.79 $ · 46 % (nec. 77 %) · t -3.9 · 46 | -0.91 $ · 67 % (nec. 88 %) · t -4.1 · 102 | -1.64 $ · 46 % (nec. 85 %) · t -13.0 · 393 | -0.52 $ · 9 % (nec. 60 %) · t -3.1 · 32 |
| todo a +30 %, stop −20 % | -1.63 $ · 45 % (nec. 78 %) · t -15.2 · 683 | -0.90 $ · 40 % (nec. 68 %) · t -6.2 · 182 | -1.01 $ · 50 % (nec. 74 %) · t -6.1 · 228 | -0.84 $ · 29 % (nec. 61 %) · t -15.1 · 703 | -0.76 $ · 28 % (nec. 59 %) · t -4.0 · 46 | -1.05 $ · 55 % (nec. 78 %) · t -4.1 · 102 | -1.62 $ · 38 % (nec. 76 %) · t -12.1 · 393 | -0.55 $ · 6 % (nec. 52 %) · t -3.3 · 32 |
| todo a +50 %, stop −30 % | -2.08 $ · 34 % (nec. 67 %) · t -16.9 · 683 | -1.02 $ · 35 % (nec. 57 %) · t -5.5 · 182 | -1.27 $ · 42 % (nec. 64 %) · t -6.1 · 228 | -0.92 $ · 27 % (nec. 51 %) · t -12.6 · 703 | -0.76 $ · 33 % (nec. 55 %) · t -2.9 · 46 | -1.50 $ · 42 % (nec. 69 %) · t -5.0 · 102 | -1.84 $ · 33 % (nec. 66 %) · t -12.1 · 393 | -0.54 $ · 6 % (nec. 38 %) · t -3.0 · 32 |
| mitad a +30 %, resto a 2x o a 0 % | -2.19 $ · 28 % (nec. 71 %) · t -20.8 · 683 | -1.15 $ · 40 % (nec. 73 %) · t -7.3 · 182 | -1.41 $ · 36 % (nec. 66 %) · t -7.8 · 228 | -0.89 $ · 37 % (nec. 67 %) · t -13.2 · 703 | -0.86 $ · 41 % (nec. 75 %) · t -3.9 · 46 | -1.80 $ · 31 % (nec. 71 %) · t -7.2 · 102 | -1.76 $ · 30 % (nec. 64 %) · t -12.0 · 393 | -0.52 $ · 6 % (nec. 32 %) · t -2.7 · 32 |
| salir a los 30 min (stop −30 %) | -3.86 $ · 5 % (nec. 53 %) · t -37.5 · 683 | -1.50 $ · 15 % (nec. 38 %) · t -5.4 · 182 | -3.32 $ · 7 % (nec. 43 %) · t -14.4 · 228 | -0.75 $ · 18 % (nec. 31 %) · t -4.8 · 703 | -0.58 $ · 30 % (nec. 62 %) · t -3.0 · 46 | -3.47 $ · 7 % (nec. 81 %) · t -15.3 · 102 | -3.64 $ · 5 % (nec. 80 %) · t -34.0 · 393 | -0.52 $ · 0 % · t -3.3 · 32 |
| mitad a 2x, resto trailing 40 % | -3.16 $ · 9 % (nec. 48 %) · t -27.5 · 683 | -1.36 $ · 19 % (nec. 39 %) · t -5.9 · 182 | -2.44 $ · 11 % (nec. 43 %) · t -11.7 · 228 | -0.90 $ · 17 % (nec. 32 %) · t -8.0 · 703 | -1.11 $ · 20 % (nec. 47 %) · t -4.1 · 46 | -3.05 $ · 11 % (nec. 73 %) · t -13.1 · 102 | -2.65 $ · 9 % (nec. 54 %) · t -19.2 · 393 | -0.53 $ · 6 % (nec. 33 %) · t -2.8 · 32 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
