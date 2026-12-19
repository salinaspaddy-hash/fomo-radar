# Prueba en papel del radar

Actualizado: 2026-12-19 18:06 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **498** · abiertas: **15**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 498 | 8.0 % | 72 % | 8.4 % | -1870.74 $ | -1885.76 $ | -3.787 $ | -38.2 |
| Alertas de explosión | 327 | 7.3 % | 74 % | 8.6 % | -1307.39 $ | -1315.40 $ | -4.023 $ | -34.8 |
| Momentum | 162 | 8.6 % | 68 % | 8.6 % | -551.39 $ | -558.19 $ | -3.446 $ | -18.5 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 463 | 8.0 % | 72 % | 8.4 % | -1764.82 $ | -1777.20 $ | -3.838 $ | -37.2 |
| Anti-scam (todas) | 230 | 11.3 % | 65 % | 10.4 % | -680.26 $ | -693.14 $ | -3.014 $ | -18.8 |
| **Anti-scam desde 17/12 17:00** | 211 | 10.0 % | 69 % | 10.0 % | -658.06 $ | -670.07 $ | -3.176 $ | -20.4 |
| Rechazadas por anti-scam | 268 | 5.2 % | 81 % | 6.7 % | -1190.48 $ | -1192.61 $ | -4.450 $ | -41.6 |
| **Anti-scam v2 desde 17/12 18:50** | 132 | 9.8 % | 73 % | 8.3 % | -422.28 $ | -430.09 $ | -3.258 $ | -17.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 306 | 6.2 % | 75 % | 8.5 % | -1284.78 $ | -1289.92 $ | -4.215 $ | -36.9 |

