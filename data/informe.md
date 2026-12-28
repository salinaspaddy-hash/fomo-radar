# Prueba en papel del radar

Actualizado: 2026-12-28 08:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2245** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2245 | 13.3 % | 71 % | 15.4 % | -7769.85 $ | -7836.06 $ | -3.490 $ | -62.1 |
| Alertas de explosión | 1487 | 10.7 % | 73 % | 13.9 % | -5587.02 $ | -5628.64 $ | -3.785 $ | -61.6 |
| Momentum | 730 | 17.7 % | 66 % | 18.8 % | -2167.02 $ | -2191.14 $ | -3.002 $ | -26.3 |
| Smart money | 28 | 39.3 % | 60 % | 7.1 % | -15.81 $ | -16.28 $ | -0.581 $ | -1.6 |
| Filtro ENTRAR YA | 139 | 18.0 % | 53 % | 20.9 % | -287.41 $ | -299.57 $ | -2.155 $ | -7.6 |
| Sin filtro ENTRAR YA | 2106 | 13.0 % | 72 % | 15.1 % | -7482.44 $ | -7536.49 $ | -3.579 $ | -63.5 |
| Anti-scam (todas) | 765 | 16.5 % | 58 % | 16.2 % | -1855.84 $ | -1908.74 $ | -2.495 $ | -23.3 |
| **Anti-scam desde 17/12 17:00** | 746 | 16.2 % | 58 % | 16.2 % | -1833.64 $ | -1885.67 $ | -2.528 $ | -23.5 |
| Rechazadas por anti-scam | 1480 | 11.7 % | 79 % | 15.0 % | -5914.01 $ | -5927.32 $ | -4.005 $ | -66.0 |
| **Anti-scam v2 desde 17/12 18:50** | 520 | 15.6 % | 56 % | 14.8 % | -1243.14 $ | -1278.38 $ | -2.458 $ | -18.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 1665 | 12.6 % | 76 % | 15.9 % | -6363.03 $ | -6391.93 $ | -3.839 $ | -64.0 |

