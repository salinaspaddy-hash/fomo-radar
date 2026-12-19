# Prueba en papel del radar

Actualizado: 2026-12-19 12:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **436** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 436 | 7.3 % | 72 % | 7.8 % | -1659.23 $ | -1673.03 $ | -3.837 $ | -37.3 |
| Alertas de explosión | 292 | 6.8 % | 77 % | 8.2 % | -1176.06 $ | -1183.65 $ | -4.054 $ | -34.9 |
| Momentum | 135 | 7.4 % | 62 % | 7.4 % | -471.21 $ | -477.21 $ | -3.535 $ | -17.1 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 33 | 9.1 % | 74 % | 9.1 % | -102.69 $ | -105.11 $ | -3.185 $ | -9.0 |
| Sin filtro ENTRAR YA | 403 | 7.2 % | 72 % | 7.7 % | -1556.54 $ | -1567.91 $ | -3.891 $ | -36.3 |
| Anti-scam (todas) | 216 | 11.6 % | 65 % | 10.6 % | -652.92 $ | -664.80 $ | -3.078 $ | -18.3 |
| **Anti-scam desde 17/12 17:00** | 197 | 10.2 % | 68 % | 10.2 % | -630.72 $ | -641.73 $ | -3.258 $ | -20.0 |
| Rechazadas por anti-scam | 220 | 3.2 % | 91 % | 5.0 % | -1006.31 $ | -1008.23 $ | -4.583 $ | -47.3 |
| **Anti-scam v2 desde 17/12 18:50** | 124 | 9.7 % | 73 % | 8.9 % | -411.06 $ | -418.22 $ | -3.373 $ | -17.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 252 | 4.8 % | 76 % | 7.1 % | -1084.50 $ | -1089.06 $ | -4.322 $ | -37.8 |