Cierres: liquidez desaparecida (rug): 317, stop -30 %: 144, cierre a las 24h: 23, TP hecho; resto al stop: 14

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 34 | 20.6 % | 64 % | -82.51 $ | -85.58 $ | -2.517 $ | -5.0 |
| Azar + anti-scam v1 · plan | 30 | 23.3 % | 62 % | -62.11 $ | -65.05 $ | -2.168 $ | -4.1 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 113 | 22.1 % | 72 % | -337.66 $ | -339.78 $ | -3.007 $ | -8.3 |
| 20 holders + anti-scam v2 · plan | 38 | 13.2 % | 88 % | -128.44 $ | -130.27 $ | -3.428 $ | -10.3 |
| Control sin filtro · plan | 3 | 0.0 % | – | -10.49 $ | -10.74 $ | -3.582 $ | -2.2 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 104

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 15 | 6.7 % | 85 % | -25.30 $ | -26.22 $ | -1.748 $ | -4.3 |
| Copia top semanal · espejo | 14 | 28.6 % | 64 % | -13.44 $ | -14.18 $ | -1.013 $ | -1.8 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 12 | 33.3 % | 68 % | -12.40 $ | -12.89 $ | -1.074 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 13 | 7.7 % | 86 % | -24.45 $ | -25.26 $ | -1.943 $ | -4.4 |
| Copia anti-scam v2 · espejo | 12 | 33.3 % | 68 % | -12.60 $ | -13.22 $ | -1.101 $ | -1.7 |
| Confluencia anti-scam v2 · plan | 491 | 11.0 % | 33 % | -864.09 $ | -901.97 $ | -1.837 $ | -11.3 |
| Confluencia (3+ top) · plan | 576 | 10.9 % | 32 % | -1015.23 $ | -1059.45 $ | -1.839 $ | -11.2 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.20 $ · 8 % (nec. 70 %) · t -22.9 · 272 | -2.15 $ · 14 % (nec. 62 %) · t -11.4 · 147 | -2.61 $ · 10 % (nec. 57 %) · t -8.9 · 72 | -1.16 $ · 14 % (nec. 35 %) · t -8.5 · 306 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.99 $ · 35 % (nec. 54 %) · t -1.3 · 17 | -2.52 $ · 6 % (nec. 99 %) · t -4.4 · 18 | – |
| todo a +20 %, stop −30 % | -1.20 $ · 59 % (nec. 86 %) · t -8.2 · 272 | -0.57 $ · 65 % (nec. 83 %) · t -3.8 · 147 | -0.89 $ · 60 % (nec. 84 %) · t -3.6 · 72 | -0.87 $ · 43 % (nec. 78 %) · t -10.6 · 306 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.29 $ · 82 % (nec. 89 %) · t -0.6 · 17 | -1.77 $ · 56 % (nec. 89 %) · t -2.7 · 18 | – |
| todo a +30 %, stop −20 % | -1.55 $ · 42 % (nec. 76 %) · t -9.7 · 272 | -0.71 $ · 46 % (nec. 68 %) · t -4.3 · 147 | -1.12 $ · 40 % (nec. 71 %) · t -4.2 · 72 | -0.79 $ · 29 % (nec. 60 %) · t -10.1 · 306 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.16 $ · 71 % (nec. 75 %) · t -0.3 · 17 | -1.64 $ · 50 % (nec. 81 %) · t -2.3 · 18 | – |
| todo a +50 %, stop −30 % | -2.11 $ · 29 % (nec. 66 %) · t -11.7 · 272 | -1.15 $ · 35 % (nec. 59 %) · t -5.4 · 147 | -1.83 $ · 26 % (nec. 63 %) · t -5.9 · 72 | -0.88 $ · 26 % (nec. 49 %) · t -8.3 · 306 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.12 $ · 59 % (nec. 61 %) · t -0.2 · 17 | -1.05 $ · 56 % (nec. 71 %) · t -1.3 · 18 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.09 $ · 30 % (nec. 77 %) · t -13.6 · 272 | -1.01 $ · 46 % (nec. 74 %) · t -5.5 · 147 | -1.69 $ · 32 % (nec. 77 %) · t -6.3 · 72 | -0.96 $ · 34 % (nec. 69 %) · t -10.3 · 306 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.29 $ · 59 % (nec. 65 %) · t -0.5 · 17 | -0.98 $ · 50 % (nec. 64 %) · t -1.1 · 18 | – |
| salir a los 30 min (stop −30 %) | -3.36 $ · 8 % (nec. 69 %) · t -23.0 · 272 | -2.26 $ · 13 % (nec. 59 %) · t -10.7 · 147 | -2.62 $ · 8 % (nec. 54 %) · t -8.5 · 72 | -0.66 $ · 14 % (nec. 22 %) · t -1.7 · 306 | -0.10 $ · 0 % · t – · 2 | -2.14 $ · 6 % (nec. 91 %) · t -3.7 · 17 | -4.62 $ · 6 % (nec. 100 %) · t -13.4 · 18 | – |
| mitad a 2x, resto trailing 40 % | -2.99 $ · 11 % (nec. 55 %) · t -18.0 · 272 | -1.82 $ · 17 % (nec. 47 %) · t -7.8 · 147 | -2.52 $ · 11 % (nec. 53 %) · t -8.2 · 72 | -1.10 $ · 14 % (nec. 33 %) · t -8.6 · 306 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.99 $ · 35 % (nec. 54 %) · t -1.3 · 17 | -2.52 $ · 6 % (nec. 99 %) · t -4.4 · 18 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.35 $ · 0 % · t -27.0 · 106 | -3.08 $ · 0 % · t -4.1 · 7 | -3.84 $ · 0 % · t -12.1 · 38 | -5.12 $ · 0 % · t -245.8 · 3 | – | -5.15 $ · 0 % · t -503.2 · 8 | -3.35 $ · 2 % (nec. 73 %) · t -11.0 · 61 | – |
| todo a +20 %, stop −30 % | -1.62 $ · 58 % (nec. 88 %) · t -6.0 · 106 | -1.79 $ · 43 % (nec. 87 %) · t -1.9 · 7 | -1.59 $ · 55 % (nec. 87 %) · t -3.7 · 38 | -5.12 $ · 0 % · t -245.8 · 3 | – | -1.58 $ · 62 % (nec. 90 %) · t -1.5 · 8 | -2.18 $ · 51 % (nec. 89 %) · t -5.8 · 61 | – |
| todo a +30 %, stop −20 % | -2.02 $ · 44 % (nec. 80 %) · t -6.9 · 106 | -2.14 $ · 14 % (nec. 73 %) · t -2.5 · 7 | -1.73 $ · 45 % (nec. 78 %) · t -3.7 · 38 | -5.12 $ · 0 % · t -245.8 · 3 | – | -2.06 $ · 50 % (nec. 83 %) · t -1.8 · 8 | -2.08 $ · 48 % (nec. 81 %) · t -5.2 · 61 | – |
| todo a +50 %, stop −30 % | -2.82 $ · 29 % (nec. 70 %) · t -8.9 · 106 | -1.73 $ · 29 % (nec. 62 %) · t -1.6 · 7 | -2.03 $ · 37 % (nec. 68 %) · t -3.7 · 38 | -5.12 $ · 0 % · t -245.8 · 3 | – | -3.37 $ · 25 % (nec. 73 %) · t -2.9 · 8 | -2.04 $ · 43 % (nec. 71 %) · t -4.4 · 61 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.86 $ · 19 % (nec. 72 %) · t -11.4 · 106 | -2.23 $ · 29 % (nec. 95 %) · t -2.7 · 7 | -2.36 $ · 24 % (nec. 66 %) · t -5.1 · 38 | -5.12 $ · 0 % · t -245.8 · 3 | – | -3.62 $ · 0 % · t -6.3 · 8 | -1.91 $ · 39 % (nec. 66 %) · t -4.1 · 61 | – |
| salir a los 30 min (stop −30 %) | -4.92 $ · 0 % · t -66.8 · 106 | -4.22 $ · 0 % · t -7.1 · 7 | -4.68 $ · 0 % · t -25.8 · 38 | -5.12 $ · 0 % · t -245.8 · 3 | – | -5.15 $ · 0 % · t -503.2 · 8 | -5.05 $ · 0 % · t -93.3 · 61 | – |
| mitad a 2x, resto trailing 40 % | -4.18 $ · 5 % (nec. 58 %) · t -19.7 · 106 | -2.60 $ · 14 % (nec. 55 %) · t -2.4 · 7 | -3.53 $ · 8 % (nec. 53 %) · t -8.1 · 38 | -5.12 $ · 0 % · t -245.8 · 3 | – | -5.15 $ · 0 % · t -503.2 · 8 | -3.18 $ · 5 % (nec. 49 %) · t -9.1 · 61 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
