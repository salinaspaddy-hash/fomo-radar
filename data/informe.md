# Prueba en papel del radar

Actualizado: 2026-12-19 15:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **466** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 466 | 7.5 % | 70 % | 8.4 % | -1751.38 $ | -1765.89 $ | -3.789 $ | -36.9 |
| Alertas de explosión | 309 | 7.4 % | 73 % | 9.1 % | -1223.22 $ | -1231.07 $ | -3.984 $ | -33.1 |
| Momentum | 148 | 6.8 % | 62 % | 7.4 % | -516.20 $ | -522.65 $ | -3.531 $ | -18.2 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 431 | 7.4 % | 70 % | 8.4 % | -1645.46 $ | -1657.34 $ | -3.845 $ | -35.9 |
| Anti-scam (todas) | 223 | 11.2 % | 65 % | 10.8 % | -664.27 $ | -676.80 $ | -3.035 $ | -18.5 |
| **Anti-scam desde 17/12 17:00** | 204 | 9.8 % | 68 % | 10.3 % | -642.08 $ | -653.74 $ | -3.205 $ | -20.2 |
| Rechazadas por anti-scam | 243 | 4.1 % | 78 % | 6.2 % | -1087.10 $ | -1089.09 $ | -4.482 $ | -40.7 |
| **Anti-scam v2 desde 17/12 18:50** | 129 | 9.3 % | 72 % | 8.5 % | -420.56 $ | -428.14 $ | -3.319 $ | -17.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 277 | 5.4 % | 71 % | 8.3 % | -1167.14 $ | -1171.99 $ | -4.231 $ | -35.3 |

