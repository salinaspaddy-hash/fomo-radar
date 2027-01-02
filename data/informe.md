# Prueba en papel del radar

Actualizado: 2027-01-02 16:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2800** · abiertas: **12**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2800 | 14.3 % | 69 % | 16.8 % | -9285.62 $ | -9369.20 $ | -3.346 $ | -61.8 |
| Alertas de explosión | 1837 | 11.8 % | 71 % | 15.5 % | -6615.98 $ | -6668.44 $ | -3.630 $ | -57.4 |
| Momentum | 922 | 18.5 % | 67 % | 20.0 % | -2647.84 $ | -2678.37 $ | -2.905 $ | -28.7 |
| Smart money | 41 | 34.1 % | 57 % | 7.3 % | -21.80 $ | -22.39 $ | -0.546 $ | -2.1 |
| Filtro ENTRAR YA | 173 | 16.8 % | 53 % | 19.7 % | -370.60 $ | -385.94 $ | -2.231 $ | -9.1 |
| Sin filtro ENTRAR YA | 2627 | 14.2 % | 70 % | 16.6 % | -8915.01 $ | -8983.25 $ | -3.420 $ | -62.1 |
| Anti-scam (todas) | 913 | 17.6 % | 53 % | 16.5 % | -1977.96 $ | -2043.35 $ | -2.238 $ | -19.9 |
| **Anti-scam desde 17/12 17:00** | 894 | 17.4 % | 53 % | 16.6 % | -1955.76 $ | -2020.28 $ | -2.260 $ | -19.9 |
| Rechazadas por anti-scam | 1887 | 12.7 % | 80 % | 17.0 % | -7307.66 $ | -7325.85 $ | -3.882 $ | -70.8 |
| **Anti-scam v2 desde 17/12 18:50** | 625 | 17.1 % | 50 % | 15.0 % | -1299.61 $ | -1343.54 $ | -2.150 $ | -15.0 |
| Rechazadas por v2 (desde 17/12 18:50) | 2115 | 13.5 % | 77 % | 17.6 % | -7822.33 $ | -7859.90 $ | -3.716 $ | -68.3 |

