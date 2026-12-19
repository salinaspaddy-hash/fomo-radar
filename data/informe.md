# Prueba en papel del radar

Actualizado: 2026-12-19 17:49 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **495** · abiertas: **14**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 495 | 8.1 % | 72 % | 8.5 % | -1855.44 $ | -1870.39 $ | -3.779 $ | -37.9 |
| Alertas de explosión | 324 | 7.4 % | 74 % | 8.6 % | -1292.09 $ | -1300.04 $ | -4.012 $ | -34.5 |
| Momentum | 162 | 8.6 % | 68 % | 8.6 % | -551.39 $ | -558.19 $ | -3.446 $ | -18.5 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 460 | 8.0 % | 72 % | 8.5 % | -1749.52 $ | -1761.84 $ | -3.830 $ | -36.9 |
| Anti-scam (todas) | 229 | 11.4 % | 65 % | 10.5 % | -675.16 $ | -687.98 $ | -3.004 $ | -18.7 |
| **Anti-scam desde 17/12 17:00** | 210 | 10.0 % | 68 % | 10.0 % | -652.96 $ | -664.91 $ | -3.166 $ | -20.2 |
| Rechazadas por anti-scam | 266 | 5.3 % | 81 % | 6.8 % | -1180.28 $ | -1182.41 $ | -4.445 $ | -41.2 |
| **Anti-scam v2 desde 17/12 18:50** | 132 | 9.8 % | 73 % | 8.3 % | -422.28 $ | -430.09 $ | -3.258 $ | -17.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 303 | 6.3 % | 75 % | 8.6 % | -1269.48 $ | -1274.55 $ | -4.206 $ | -36.5 |