Cierres: liquidez desaparecida (rug): 272, stop -30 %: 133, cierre a las 24h: 18, TP hecho; resto al stop: 13

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts), HALO (+2.57 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 22 | 4.5 % | 80 % | -66.90 $ | -68.69 $ | -3.122 $ | -7.6 |
| Azar + anti-scam v1 · plan | 20 | 5.0 % | 79 % | -56.70 $ | -58.43 $ | -2.922 $ | -6.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 79 | 20.3 % | 66 % | -230.48 $ | -232.07 $ | -2.938 $ | -6.1 |
| 20 holders + anti-scam v2 · plan | 27 | 3.7 % | 98 % | -104.43 $ | -105.79 $ | -3.918 $ | -13.1 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 8 · confluencia 102

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 12 | 8.3 % | 85 % | -19.18 $ | -19.90 $ | -1.659 $ | -3.3 |
| Copia top semanal · espejo | 9 | 22.2 % | 81 % | -9.83 $ | -10.27 $ | -1.141 $ | -1.7 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 7 | 28.6 % | 84 % | -8.79 $ | -8.98 $ | -1.283 $ | -1.5 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 10 | 10.0 % | 87 % | -18.33 $ | -18.94 $ | -1.894 $ | -3.3 |
| Copia anti-scam v2 · espejo | 7 | 28.6 % | 84 % | -8.99 $ | -9.31 $ | -1.330 $ | -1.6 |
| Confluencia anti-scam v2 · plan | 445 | 11.0 % | 33 % | -800.47 $ | -834.24 $ | -1.875 $ | -10.9 |
| Confluencia (3+ top) · plan | 521 | 10.9 % | 32 % | -934.75 $ | -974.60 $ | -1.871 $ | -10.6 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.34 $ · 7 % (nec. 68 %) · t -23.5 · 256 | -2.25 $ · 13 % (nec. 61 %) · t -11.2 · 135 | -2.76 $ · 10 % (nec. 55 %) · t -8.4 · 63 | -1.12 $ · 15 % (nec. 35 %) · t -7.5 · 274 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.26 $ · 59 % (nec. 87 %) · t -8.2 · 256 | -0.60 $ · 65 % (nec. 83 %) · t -3.8 · 135 | -0.98 $ · 59 % (nec. 85 %) · t -3.6 · 63 | -0.92 $ · 42 % (nec. 78 %) · t -10.5 · 274 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.60 $ · 43 % (nec. 77 %) · t -9.5 · 256 | -0.71 $ · 48 % (nec. 69 %) · t -4.0 · 135 | -1.16 $ · 43 % (nec. 73 %) · t -3.9 · 63 | -0.82 $ · 28 % (nec. 60 %) · t -9.7 · 274 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.19 $ · 29 % (nec. 66 %) · t -11.6 · 256 | -1.16 $ · 36 % (nec. 59 %) · t -5.1 · 135 | -1.87 $ · 29 % (nec. 64 %) · t -5.3 · 63 | -0.91 $ · 26 % (nec. 50 %) · t -8.0 · 274 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.19 $ · 29 % (nec. 77 %) · t -13.7 · 256 | -1.05 $ · 47 % (nec. 76 %) · t -5.4 · 135 | -1.78 $ · 32 % (nec. 76 %) · t -5.9 · 63 | -0.98 $ · 33 % (nec. 67 %) · t -9.6 · 274 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.52 $ · 7 % (nec. 68 %) · t -23.6 · 256 | -2.38 $ · 13 % (nec. 59 %) · t -10.5 · 135 | -2.82 $ · 10 % (nec. 56 %) · t -8.2 · 63 | -0.58 $ · 14 % (nec. 21 %) · t -1.3 · 274 | -0.10 $ · 0 % · t – · 2 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.14 $ · 10 % (nec. 54 %) · t -18.5 · 256 | -1.91 $ · 16 % (nec. 46 %) · t -7.7 · 135 | -2.66 $ · 11 % (nec. 52 %) · t -7.7 · 63 | -1.06 $ · 15 % (nec. 33 %) · t -7.6 · 274 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.59 $ · 0 % · t -27.6 · 68 | -3.28 $ · 0 % · t -3.8 · 6 | -4.21 $ · 0 % · t -12.5 · 25 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -246.8 · 3 | -3.42 $ · 3 % (nec. 73 %) · t -8.8 · 38 | – |
| todo a +20 %, stop −30 % | -1.89 $ · 54 % (nec. 89 %) · t -5.5 · 68 | -1.77 $ · 50 % (nec. 89 %) · t -1.6 · 6 | -1.87 $ · 52 % (nec. 88 %) · t -3.4 · 25 | -5.13 $ · 0 % · t – · 2 | – | -1.32 $ · 67 % (nec. 90 %) · t -0.7 · 3 | -1.92 $ · 55 % (nec. 89 %) · t -4.1 · 38 | – |
| todo a +30 %, stop −20 % | -2.34 $ · 38 % (nec. 80 %) · t -6.5 · 68 | -2.26 $ · 17 % (nec. 74 %) · t -2.3 · 6 | -2.28 $ · 36 % (nec. 79 %) · t -3.9 · 25 | -5.13 $ · 0 % · t – · 2 | – | -3.06 $ · 33 % (nec. 82 %) · t -1.5 · 3 | -1.98 $ · 50 % (nec. 82 %) · t -3.9 · 38 | – |
| todo a +50 %, stop −30 % | -3.33 $ · 22 % (nec. 70 %) · t -9.2 · 68 | -1.70 $ · 33 % (nec. 64 %) · t -1.3 · 6 | -2.72 $ · 28 % (nec. 69 %) · t -4.2 · 25 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -246.8 · 3 | -2.07 $ · 42 % (nec. 71 %) · t -3.5 · 38 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.22 $ · 16 % (nec. 81 %) · t -11.3 · 68 | -2.29 $ · 33 % (nec. 95 %) · t -2.3 · 6 | -2.96 $ · 20 % (nec. 76 %) · t -5.6 · 25 | -5.13 $ · 0 % · t – · 2 | – | -4.11 $ · 0 % · t -3.9 · 3 | -1.86 $ · 39 % (nec. 67 %) · t -3.2 · 38 | – |
| salir a los 30 min (stop −30 %) | -4.92 $ · 0 % · t -52.1 · 68 | -4.61 $ · 0 % · t -8.5 · 6 | -4.72 $ · 0 % · t -21.7 · 25 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -246.8 · 3 | -5.02 $ · 0 % · t -57.8 · 38 | – |
| mitad a 2x, resto trailing 40 % | -4.47 $ · 3 % (nec. 57 %) · t -20.2 · 68 | -2.72 $ · 17 % (nec. 57 %) · t -2.1 · 6 | -4.03 $ · 4 % (nec. 51 %) · t -8.9 · 25 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -246.8 · 3 | -3.26 $ · 5 % (nec. 51 %) · t -7.4 · 38 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
