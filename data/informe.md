# Prueba en papel del radar

Actualizado: 2026-12-19 17:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **492** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 492 | 7.9 % | 72 % | 8.5 % | -1845.76 $ | -1860.64 $ | -3.782 $ | -37.9 |
| Alertas de explosión | 323 | 7.4 % | 74 % | 8.7 % | -1286.99 $ | -1294.94 $ | -4.009 $ | -34.4 |
| Momentum | 160 | 8.1 % | 66 % | 8.8 % | -546.81 $ | -553.54 $ | -3.460 $ | -18.5 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 457 | 7.9 % | 72 % | 8.5 % | -1739.84 $ | -1752.09 $ | -3.834 $ | -36.9 |
| Anti-scam (todas) | 228 | 11.0 % | 65 % | 10.5 % | -675.75 $ | -688.57 $ | -3.020 $ | -18.8 |
| **Anti-scam desde 17/12 17:00** | 209 | 9.6 % | 68 % | 10.0 % | -653.55 $ | -665.50 $ | -3.184 $ | -20.4 |
| Rechazadas por anti-scam | 264 | 5.3 % | 81 % | 6.8 % | -1170.00 $ | -1172.08 $ | -4.440 $ | -40.9 |
| **Anti-scam v2 desde 17/12 18:50** | 131 | 9.2 % | 72 % | 8.4 % | -422.87 $ | -430.68 $ | -3.288 $ | -17.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 301 | 6.3 % | 75 % | 8.6 % | -1259.21 $ | -1264.21 $ | -4.200 $ | -36.3 |