Cierres: liquidez desaparecida (rug): 1573, stop -30 %: 483, TP hecho; resto al stop: 100, cierre a las 24h: 89

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 293 | 13.0 % | 71 % | -939.94 $ | -961.39 $ | -3.281 $ | -22.7 |
| Azar + anti-scam v1 · plan | 269 | 14.1 % | 71 % | -827.53 $ | -848.17 $ | -3.153 $ | -20.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1000 | 19.5 % | 62 % | -2586.95 $ | -2621.58 $ | -2.622 $ | -24.0 |
| 20 holders + anti-scam v2 · plan | 423 | 16.3 % | 48 % | -859.07 $ | -885.57 $ | -2.094 $ | -12.5 |
| Control sin filtro · plan | 788 | 0.6 % | 34 % | -3281.94 $ | -3323.28 $ | -4.217 $ | -53.5 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 16 · confluencia 81

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 227 | 23.8 % | 39 % | -177.20 $ | -193.13 $ | -0.851 $ | -4.0 |
| Copia top semanal · espejo | 223 | 24.2 % | 38 % | -158.48 $ | -174.27 $ | -0.781 $ | -3.2 |
| Copia backtest+ · plan | 25 | 24.0 % | 25 % | -0.11 $ | -2.16 $ | -0.086 $ | -0.1 |
| Copia backtest+ · espejo | 25 | 20.0 % | 17 % | +10.83 $ | +8.69 $ | +0.348 $ | +0.3 |
| Copia resto del top · espejo | 198 | 24.7 % | 43 % | -169.31 $ | -182.97 $ | -0.924 $ | -4.1 |
| Copia con 2+ traders vigilados · plan | 12 | 33.3 % | 39 % | -3.39 $ | -3.94 $ | -0.328 $ | -0.3 |
| Copia anti-scam v2 · plan | 199 | 24.1 % | 39 % | -147.98 $ | -161.48 $ | -0.811 $ | -3.9 |
| Copia anti-scam v2 · espejo | 197 | 24.9 % | 39 % | -133.82 $ | -147.43 $ | -0.748 $ | -3.1 |
| Confluencia anti-scam v2 · plan | 2816 | 15.2 % | 33 % | -3751.85 $ | -3970.53 $ | -1.410 $ | -18.2 |
| Confluencia (3+ top) · plan | 3370 | 15.1 % | 34 % | -4735.25 $ | -4993.82 $ | -1.482 $ | -21.5 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Deestar (+10 %)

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
| plan actual (−30 %, mitad a 2x) | -3.10 $ · 8 % (nec. 65 %) · t -50.0 · 1621 | -1.59 $ · 18 % (nec. 55 %) · t -14.3 · 474 | -2.42 $ · 10 % (nec. 53 %) · t -19.6 · 507 | -1.04 $ · 16 % (nec. 36 %) · t -18.2 · 2111 | -0.85 $ · 24 % (nec. 45 %) · t -5.2 · 187 | -2.91 $ · 11 % (nec. 71 %) · t -19.7 · 244 | -2.36 $ · 10 % (nec. 58 %) · t -25.6 · 808 | -0.48 $ · 7 % (nec. 33 %) · t -3.8 · 67 |
| todo a +20 %, stop −30 % | -1.05 $ · 63 % (nec. 86 %) · t -17.7 · 1621 | -0.71 $ · 58 % (nec. 82 %) · t -9.0 · 474 | -0.82 $ · 64 % (nec. 85 %) · t -8.5 · 507 | -0.79 $ · 45 % (nec. 77 %) · t -25.6 · 2111 | -0.66 $ · 50 % (nec. 77 %) · t -6.7 · 187 | -1.01 $ · 62 % (nec. 87 %) · t -7.1 · 244 | -1.40 $ · 47 % (nec. 84 %) · t -16.6 · 808 | -0.50 $ · 10 % (nec. 55 %) · t -4.4 · 67 |
| todo a +30 %, stop −20 % | -1.30 $ · 48 % (nec. 76 %) · t -19.6 · 1621 | -0.75 $ · 41 % (nec. 66 %) · t -9.1 · 474 | -0.87 $ · 51 % (nec. 73 %) · t -8.2 · 507 | -0.76 $ · 30 % (nec. 59 %) · t -25.4 · 2111 | -0.69 $ · 29 % (nec. 58 %) · t -7.9 · 187 | -1.18 $ · 47 % (nec. 76 %) · t -7.5 · 244 | -1.37 $ · 40 % (nec. 74 %) · t -15.3 · 808 | -0.49 $ · 9 % (nec. 46 %) · t -4.3 · 67 |
| todo a +50 %, stop −30 % | -1.83 $ · 37 % (nec. 67 %) · t -23.3 · 1621 | -0.79 $ · 38 % (nec. 56 %) · t -7.2 · 474 | -1.18 $ · 42 % (nec. 64 %) · t -8.7 · 507 | -0.86 $ · 27 % (nec. 49 %) · t -21.4 · 2111 | -0.60 $ · 35 % (nec. 51 %) · t -4.4 · 187 | -1.54 $ · 37 % (nec. 66 %) · t -8.3 · 244 | -1.51 $ · 35 % (nec. 64 %) · t -14.5 · 808 | -0.45 $ · 9 % (nec. 32 %) · t -3.4 · 67 |
| mitad a +30 %, resto a 2x o a 0 % | -1.83 $ · 31 % (nec. 68 %) · t -27.1 · 1621 | -0.90 $ · 44 % (nec. 70 %) · t -9.2 · 474 | -1.15 $ · 40 % (nec. 64 %) · t -9.4 · 507 | -0.85 $ · 36 % (nec. 67 %) · t -23.3 · 2111 | -0.72 $ · 41 % (nec. 66 %) · t -5.9 · 187 | -1.88 $ · 30 % (nec. 75 %) · t -12.4 · 244 | -1.45 $ · 33 % (nec. 63 %) · t -14.4 · 808 | -0.45 $ · 9 % (nec. 31 %) · t -3.3 · 67 |
| salir a los 30 min (stop −30 %) | -3.24 $ · 7 % (nec. 35 %) · t -9.3 · 1621 | -1.51 $ · 16 % (nec. 42 %) · t -10.5 · 474 | -3.20 $ · 8 % (nec. 49 %) · t -22.6 · 507 | -0.84 $ · 16 % (nec. 32 %) · t -12.1 · 2111 | -0.56 $ · 26 % (nec. 45 %) · t -4.0 · 187 | -3.00 $ · 10 % (nec. 82 %) · t -19.9 · 244 | -3.17 $ · 8 % (nec. 61 %) · t -33.5 · 808 | -0.50 $ · 1 % (nec. 74 %) · t -4.8 · 67 |
| mitad a 2x, resto trailing 40 % | -2.66 $ · 11 % (nec. 42 %) · t -14.2 · 1621 | -1.22 $ · 19 % (nec. 39 %) · t -9.3 · 474 | -2.11 $ · 14 % (nec. 44 %) · t -15.1 · 507 | -0.94 $ · 16 % (nec. 32 %) · t -16.6 · 2111 | -0.74 $ · 25 % (nec. 41 %) · t -4.6 · 187 | -2.85 $ · 11 % (nec. 64 %) · t -18.2 · 244 | -2.18 $ · 11 % (nec. 46 %) · t -20.3 · 808 | -0.44 $ · 7 % (nec. 25 %) · t -3.0 · 67 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
