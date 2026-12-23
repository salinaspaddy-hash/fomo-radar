# Prueba en papel del radar

Actualizado: 2026-12-23 20:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1359** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1359 | 11.6 % | 70 % | 13.5 % | -4826.40 $ | -4867.28 $ | -3.582 $ | -51.9 |
| Alertas de explosión | 884 | 9.0 % | 73 % | 12.1 % | -3407.85 $ | -3432.50 $ | -3.883 $ | -50.9 |
| Momentum | 461 | 15.8 % | 66 % | 16.5 % | -1403.48 $ | -1419.50 $ | -3.079 $ | -22.6 |
| Smart money | 14 | 35.7 % | 74 % | 0.0 % | -15.07 $ | -15.28 $ | -1.091 $ | -2.3 |
| Filtro ENTRAR YA | 87 | 17.2 % | 50 % | 18.4 % | -189.52 $ | -197.10 $ | -2.266 $ | -5.5 |
| Sin filtro ENTRAR YA | 1272 | 11.2 % | 73 % | 13.1 % | -4636.88 $ | -4670.18 $ | -3.672 $ | -54.3 |
| Anti-scam (todas) | 516 | 15.3 % | 60 % | 14.5 % | -1337.36 $ | -1370.91 $ | -2.657 $ | -20.9 |
| **Anti-scam desde 17/12 17:00** | 497 | 14.9 % | 60 % | 14.5 % | -1315.17 $ | -1347.84 $ | -2.712 $ | -21.2 |
| Rechazadas por anti-scam | 843 | 9.4 % | 80 % | 12.8 % | -3489.04 $ | -3496.37 $ | -4.148 $ | -56.6 |
| **Anti-scam v2 desde 17/12 18:50** | 352 | 15.3 % | 60 % | 13.9 % | -899.65 $ | -922.77 $ | -2.622 $ | -16.9 |
| Rechazadas por v2 (desde 17/12 18:50) | 947 | 10.1 % | 76 % | 13.6 % | -3763.07 $ | -3778.76 $ | -3.990 $ | -54.2 |