Cierres: liquidez desaparecida (rug): 313, stop -30 %: 143, cierre a las 24h: 22, TP hecho; resto al stop: 14

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 32 | 18.8 % | 63 % | -79.62 $ | -82.47 $ | -2.577 $ | -5.1 |
| Azar + anti-scam v1 · plan | 28 | 21.4 % | 61 % | -59.22 $ | -61.95 $ | -2.212 $ | -4.1 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 110 | 21.8 % | 72 % | -328.86 $ | -330.84 $ | -3.008 $ | -8.1 |
| 20 holders + anti-scam v2 · plan | 37 | 10.8 % | 91 % | -129.85 $ | -131.53 $ | -3.555 $ | -11.3 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 107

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
| Confluencia anti-scam v2 · plan | 482 | 11.2 % | 33 % | -842.56 $ | -879.82 $ | -1.825 $ | -11.1 |
| Confluencia (3+ top) · plan | 567 | 11.1 % | 32 % | -993.70 $ | -1037.30 $ | -1.829 $ | -11.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.23 $ · 8 % (nec. 69 %) · t -23.0 · 268 | -2.18 $ · 13 % (nec. 61 %) · t -11.3 · 144 | -2.67 $ · 9 % (nec. 54 %) · t -9.0 · 70 | -1.14 $ · 14 % (nec. 35 %) · t -8.3 · 300 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.33 $ · 29 % (nec. 53 %) · t -1.6 · 14 | -2.55 $ · 6 % (nec. 99 %) · t -4.2 · 17 | – |
| todo a +20 %, stop −30 % | -1.21 $ · 59 % (nec. 86 %) · t -8.2 · 268 | -0.58 $ · 65 % (nec. 83 %) · t -3.8 · 144 | -0.93 $ · 59 % (nec. 84 %) · t -3.7 · 70 | -0.87 $ · 43 % (nec. 78 %) · t -10.5 · 300 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.46 $ · 79 % (nec. 89 %) · t -0.8 · 14 | -1.76 $ · 59 % (nec. 90 %) · t -2.5 · 17 | – |
| todo a +30 %, stop −20 % | -1.56 $ · 42 % (nec. 76 %) · t -9.7 · 268 | -0.72 $ · 47 % (nec. 68 %) · t -4.3 · 144 | -1.15 $ · 40 % (nec. 72 %) · t -4.2 · 70 | -0.78 $ · 29 % (nec. 60 %) · t -9.9 · 300 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.23 $ · 71 % (nec. 77 %) · t -0.4 · 14 | -1.65 $ · 53 % (nec. 82 %) · t -2.2 · 17 | – |
| todo a +50 %, stop −30 % | -2.12 $ · 29 % (nec. 66 %) · t -11.6 · 268 | -1.15 $ · 35 % (nec. 59 %) · t -5.3 · 144 | -1.87 $ · 26 % (nec. 62 %) · t -5.8 · 70 | -0.87 $ · 27 % (nec. 49 %) · t -8.1 · 300 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.27 $ · 57 % (nec. 63 %) · t -0.4 · 14 | -1.00 $ · 59 % (nec. 73 %) · t -1.1 · 17 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.11 $ · 29 % (nec. 77 %) · t -13.6 · 268 | -1.02 $ · 46 % (nec. 74 %) · t -5.5 · 144 | -1.76 $ · 30 % (nec. 76 %) · t -6.4 · 70 | -0.96 $ · 34 % (nec. 69 %) · t -10.2 · 300 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.41 $ · 57 % (nec. 66 %) · t -0.6 · 14 | -0.92 $ · 53 % (nec. 66 %) · t -1.0 · 17 | – |
| salir a los 30 min (stop −30 %) | -3.38 $ · 8 % (nec. 69 %) · t -22.9 · 268 | -2.28 $ · 13 % (nec. 60 %) · t -10.6 · 144 | -2.66 $ · 9 % (nec. 54 %) · t -8.4 · 70 | -0.64 $ · 14 % (nec. 22 %) · t -1.6 · 300 | -0.10 $ · 0 % · t – · 2 | -2.54 $ · 7 % (nec. 92 %) · t -3.9 · 14 | -4.81 $ · 6 % (nec. 100 %) · t -15.9 · 17 | – |
| mitad a 2x, resto trailing 40 % | -3.01 $ · 11 % (nec. 55 %) · t -18.0 · 268 | -1.84 $ · 17 % (nec. 46 %) · t -7.7 · 144 | -2.57 $ · 10 % (nec. 50 %) · t -8.2 · 70 | -1.09 $ · 14 % (nec. 33 %) · t -8.4 · 300 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.33 $ · 29 % (nec. 53 %) · t -1.6 · 14 | -2.55 $ · 6 % (nec. 99 %) · t -4.2 · 17 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.37 $ · 0 % · t -27.2 · 103 | -3.08 $ · 0 % · t -4.1 · 7 | -3.84 $ · 0 % · t -12.1 · 38 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.45 $ · 2 % (nec. 73 %) · t -11.3 · 59 | – |
| todo a +20 %, stop −30 % | -1.69 $ · 57 % (nec. 88 %) · t -6.2 · 103 | -1.79 $ · 43 % (nec. 87 %) · t -1.9 · 7 | -1.59 $ · 55 % (nec. 87 %) · t -3.7 · 38 | -5.13 $ · 0 % · t – · 2 | – | -1.07 $ · 71 % (nec. 90 %) · t -1.0 · 7 | -2.27 $ · 49 % (nec. 89 %) · t -6.0 · 59 | – |
| todo a +30 %, stop −20 % | -2.06 $ · 44 % (nec. 80 %) · t -7.0 · 103 | -2.14 $ · 14 % (nec. 73 %) · t -2.5 · 7 | -1.73 $ · 45 % (nec. 78 %) · t -3.7 · 38 | -5.13 $ · 0 % · t – · 2 | – | -1.61 $ · 57 % (nec. 83 %) · t -1.3 · 7 | -2.19 $ · 46 % (nec. 81 %) · t -5.4 · 59 | – |
| todo a +50 %, stop −30 % | -2.82 $ · 29 % (nec. 70 %) · t -8.8 · 103 | -1.73 $ · 29 % (nec. 62 %) · t -1.6 · 7 | -2.03 $ · 37 % (nec. 68 %) · t -3.7 · 38 | -5.13 $ · 0 % · t – · 2 | – | -3.11 $ · 29 % (nec. 73 %) · t -2.4 · 7 | -2.18 $ · 41 % (nec. 71 %) · t -4.7 · 59 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.90 $ · 18 % (nec. 73 %) · t -11.5 · 103 | -2.23 $ · 29 % (nec. 95 %) · t -2.7 · 7 | -2.36 $ · 24 % (nec. 66 %) · t -5.1 · 38 | -5.13 $ · 0 % · t – · 2 | – | -3.40 $ · 0 % · t -5.5 · 7 | -2.03 $ · 37 % (nec. 66 %) · t -4.3 · 59 | – |
| salir a los 30 min (stop −30 %) | -4.92 $ · 0 % · t -64.9 · 103 | -4.22 $ · 0 % · t -7.1 · 7 | -4.68 $ · 0 % · t -25.8 · 38 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -5.05 $ · 0 % · t -90.2 · 59 | – |
| mitad a 2x, resto trailing 40 % | -4.20 $ · 5 % (nec. 58 %) · t -19.6 · 103 | -2.60 $ · 14 % (nec. 55 %) · t -2.4 · 7 | -3.53 $ · 8 % (nec. 53 %) · t -8.1 · 38 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.27 $ · 5 % (nec. 49 %) · t -9.2 · 59 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
