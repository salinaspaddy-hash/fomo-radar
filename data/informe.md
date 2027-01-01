# Prueba en papel del radar

Actualizado: 2027-01-01 04:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2691** · abiertas: **11**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2691 | 14.2 % | 69 % | 16.6 % | -8935.26 $ | -9016.45 $ | -3.351 $ | -60.5 |
| Alertas de explosión | 1761 | 11.4 % | 70 % | 15.1 % | -6367.48 $ | -6418.48 $ | -3.645 $ | -56.2 |
| Momentum | 890 | 18.8 % | 67 % | 20.0 % | -2545.50 $ | -2575.09 $ | -2.893 $ | -28.1 |
| Smart money | 40 | 32.5 % | 56 % | 7.5 % | -22.28 $ | -22.87 $ | -0.572 $ | -2.1 |
| Filtro ENTRAR YA | 168 | 16.7 % | 53 % | 19.6 % | -359.82 $ | -374.66 $ | -2.230 $ | -8.8 |
| Sin filtro ENTRAR YA | 2523 | 14.0 % | 70 % | 16.4 % | -8575.44 $ | -8641.79 $ | -3.425 $ | -60.8 |
| Anti-scam (todas) | 895 | 17.4 % | 53 % | 16.5 % | -1961.98 $ | -2025.65 $ | -2.263 $ | -19.9 |
| **Anti-scam desde 17/12 17:00** | 876 | 17.2 % | 53 % | 16.6 % | -1939.78 $ | -2002.58 $ | -2.286 $ | -19.9 |
| Rechazadas por anti-scam | 1796 | 12.5 % | 80 % | 16.6 % | -6973.28 $ | -6990.80 $ | -3.892 $ | -69.2 |
| **Anti-scam v2 desde 17/12 18:50** | 610 | 17.0 % | 50 % | 15.1 % | -1279.23 $ | -1321.73 $ | -2.167 $ | -14.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 2021 | 13.3 % | 77 % | 17.3 % | -7492.36 $ | -7528.96 $ | -3.725 $ | -67.0 |