Cierres: liquidez desaparecida (rug): 293, stop -30 %: 140, cierre a las 24h: 19, TP hecho; resto al stop: 14

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 27 | 3.7 % | 82 % | -92.45 $ | -94.50 $ | -3.500 $ | -9.6 |
| Azar + anti-scam v1 · plan | 23 | 4.3 % | 80 % | -72.05 $ | -73.97 $ | -3.216 $ | -8.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 101 | 18.8 % | 70 % | -318.05 $ | -319.87 $ | -3.167 $ | -8.1 |
| 20 holders + anti-scam v2 · plan | 32 | 3.1 % | 98 % | -123.37 $ | -124.90 $ | -3.903 $ | -14.1 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 12 · confluencia 97

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 14 | 7.1 % | 85 % | -23.57 $ | -24.50 $ | -1.750 $ | -4.0 |
| Copia top semanal · espejo | 13 | 30.8 % | 63 % | -10.62 $ | -11.27 $ | -0.867 $ | -1.5 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 11 | 36.4 % | 67 % | -9.58 $ | -9.98 $ | -0.907 $ | -1.3 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 12 | 8.3 % | 87 % | -22.73 $ | -23.53 $ | -1.961 $ | -4.1 |
| Copia anti-scam v2 · espejo | 11 | 36.4 % | 67 % | -9.78 $ | -10.30 $ | -0.937 $ | -1.4 |
| Confluencia anti-scam v2 · plan | 465 | 11.2 % | 32 % | -811.78 $ | -847.44 $ | -1.822 $ | -10.7 |
| Confluencia (3+ top) · plan | 544 | 11.2 % | 31 % | -945.45 $ | -987.19 $ | -1.815 $ | -10.5 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.28 $ · 8 % (nec. 69 %) · t -23.2 · 262 | -2.19 $ · 14 % (nec. 61 %) · t -11.1 · 140 | -2.72 $ · 9 % (nec. 55 %) · t -8.7 · 66 | -1.13 $ · 14 % (nec. 35 %) · t -7.9 · 289 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |
| todo a +20 %, stop −30 % | -1.23 $ · 59 % (nec. 87 %) · t -8.2 · 262 | -0.58 $ · 66 % (nec. 83 %) · t -3.7 · 140 | -0.95 $ · 59 % (nec. 84 %) · t -3.6 · 66 | -0.88 $ · 43 % (nec. 78 %) · t -10.4 · 289 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.37 $ · 67 % (nec. 91 %) · t -1.1 · 6 | -1.87 $ · 56 % (nec. 89 %) · t -2.5 · 16 | – |
| todo a +30 %, stop −20 % | -1.58 $ · 42 % (nec. 77 %) · t -9.5 · 262 | -0.70 $ · 48 % (nec. 69 %) · t -4.0 · 140 | -1.14 $ · 42 % (nec. 73 %) · t -3.9 · 66 | -0.80 $ · 29 % (nec. 60 %) · t -9.8 · 289 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 67 % (nec. 84 %) · t -0.8 · 6 | -1.76 $ · 50 % (nec. 80 %) · t -2.2 · 16 | – |
| todo a +50 %, stop −30 % | -2.15 $ · 29 % (nec. 66 %) · t -11.6 · 262 | -1.13 $ · 36 % (nec. 59 %) · t -5.0 · 140 | -1.87 $ · 27 % (nec. 63 %) · t -5.5 · 66 | -0.89 $ · 26 % (nec. 49 %) · t -8.1 · 289 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.42 $ · 67 % (nec. 73 %) · t -0.3 · 6 | -1.06 $ · 56 % (nec. 71 %) · t -1.1 · 16 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.14 $ · 29 % (nec. 77 %) · t -13.5 · 262 | -1.00 $ · 47 % (nec. 75 %) · t -5.2 · 140 | -1.75 $ · 32 % (nec. 77 %) · t -6.1 · 66 | -0.97 $ · 34 % (nec. 68 %) · t -10.0 · 289 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.55 $ · 33 % (nec. 58 %) · t -1.1 · 6 | -0.98 $ · 50 % (nec. 63 %) · t -1.0 · 16 | – |
| salir a los 30 min (stop −30 %) | -3.45 $ · 8 % (nec. 68 %) · t -23.2 · 262 | -2.32 $ · 14 % (nec. 60 %) · t -10.5 · 140 | -2.76 $ · 9 % (nec. 55 %) · t -8.4 · 66 | -0.61 $ · 14 % (nec. 22 %) · t -1.5 · 289 | -0.10 $ · 0 % · t – · 2 | -5.16 $ · 0 % · t – · 6 | -5.12 $ · 0 % · t -732.1 · 16 | – |
| mitad a 2x, resto trailing 40 % | -3.07 $ · 10 % (nec. 54 %) · t -18.1 · 262 | -1.84 $ · 17 % (nec. 46 %) · t -7.5 · 140 | -2.62 $ · 11 % (nec. 51 %) · t -7.9 · 66 | -1.07 $ · 14 % (nec. 33 %) · t -8.0 · 289 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -3.58 $ · 0 % · t -3.6 · 6 | -2.72 $ · 0 % · t -4.4 · 16 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.48 $ · 0 % · t -27.0 · 84 | -3.28 $ · 0 % · t -3.8 · 6 | -4.25 $ · 0 % · t -14.3 · 30 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.63 $ · 2 % (nec. 74 %) · t -11.6 · 53 | – |
| todo a +20 %, stop −30 % | -1.91 $ · 54 % (nec. 88 %) · t -6.2 · 84 | -1.77 $ · 50 % (nec. 89 %) · t -1.6 · 6 | -2.11 $ · 47 % (nec. 88 %) · t -4.2 · 30 | -5.13 $ · 0 % · t – · 2 | – | -1.07 $ · 71 % (nec. 90 %) · t -1.0 · 7 | -2.39 $ · 47 % (nec. 89 %) · t -6.0 · 53 | – |
| todo a +30 %, stop −20 % | -2.30 $ · 39 % (nec. 80 %) · t -7.1 · 84 | -2.26 $ · 17 % (nec. 74 %) · t -2.3 · 6 | -2.41 $ · 33 % (nec. 79 %) · t -4.6 · 30 | -5.13 $ · 0 % · t – · 2 | – | -1.61 $ · 57 % (nec. 83 %) · t -1.3 · 7 | -2.33 $ · 43 % (nec. 81 %) · t -5.5 · 53 | – |
| todo a +50 %, stop −30 % | -3.12 $ · 25 % (nec. 70 %) · t -9.2 · 84 | -1.70 $ · 33 % (nec. 64 %) · t -1.3 · 6 | -2.76 $ · 27 % (nec. 69 %) · t -4.8 · 30 | -5.13 $ · 0 % · t – · 2 | – | -3.11 $ · 29 % (nec. 73 %) · t -2.4 · 7 | -2.39 $ · 38 % (nec. 71 %) · t -4.9 · 53 | – |
| mitad a +30 %, resto a 2x o a 0 % | -3.14 $ · 17 % (nec. 77 %) · t -11.9 · 84 | -2.29 $ · 33 % (nec. 95 %) · t -2.3 · 6 | -3.10 $ · 17 % (nec. 76 %) · t -6.8 · 30 | -5.13 $ · 0 % · t – · 2 | – | -3.40 $ · 0 % · t -5.5 · 7 | -2.28 $ · 34 % (nec. 66 %) · t -4.7 · 53 | – |
| salir a los 30 min (stop −30 %) | -4.91 $ · 0 % · t -57.6 · 84 | -4.61 $ · 0 % · t -8.5 · 6 | -4.68 $ · 0 % · t -22.6 · 30 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -5.04 $ · 0 % · t -80.9 · 53 | – |
| mitad a 2x, resto trailing 40 % | -4.35 $ · 4 % (nec. 58 %) · t -20.2 · 84 | -2.72 $ · 17 % (nec. 57 %) · t -2.1 · 6 | -4.10 $ · 3 % (nec. 51 %) · t -10.5 · 30 | -5.13 $ · 0 % · t – · 2 | – | -5.14 $ · 0 % · t -446.3 · 7 | -3.51 $ · 4 % (nec. 52 %) · t -10.0 · 53 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