Cierres: liquidez desaparecida (rug): 1939, stop -30 %: 607, cierre a las 24h: 129, TP hecho; resto al stop: 125

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), Max (+17.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 470 | 12.3 % | 65 % | -1432.45 $ | -1467.70 $ | -3.123 $ | -25.7 |
| Azar + anti-scam v1 · plan | 436 | 13.3 % | 64 % | -1269.04 $ | -1303.42 $ | -2.989 $ | -23.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1386 | 20.2 % | 58 % | -3162.57 $ | -3217.74 $ | -2.322 $ | -20.4 |
| 20 holders + anti-scam v2 · plan | 623 | 16.5 % | 44 % | -1103.54 $ | -1145.32 $ | -1.838 $ | -12.8 |
| Control sin filtro · plan | 1279 | 1.6 % | 34 % | -5094.98 $ | -5163.59 $ | -4.037 $ | -55.2 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 23 · confluencia 132

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 356 | 22.2 % | 40 % | -313.92 $ | -338.45 $ | -0.951 $ | -6.1 |
| Copia top semanal · espejo | 358 | 24.0 % | 34 % | -206.32 $ | -232.74 $ | -0.650 $ | -2.3 |
| Copia backtest+ · plan | 43 | 23.3 % | 27 % | -8.21 $ | -11.30 $ | -0.263 $ | -0.4 |
| Copia backtest+ · espejo | 49 | 18.4 % | 21 % | -4.90 $ | -8.77 $ | -0.179 $ | -0.3 |
| Copia resto del top · espejo | 309 | 24.9 % | 37 % | -201.42 $ | -223.98 $ | -0.725 $ | -2.3 |
| Copia con 2+ traders vigilados · plan | 27 | 33.3 % | 34 % | +0.24 $ | -1.23 $ | -0.046 $ | -0.1 |
| Copia anti-scam v2 · plan | 317 | 22.7 % | 40 % | -271.15 $ | -292.23 $ | -0.922 $ | -5.9 |
| Copia anti-scam v2 · espejo | 320 | 24.4 % | 35 % | -176.79 $ | -199.82 $ | -0.624 $ | -2.0 |
| Confluencia anti-scam v2 · plan | 4326 | 15.0 % | 32 % | -5768.25 $ | -6110.76 $ | -1.413 $ | -23.2 |
| Confluencia (3+ top) · plan | 5197 | 14.9 % | 33 % | -7291.54 $ | -7700.33 $ | -1.482 $ | -27.1 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): RustyR (+12 %)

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
| plan actual (−30 %, mitad a 2x) | +3.14 $ · 12 % (nec. 6 %) · t +0.6 · 2345 | -1.37 $ · 19 % (nec. 48 %) · t -11.7 · 648 | -1.91 $ · 13 % (nec. 39 %) · t -8.2 · 740 | -1.03 $ · 16 % (nec. 36 %) · t -23.4 · 3404 | -0.86 $ · 22 % (nec. 43 %) · t -6.6 · 280 | -2.71 $ · 12 % (nec. 66 %) · t -22.2 · 409 | -2.03 $ · 12 % (nec. 54 %) · t -26.7 · 1271 | -0.56 $ · 7 % (nec. 42 %) · t -5.8 · 117 |
| todo a +20 %, stop −30 % | -0.87 $ · 65 % (nec. 85 %) · t -18.7 · 2345 | -0.64 $ · 58 % (nec. 80 %) · t -10.2 · 648 | -0.69 $ · 66 % (nec. 84 %) · t -9.1 · 740 | -0.80 $ · 43 % (nec. 77 %) · t -34.1 · 3404 | -0.65 $ · 49 % (nec. 76 %) · t -8.3 · 280 | -1.02 $ · 60 % (nec. 86 %) · t -9.5 · 409 | -1.10 $ · 51 % (nec. 83 %) · t -17.5 · 1271 | -0.55 $ · 10 % (nec. 60 %) · t -6.1 · 117 |
| todo a +30 %, stop −20 % | -1.09 $ · 50 % (nec. 75 %) · t -20.6 · 2345 | -0.67 $ · 40 % (nec. 64 %) · t -10.3 · 648 | -0.74 $ · 52 % (nec. 72 %) · t -8.8 · 740 | -0.76 $ · 28 % (nec. 59 %) · t -33.7 · 3404 | -0.69 $ · 29 % (nec. 58 %) · t -9.9 · 280 | -1.24 $ · 44 % (nec. 75 %) · t -10.3 · 409 | -1.06 $ · 43 % (nec. 72 %) · t -15.8 · 1271 | -0.54 $ · 9 % (nec. 50 %) · t -6.0 · 117 |
| todo a +50 %, stop −30 % | -1.52 $ · 40 % (nec. 66 %) · t -23.5 · 2345 | -0.75 $ · 36 % (nec. 54 %) · t -8.5 · 648 | -1.00 $ · 44 % (nec. 63 %) · t -9.1 · 740 | -0.88 $ · 25 % (nec. 49 %) · t -28.7 · 3404 | -0.59 $ · 33 % (nec. 50 %) · t -5.5 · 280 | -1.54 $ · 35 % (nec. 65 %) · t -11.0 · 409 | -1.12 $ · 38 % (nec. 61 %) · t -14.0 · 1271 | -0.52 $ · 9 % (nec. 38 %) · t -5.2 · 117 |
| mitad a +30 %, resto a 2x o a 0 % | -1.55 $ · 35 % (nec. 68 %) · t -27.7 · 2345 | -0.84 $ · 44 % (nec. 70 %) · t -10.8 · 648 | -0.99 $ · 43 % (nec. 64 %) · t -10.1 · 740 | -0.87 $ · 35 % (nec. 66 %) · t -31.3 · 3404 | -0.74 $ · 38 % (nec. 64 %) · t -7.6 · 280 | -1.78 $ · 32 % (nec. 75 %) · t -15.1 · 409 | -1.12 $ · 37 % (nec. 62 %) · t -14.6 · 1271 | -0.53 $ · 9 % (nec. 41 %) · t -5.3 · 117 |
| salir a los 30 min (stop −30 %) | +128.58 $ · 12 % (nec. 0 %) · t +2.5 · 2345 | -1.38 $ · 16 % (nec. 43 %) · t -12.0 · 648 | +43.34 $ · 11 % (nec. 1 %) · t +0.9 · 740 | -0.84 $ · 15 % (nec. 32 %) · t -16.2 · 3404 | -0.62 $ · 22 % (nec. 46 %) · t -6.3 · 280 | -2.64 $ · 11 % (nec. 74 %) · t -21.7 · 409 | -2.78 $ · 10 % (nec. 59 %) · t -36.1 · 1271 | -0.55 $ · 3 % (nec. 60 %) · t -6.4 · 117 |
| mitad a 2x, resto trailing 40 % | +42.52 $ · 15 % (nec. 1 %) · t +2.6 · 2345 | -1.14 $ · 20 % (nec. 39 %) · t -10.8 · 648 | +11.68 $ · 17 % (nec. 3 %) · t +0.9 · 740 | -0.95 $ · 16 % (nec. 33 %) · t -22.8 · 3404 | -0.76 $ · 22 % (nec. 39 %) · t -5.8 · 280 | -2.62 $ · 12 % (nec. 57 %) · t -20.6 · 409 | +46.28 $ · 13 % (nec. 1 %) · t +1.4 · 1271 | -0.53 $ · 7 % (nec. 33 %) · t -5.1 · 117 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
