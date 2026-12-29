# Prueba en papel del radar

Actualizado: 2026-12-29 17:19 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2447** · abiertas: **16**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2447 | 13.8 % | 69 % | 16.3 % | -8270.09 $ | -8343.15 $ | -3.410 $ | -59.1 |
| Alertas de explosión | 1605 | 11.2 % | 70 % | 14.9 % | -5885.50 $ | -5931.79 $ | -3.696 $ | -55.2 |
| Momentum | 805 | 17.9 % | 66 % | 19.5 % | -2363.40 $ | -2389.70 $ | -2.969 $ | -27.3 |
| Smart money | 37 | 35.1 % | 58 % | 8.1 % | -21.19 $ | -21.66 $ | -0.585 $ | -2.0 |
| Filtro ENTRAR YA | 154 | 17.5 % | 52 % | 20.8 % | -318.23 $ | -331.91 $ | -2.155 $ | -8.0 |
| Sin filtro ENTRAR YA | 2293 | 13.5 % | 70 % | 16.0 % | -7951.85 $ | -8011.23 $ | -3.494 $ | -59.9 |
| Anti-scam (todas) | 819 | 16.7 % | 54 % | 16.5 % | -1889.24 $ | -1947.05 $ | -2.377 $ | -20.2 |
| **Anti-scam desde 17/12 17:00** | 800 | 16.5 % | 54 % | 16.5 % | -1867.04 $ | -1923.98 $ | -2.405 $ | -20.2 |
| Rechazadas por anti-scam | 1628 | 12.3 % | 79 % | 16.2 % | -6380.85 $ | -6396.10 $ | -3.929 $ | -66.5 |
| **Anti-scam v2 desde 17/12 18:50** | 562 | 16.0 % | 51 % | 15.1 % | -1250.12 $ | -1289.18 $ | -2.294 $ | -15.2 |
| Rechazadas por v2 (desde 17/12 18:50) | 1825 | 13.1 % | 76 % | 16.9 % | -6856.29 $ | -6888.21 $ | -3.774 $ | -65.0 |