Cierres: liquidez desaparecida (rug): 1853, stop -30 %: 593, cierre a las 24h: 124, TP hecho; resto al stop: 121

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), Max (+17.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 412 | 12.1 % | 65 % | -1282.34 $ | -1312.74 $ | -3.186 $ | -24.3 |
| Azar + anti-scam v1 · plan | 380 | 13.2 % | 64 % | -1129.14 $ | -1158.65 $ | -3.049 $ | -22.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1276 | 20.0 % | 59 % | -3032.54 $ | -3081.06 $ | -2.415 $ | -20.3 |
| 20 holders + anti-scam v2 · plan | 555 | 16.2 % | 46 % | -1069.67 $ | -1105.81 $ | -1.992 $ | -13.7 |
| Control sin filtro · plan | 1139 | 1.4 % | 35 % | -4611.94 $ | -4671.48 $ | -4.101 $ | -56.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 19 · confluencia 143

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 304 | 22.7 % | 41 % | -278.28 $ | -299.52 $ | -0.985 $ | -5.7 |
| Copia top semanal · espejo | 303 | 23.1 % | 42 % | -289.92 $ | -311.32 $ | -1.027 $ | -5.3 |
| Copia backtest+ · plan | 34 | 29.4 % | 28 % | +5.56 $ | +2.79 $ | +0.082 $ | +0.1 |
| Copia backtest+ · espejo | 34 | 20.6 % | 20 % | +4.76 $ | +1.82 $ | +0.053 $ | +0.1 |
| Copia resto del top · espejo | 269 | 23.4 % | 47 % | -294.69 $ | -313.13 $ | -1.164 $ | -6.3 |
| Copia con 2+ traders vigilados · plan | 22 | 31.8 % | 32 % | +0.21 $ | -0.82 $ | -0.037 $ | -0.1 |
| Copia anti-scam v2 · plan | 272 | 23.2 % | 41 % | -240.86 $ | -259.26 $ | -0.953 $ | -5.5 |
| Copia anti-scam v2 · espejo | 271 | 24.0 % | 44 % | -247.64 $ | -266.31 $ | -0.983 $ | -5.1 |
| Confluencia anti-scam v2 · plan | 3844 | 15.1 % | 33 % | -5203.44 $ | -5505.32 $ | -1.432 $ | -22.0 |
| Confluencia (3+ top) · plan | 4618 | 15.0 % | 34 % | -6609.82 $ | -6969.32 $ | -1.509 $ | -26.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 17. Con backtest positivo (copia a 60 s, 7 días): muhhharmmard (+8 %), mistxyz (+11 %)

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
| plan actual (−30 %, mitad a 2x) | +3.53 $ · 12 % (nec. 6 %) · t +0.6 · 2180 | -1.38 $ · 18 % (nec. 47 %) · t -11.4 · 623 | -1.87 $ · 13 % (nec. 37 %) · t -7.5 · 690 | -1.04 $ · 16 % (nec. 37 %) · t -21.9 · 2994 | -0.87 $ · 23 % (nec. 44 %) · t -6.3 · 247 | -2.76 $ · 12 % (nec. 65 %) · t -20.8 · 363 | -2.12 $ · 11 % (nec. 56 %) · t -27.6 · 1156 | -0.52 $ · 6 % (nec. 34 %) · t -5.2 · 101 |
| todo a +20 %, stop −30 % | -0.90 $ · 64 % (nec. 86 %) · t -18.4 · 2180 | -0.64 $ · 58 % (nec. 80 %) · t -10.0 · 623 | -0.72 $ · 66 % (nec. 84 %) · t -9.0 · 690 | -0.80 $ · 44 % (nec. 77 %) · t -31.4 · 2994 | -0.67 $ · 49 % (nec. 77 %) · t -7.9 · 247 | -1.04 $ · 60 % (nec. 86 %) · t -8.9 · 363 | -1.16 $ · 51 % (nec. 83 %) · t -17.2 · 1156 | -0.53 $ · 9 % (nec. 55 %) · t -5.7 · 101 |
| todo a +30 %, stop −20 % | -1.12 $ · 50 % (nec. 75 %) · t -20.3 · 2180 | -0.68 $ · 40 % (nec. 64 %) · t -10.1 · 623 | -0.75 $ · 52 % (nec. 72 %) · t -8.6 · 690 | -0.76 $ · 29 % (nec. 59 %) · t -31.1 · 2994 | -0.70 $ · 29 % (nec. 58 %) · t -9.2 · 247 | -1.30 $ · 44 % (nec. 76 %) · t -10.0 · 363 | -1.12 $ · 43 % (nec. 72 %) · t -15.6 · 1156 | -0.52 $ · 7 % (nec. 45 %) · t -5.6 · 101 |
| todo a +50 %, stop −30 % | -1.56 $ · 39 % (nec. 66 %) · t -23.2 · 2180 | -0.73 $ · 37 % (nec. 54 %) · t -8.0 · 623 | -1.01 $ · 44 % (nec. 63 %) · t -8.9 · 690 | -0.88 $ · 26 % (nec. 49 %) · t -26.4 · 2994 | -0.60 $ · 34 % (nec. 50 %) · t -5.1 · 247 | -1.58 $ · 35 % (nec. 65 %) · t -10.5 · 363 | -1.19 $ · 38 % (nec. 62 %) · t -14.0 · 1156 | -0.50 $ · 7 % (nec. 33 %) · t -4.9 · 101 |
| mitad a +30 %, resto a 2x o a 0 % | -1.59 $ · 34 % (nec. 68 %) · t -27.3 · 2180 | -0.84 $ · 44 % (nec. 71 %) · t -10.6 · 623 | -0.98 $ · 43 % (nec. 64 %) · t -9.5 · 690 | -0.86 $ · 36 % (nec. 66 %) · t -28.7 · 2994 | -0.74 $ · 39 % (nec. 65 %) · t -7.0 · 247 | -1.83 $ · 31 % (nec. 75 %) · t -14.4 · 363 | -1.17 $ · 37 % (nec. 62 %) · t -14.3 · 1156 | -0.50 $ · 7 % (nec. 32 %) · t -4.8 · 101 |
| salir a los 30 min (stop −30 %) | +100.77 $ · 11 % (nec. 0 %) · t +2.1 · 2180 | -1.39 $ · 16 % (nec. 43 %) · t -11.7 · 623 | +46.68 $ · 10 % (nec. 1 %) · t +1.0 · 690 | -0.83 $ · 16 % (nec. 31 %) · t -14.3 · 2994 | -0.59 $ · 23 % (nec. 46 %) · t -5.4 · 247 | -2.75 $ · 11 % (nec. 75 %) · t -21.3 · 363 | -2.89 $ · 9 % (nec. 59 %) · t -35.9 · 1156 | -0.52 $ · 2 % (nec. 51 %) · t -5.9 · 101 |
| mitad a 2x, resto trailing 40 % | +34.91 $ · 14 % (nec. 1 %) · t +2.3 · 2180 | -1.15 $ · 19 % (nec. 39 %) · t -10.5 · 623 | +12.69 $ · 17 % (nec. 3 %) · t +0.9 · 690 | -0.94 $ · 16 % (nec. 33 %) · t -20.7 · 2994 | -0.77 $ · 23 % (nec. 41 %) · t -5.6 · 247 | -2.68 $ · 12 % (nec. 57 %) · t -19.6 · 363 | +51.00 $ · 13 % (nec. 1 %) · t +1.4 · 1156 | -0.49 $ · 6 % (nec. 27 %) · t -4.5 · 101 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