Cierres: liquidez desaparecida (rug): 314, stop -30 %: 144, cierre a las 24h: 23, TP hecho; resto al stop: 14

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 33 | 21.2 % | 63 % | -77.41 $ | -80.41 $ | -2.437 $ | -4.8 |
| Azar + anti-scam v1 · plan | 29 | 24.1 % | 62 % | -57.01 $ | -59.89 $ | -2.065 $ | -3.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 111 | 21.6 % | 72 % | -333.96 $ | -335.94 $ | -3.026 $ | -8.2 |
| 20 holders + anti-scam v2 · plan | 37 | 10.8 % | 91 % | -129.85 $ | -131.53 $ | -3.555 $ | -11.3 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 108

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
| Confluencia anti-scam v2 · plan | 484 | 11.2 % | 33 % | -848.31 $ | -885.67 $ | -1.830 $ | -11.2 |
| Confluencia (3+ top) · plan | 569 | 11.1 % | 32 % | -999.46 $ | -1043.15 $ | -1.833 $ | -11.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.22 $ · 8 % (nec. 69 %) · t -23.0 · 270 | -2.17 $ · 13 % (nec. 61 %) · t -11.4 · 145 | -2.67 $ · 9 % (nec. 54 %) · t -9.0 · 70 | -1.15 $ · 14 % (nec. 35 %) · t -8.4 · 303 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.14 $ · 33 % (nec. 55 %) · t -1.4 · 15 | -2.52 $ · 6 % (nec. 99 %) · t -4.4 · 18 | – |
| todo a +20 %, stop −30 % | -1.22 $ · 59 % (nec. 86 %) · t -8.3 · 270 | -0.59 $ · 65 % (nec. 83 %) · t -3.9 · 145 | -0.93 $ · 59 % (nec. 84 %) · t -3.7 · 70 | -0.87 $ · 43 % (nec. 78 %) · t -10.6 · 303 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.39 $ · 80 % (nec. 89 %) · t -0.8 · 15 | -1.77 $ · 56 % (nec. 89 %) · t -2.7 · 18 | – |
| todo a +30 %, stop −20 % | -1.56 $ · 41 % (nec. 76 %) · t -9.7 · 270 | -0.72 $ · 46 % (nec. 68 %) · t -4.3 · 145 | -1.15 $ · 40 % (nec. 72 %) · t -4.2 · 70 | -0.79 $ · 29 % (nec. 60 %) · t -10.0 · 303 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.15 $ · 73 % (nec. 77 %) · t -0.3 · 15 | -1.64 $ · 50 % (nec. 81 %) · t -2.3 · 18 | – |
| todo a +50 %, stop −30 % | -2.12 $ · 29 % (nec. 66 %) · t -11.7 · 270 | -1.16 $ · 34 % (nec. 59 %) · t -5.3 · 145 | -1.87 $ · 26 % (nec. 62 %) · t -5.8 · 70 | -0.88 $ · 26 % (nec. 49 %) · t -8.3 · 303 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.15 $ · 60 % (nec. 63 %) · t -0.2 · 15 | -1.05 $ · 56 % (nec. 71 %) · t -1.3 · 18 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.11 $ · 29 % (nec. 77 %) · t -13.7 · 270 | -1.03 $ · 46 % (nec. 74 %) · t -5.6 · 145 | -1.76 $ · 30 % (nec. 76 %) · t -6.4 · 70 | -0.96 $ · 34 % (nec. 69 %) · t -10.3 · 303 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.30 $ · 60 % (nec. 66 %) · t -0.4 · 15 | -0.98 $ · 50 % (nec. 64 %) · t -1.1 · 18 | – |
| salir a los 30 min (stop −30 %) | -3.37 $ · 8 % (nec. 69 %) · t -23.0 · 270 | -2.27 $ · 13 % (nec. 60 %) · t -10.6 · 145 | -2.66 $ · 9 % (nec. 54 %) · t -8.4 · 70 | -0.65 $ · 14 % (nec. 22 %) · t -1.7 · 303 | -0.10 $ · 0 % · t – · 2 | -2.38 $ · 7 % (nec. 92 %) · t -3.8 · 15 | -4.62 $ · 6 % (nec. 100 %) · t -13.4 · 18 | – |
| mitad a 2x, resto trailing 40 % | -3.00 $ · 11 % (nec. 55 %) · t -18.0 · 270 | -1.84 $ · 17 % (nec. 46 %) · t -7.8 · 145 | -2.57 $ · 10 % (nec. 50 %) · t -8.2 · 70 | -1.10 $ · 14 % (nec. 33 %) · t -8.5 · 303 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.14 $ · 33 % (nec. 55 %) · t -1.4 · 15 | -2.52 $ · 6 % (nec. 99 %) · t -4.4 · 18 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.38 $ · 0 % · t -27.5 · 104 | -3.08 $ · 0 % · t -4.1 · 7 | -3.84 $ · 0 % · t -12.1 · 38 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.40 $ · 2 % (nec. 73 %) · t -11.2 · 60 | – |
| todo a +20 %, stop −30 % | -1.66 $ · 58 % (nec. 88 %) · t -6.1 · 104 | -1.79 $ · 43 % (nec. 87 %) · t -1.9 · 7 | -1.59 $ · 55 % (nec. 87 %) · t -3.7 · 38 | -5.13 $ · 0 % · t – · 2 | – | -1.07 $ · 71 % (nec. 90 %) · t -1.0 · 7 | -2.23 $ · 50 % (nec. 89 %) · t -5.9 · 60 | – |
| todo a +30 %, stop −20 % | -2.09 $ · 43 % (nec. 80 %) · t -7.1 · 104 | -2.14 $ · 14 % (nec. 73 %) · t -2.5 · 7 | -1.73 $ · 45 % (nec. 78 %) · t -3.7 · 38 | -5.13 $ · 0 % · t – · 2 | – | -1.61 $ · 57 % (nec. 83 %) · t -1.3 · 7 | -2.13 $ · 47 % (nec. 81 %) · t -5.3 · 60 | – |
| todo a +50 %, stop −30 % | -2.85 $ · 29 % (nec. 70 %) · t -9.0 · 104 | -1.73 $ · 29 % (nec. 62 %) · t -1.6 · 7 | -2.03 $ · 37 % (nec. 68 %) · t -3.7 · 38 | -5.13 $ · 0 % · t – · 2 | – | -3.11 $ · 29 % (nec. 73 %) · t -2.4 · 7 | -2.10 $ · 42 % (nec. 71 %) · t -4.5 · 60 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.92 $ · 18 % (nec. 73 %) · t -11.7 · 104 | -2.23 $ · 29 % (nec. 95 %) · t -2.7 · 7 | -2.36 $ · 24 % (nec. 66 %) · t -5.1 · 38 | -5.13 $ · 0 % · t – · 2 | – | -3.40 $ · 0 % · t -5.5 · 7 | -1.95 $ · 38 % (nec. 66 %) · t -4.1 · 60 | – |
| salir a los 30 min (stop −30 %) | -4.92 $ · 0 % · t -65.5 · 104 | -4.22 $ · 0 % · t -7.1 · 7 | -4.68 $ · 0 % · t -25.8 · 38 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -5.05 $ · 0 % · t -91.7 · 60 | – |
| mitad a 2x, resto trailing 40 % | -4.21 $ · 5 % (nec. 58 %) · t -19.8 · 104 | -2.60 $ · 14 % (nec. 55 %) · t -2.4 · 7 | -3.53 $ · 8 % (nec. 53 %) · t -8.1 · 38 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.22 $ · 5 % (nec. 49 %) · t -9.2 · 60 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