Cierres: liquidez desaparecida (rug): 1709, stop -30 %: 527, TP hecho; resto al stop: 110, cierre a las 24h: 101

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 334 | 11.7 % | 70 % | -1077.68 $ | -1102.20 $ | -3.300 $ | -24.8 |
| Azar + anti-scam v1 · plan | 308 | 12.7 % | 69 % | -955.07 $ | -978.72 $ | -3.178 $ | -22.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1113 | 19.8 % | 58 % | -2700.05 $ | -2740.84 $ | -2.463 $ | -18.6 |
| 20 holders + anti-scam v2 · plan | 474 | 16.2 % | 46 % | -929.87 $ | -960.21 $ | -2.026 $ | -12.6 |
| Control sin filtro · plan | 916 | 0.5 % | 33 % | -3805.41 $ | -3852.60 $ | -4.206 $ | -58.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 13 · confluencia 85

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 251 | 22.7 % | 40 % | -218.74 $ | -236.17 $ | -0.941 $ | -4.8 |
| Copia top semanal · espejo | 247 | 23.1 % | 40 % | -222.12 $ | -239.16 $ | -0.968 $ | -4.3 |
| Copia backtest+ · plan | 26 | 23.1 % | 25 % | -1.83 $ | -3.87 $ | -0.149 $ | -0.2 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 221 | 23.5 % | 46 % | -228.84 $ | -243.67 $ | -1.103 $ | -5.2 |
| Copia con 2+ traders vigilados · plan | 13 | 30.8 % | 39 % | -5.31 $ | -5.85 $ | -0.450 $ | -0.5 |
| Copia anti-scam v2 · plan | 222 | 23.0 % | 40 % | -188.99 $ | -203.87 $ | -0.918 $ | -4.8 |
| Copia anti-scam v2 · espejo | 218 | 23.9 % | 42 % | -187.23 $ | -201.84 $ | -0.926 $ | -4.1 |
| Confluencia anti-scam v2 · plan | 3134 | 15.1 % | 33 % | -4242.52 $ | -4485.04 $ | -1.431 $ | -20.0 |
| Confluencia (3+ top) · plan | 3740 | 14.9 % | 34 % | -5347.48 $ | -5633.23 $ | -1.506 $ | -23.5 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 20. Con backtest positivo (copia a 60 s, 7 días): nftimm (+11 %), Deestar (+11 %), Preshhz (+1 %)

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
| plan actual (−30 %, mitad a 2x) | -2.87 $ · 10 % (nec. 56 %) · t -33.4 · 1843 | -1.45 $ · 19 % (nec. 48 %) · t -10.5 · 514 | -2.13 $ · 11 % (nec. 41 %) · t -10.1 · 579 | -1.05 $ · 16 % (nec. 37 %) · t -20.2 · 2402 | -0.92 $ · 22 % (nec. 45 %) · t -6.2 · 209 | -2.89 $ · 11 % (nec. 70 %) · t -20.7 · 281 | -2.24 $ · 10 % (nec. 56 %) · t -26.0 · 957 | -0.56 $ · 6 % (nec. 35 %) · t -4.5 · 79 |
| todo a +20 %, stop −30 % | -0.96 $ · 64 % (nec. 86 %) · t -17.6 · 1843 | -0.67 $ · 59 % (nec. 81 %) · t -9.0 · 514 | -0.77 $ · 66 % (nec. 85 %) · t -8.6 · 579 | -0.78 $ · 45 % (nec. 77 %) · t -27.5 · 2402 | -0.72 $ · 47 % (nec. 77 %) · t -7.8 · 209 | -1.11 $ · 60 % (nec. 87 %) · t -8.2 · 281 | -1.29 $ · 49 % (nec. 84 %) · t -17.0 · 957 | -0.58 $ · 9 % (nec. 58 %) · t -5.0 · 79 |
| todo a +30 %, stop −20 % | -1.20 $ · 50 % (nec. 76 %) · t -19.4 · 1843 | -0.70 $ · 41 % (nec. 65 %) · t -9.0 · 514 | -0.79 $ · 53 % (nec. 73 %) · t -8.1 · 579 | -0.75 $ · 30 % (nec. 59 %) · t -27.1 · 2402 | -0.73 $ · 27 % (nec. 58 %) · t -9.2 · 209 | -1.27 $ · 46 % (nec. 76 %) · t -8.5 · 281 | -1.27 $ · 41 % (nec. 73 %) · t -15.7 · 957 | -0.56 $ · 8 % (nec. 48 %) · t -4.9 · 79 |
| todo a +50 %, stop −30 % | -1.68 $ · 39 % (nec. 67 %) · t -22.7 · 1843 | -0.75 $ · 38 % (nec. 55 %) · t -7.2 · 514 | -1.06 $ · 44 % (nec. 63 %) · t -8.4 · 579 | -0.84 $ · 27 % (nec. 49 %) · t -22.6 · 2402 | -0.66 $ · 33 % (nec. 51 %) · t -5.3 · 209 | -1.59 $ · 36 % (nec. 66 %) · t -9.2 · 281 | -1.37 $ · 36 % (nec. 63 %) · t -14.4 · 957 | -0.54 $ · 8 % (nec. 34 %) · t -4.2 · 79 |
| mitad a +30 %, resto a 2x o a 0 % | -1.69 $ · 33 % (nec. 68 %) · t -26.5 · 1843 | -0.85 $ · 45 % (nec. 70 %) · t -9.3 · 514 | -1.04 $ · 42 % (nec. 64 %) · t -9.0 · 579 | -0.85 $ · 36 % (nec. 67 %) · t -25.2 · 2402 | -0.79 $ · 38 % (nec. 66 %) · t -7.1 · 209 | -1.87 $ · 30 % (nec. 74 %) · t -12.8 · 281 | -1.32 $ · 35 % (nec. 62 %) · t -14.5 · 957 | -0.53 $ · 8 % (nec. 33 %) · t -4.0 · 79 |
| salir a los 30 min (stop −30 %) | +16.33 $ · 9 % (nec. 2 %) · t +0.9 · 1843 | -1.46 $ · 16 % (nec. 42 %) · t -10.7 · 514 | +55.64 $ · 9 % (nec. 1 %) · t +1.0 · 579 | -0.82 $ · 16 % (nec. 32 %) · t -12.9 · 2402 | -0.58 $ · 24 % (nec. 45 %) · t -4.7 · 209 | -2.92 $ · 11 % (nec. 77 %) · t -19.9 · 281 | -3.02 $ · 9 % (nec. 61 %) · t -34.7 · 957 | -0.56 $ · 1 % (nec. 76 %) · t -5.2 · 79 |
| mitad a 2x, resto trailing 40 % | +3.52 $ · 13 % (nec. 7 %) · t +0.7 · 1843 | -1.19 $ · 20 % (nec. 39 %) · t -9.6 · 514 | +15.15 $ · 15 % (nec. 3 %) · t +0.9 · 579 | -0.93 $ · 16 % (nec. 33 %) · t -18.0 · 2402 | -0.82 $ · 22 % (nec. 41 %) · t -5.7 · 209 | -2.80 $ · 11 % (nec. 60 %) · t -18.5 · 281 | +27.54 $ · 12 % (nec. 1 %) · t +0.9 · 957 | -0.52 $ · 6 % (nec. 26 %) · t -3.8 · 79 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