Cierres: liquidez desaparecida (rug): 937, stop -30 %: 311, TP hecho; resto al stop: 57, cierre a las 24h: 54

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 160 | 15.0 % | 69 % | -490.00 $ | -501.78 $ | -3.136 $ | -14.8 |
| Azar + anti-scam v1 · plan | 143 | 16.8 % | 68 % | -408.33 $ | -419.61 $ | -2.934 $ | -12.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 635 | 19.2 % | 64 % | -1739.18 $ | -1758.35 $ | -2.769 $ | -20.7 |
| 20 holders + anti-scam v2 · plan | 254 | 17.7 % | 50 % | -527.58 $ | -542.18 $ | -2.135 $ | -9.8 |
| Control sin filtro · plan | 376 | 0.3 % | 97 % | -1525.01 $ | -1546.36 $ | -4.113 $ | -41.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 6 · confluencia 137

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 107 | 24.3 % | 36 % | -63.14 $ | -72.00 $ | -0.673 $ | -2.0 |
| Copia top semanal · espejo | 103 | 21.4 % | 37 % | -77.15 $ | -85.44 $ | -0.830 $ | -2.5 |
| Copia backtest+ · plan | 4 | 0.0 % | – | -6.04 $ | -6.47 $ | -1.618 $ | -2.7 |
| Copia backtest+ · espejo | 3 | 0.0 % | – | -1.18 $ | -1.55 $ | -0.515 $ | -2.4 |
| Copia resto del top · espejo | 100 | 22.0 % | 38 % | -75.97 $ | -83.90 $ | -0.839 $ | -2.5 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 93 | 23.7 % | 37 % | -61.61 $ | -68.82 $ | -0.740 $ | -2.4 |
| Copia anti-scam v2 · espejo | 91 | 19.8 % | 39 % | -81.47 $ | -88.30 $ | -0.970 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 1647 | 15.5 % | 33 % | -2234.26 $ | -2359.78 $ | -1.433 $ | -13.8 |
| Confluencia (3+ top) · plan | 1938 | 15.1 % | 34 % | -2782.87 $ | -2929.37 $ | -1.512 $ | -16.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 13. Con backtest positivo (copia a 60 s, 7 días): Crypton_on_x (+5 %), TermiApes (+18 %), Js2112 (+7 %)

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
| plan actual (−30 %, mitad a 2x) | -3.35 $ · 7 % (nec. 68 %) · t -39.4 · 804 | -1.76 $ · 19 % (nec. 58 %) · t -10.0 · 224 | -2.66 $ · 9 % (nec. 57 %) · t -16.0 · 275 | -0.99 $ · 18 % (nec. 36 %) · t -10.7 · 912 | -0.99 $ · 20 % (nec. 44 %) · t -4.5 · 84 | -2.95 $ · 13 % (nec. 70 %) · t -13.1 · 124 | -2.63 $ · 8 % (nec. 64 %) · t -23.4 · 493 | -0.51 $ · 8 % (nec. 47 %) · t -3.4 · 39 |
| todo a +20 %, stop −30 % | -1.32 $ · 59 % (nec. 87 %) · t -14.8 · 804 | -0.84 $ · 56 % (nec. 82 %) · t -6.9 · 224 | -0.86 $ · 64 % (nec. 85 %) · t -6.4 · 275 | -0.77 $ · 47 % (nec. 78 %) · t -16.0 · 912 | -0.74 $ · 46 % (nec. 77 %) · t -5.2 · 84 | -0.96 $ · 65 % (nec. 88 %) · t -4.7 · 124 | -1.60 $ · 45 % (nec. 85 %) · t -14.4 · 493 | -0.48 $ · 10 % (nec. 57 %) · t -3.4 · 39 |
| todo a +30 %, stop −20 % | -1.57 $ · 46 % (nec. 78 %) · t -16.0 · 804 | -0.89 $ · 41 % (nec. 68 %) · t -6.7 · 224 | -0.97 $ · 51 % (nec. 74 %) · t -6.4 · 275 | -0.81 $ · 29 % (nec. 60 %) · t -17.3 · 912 | -0.69 $ · 30 % (nec. 58 %) · t -5.3 · 84 | -1.03 $ · 55 % (nec. 78 %) · t -4.5 · 124 | -1.56 $ · 39 % (nec. 75 %) · t -13.2 · 493 | -0.51 $ · 8 % (nec. 60 %) · t -3.7 · 39 |
| todo a +50 %, stop −30 % | -2.05 $ · 35 % (nec. 67 %) · t -18.1 · 804 | -0.98 $ · 36 % (nec. 58 %) · t -5.9 · 224 | -1.25 $ · 43 % (nec. 64 %) · t -6.6 · 275 | -0.88 $ · 27 % (nec. 50 %) · t -14.0 · 912 | -0.78 $ · 30 % (nec. 52 %) · t -4.2 · 84 | -1.40 $ · 44 % (nec. 68 %) · t -5.1 · 124 | -1.73 $ · 33 % (nec. 65 %) · t -12.7 · 493 | -0.51 $ · 8 % (nec. 46 %) · t -3.4 · 39 |
| mitad a +30 %, resto a 2x o a 0 % | -2.10 $ · 29 % (nec. 70 %) · t -21.5 · 804 | -1.10 $ · 42 % (nec. 72 %) · t -7.4 · 224 | -1.31 $ · 38 % (nec. 65 %) · t -7.8 · 275 | -0.83 $ · 37 % (nec. 65 %) · t -14.3 · 912 | -0.80 $ · 39 % (nec. 70 %) · t -4.8 · 84 | -1.76 $ · 32 % (nec. 71 %) · t -7.7 · 124 | -1.65 $ · 31 % (nec. 63 %) · t -12.6 · 493 | -0.49 $ · 8 % (nec. 39 %) · t -3.1 · 39 |
| salir a los 30 min (stop −30 %) | -3.85 $ · 5 % (nec. 54 %) · t -41.8 · 804 | -1.65 $ · 14 % (nec. 40 %) · t -7.0 · 224 | -3.35 $ · 6 % (nec. 45 %) · t -16.9 · 275 | -0.73 $ · 17 % (nec. 30 %) · t -5.7 · 912 | -0.56 $ · 27 % (nec. 49 %) · t -3.2 · 84 | -3.31 $ · 9 % (nec. 82 %) · t -15.7 · 124 | -3.49 $ · 6 % (nec. 72 %) · t -33.9 · 493 | -0.48 $ · 0 % · t -3.8 · 39 |
| mitad a 2x, resto trailing 40 % | -3.10 $ · 9 % (nec. 49 %) · t -29.2 · 804 | -1.36 $ · 20 % (nec. 41 %) · t -6.6 · 224 | -2.35 $ · 12 % (nec. 44 %) · t -12.3 · 275 | -0.89 $ · 18 % (nec. 33 %) · t -9.7 · 912 | -0.95 $ · 20 % (nec. 42 %) · t -4.4 · 84 | -2.91 $ · 13 % (nec. 67 %) · t -12.8 · 124 | -2.46 $ · 10 % (nec. 50 %) · t -19.1 · 493 | -0.49 $ · 8 % (nec. 41 %) · t -3.2 · 39 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
