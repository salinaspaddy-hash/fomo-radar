# Prueba en papel del radar

Actualizado: 2026-12-19 02:20 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **350** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 350 | 8.0 % | 71 % | 8.3 % | -1304.33 $ | -1315.94 $ | -3.760 $ | -31.7 |
| Alertas de explosión | 243 | 7.4 % | 78 % | 8.6 % | -956.54 $ | -963.32 $ | -3.964 $ | -30.6 |
| Momentum | 98 | 8.2 % | 58 % | 8.2 % | -335.84 $ | -340.45 $ | -3.474 $ | -13.3 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 31 | 9.7 % | 73 % | 9.7 % | -92.46 $ | -94.76 $ | -3.057 $ | -8.4 |
| Sin filtro ENTRAR YA | 319 | 7.8 % | 71 % | 8.2 % | -1211.87 $ | -1221.18 $ | -3.828 $ | -30.6 |
| Anti-scam (todas) | 194 | 11.9 % | 66 % | 10.8 % | -592.05 $ | -602.43 $ | -3.105 $ | -17.3 |
| **Anti-scam desde 17/12 17:00** | 175 | 10.3 % | 70 % | 10.3 % | -569.85 $ | -579.36 $ | -3.311 $ | -19.1 |
| Rechazadas por anti-scam | 156 | 3.2 % | 89 % | 5.1 % | -712.29 $ | -713.51 $ | -4.574 $ | -39.2 |
| **Anti-scam v2 desde 17/12 18:50** | 115 | 10.4 % | 73 % | 9.6 % | -386.17 $ | -393.04 $ | -3.418 $ | -16.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 175 | 4.6 % | 75 % | 7.4 % | -754.49 $ | -757.14 $ | -4.327 $ | -31.2 |

Cierres: liquidez desaparecida (rug): 208, stop -30 %: 115, cierre a las 24h: 16, TP hecho; resto al stop: 11

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), EVE42 (+2.53 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts), e/opt (-5.22 $, momentum)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 9 | 0.0 % | – | -32.77 $ | -33.40 $ | -3.711 $ | -6.8 |
| Azar + anti-scam v1 · plan | 9 | 0.0 % | – | -32.77 $ | -33.40 $ | -3.711 $ | -6.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 32 | 25.0 % | 89 % | -100.94 $ | -101.63 $ | -3.176 $ | -7.2 |
| 20 holders + anti-scam v2 · plan | 11 | 0.0 % | – | -43.81 $ | -44.51 $ | -4.046 $ | -9.5 |
| Control sin filtro · plan | 2 | 0.0 % | – | -10.28 $ | -10.41 $ | -5.205 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 97

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 3 | 0.0 % | – | -1.60 $ | -1.84 $ | -0.614 $ | -3.4 |
| Copia top semanal · espejo | 3 | 0.0 % | – | -1.66 $ | -1.90 $ | -0.633 $ | -3.6 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 1 | 0.0 % | – | -0.61 $ | -0.61 $ | -0.611 $ | – |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 2 | 0.0 % | – | -0.77 $ | -0.89 $ | -0.446 $ | – |
| Copia anti-scam v2 · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Confluencia anti-scam v2 · plan | 330 | 8.5 % | 36 % | -696.88 $ | -721.83 $ | -2.187 $ | -13.5 |
| Confluencia (3+ top) · plan | 386 | 8.3 % | 32 % | -797.40 $ | -826.62 $ | -2.142 $ | -11.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.12 $ · 8 % (nec. 66 %) · t -17.3 · 178 | -2.12 $ · 13 % (nec. 58 %) · t -8.9 · 104 | -2.52 $ · 11 % (nec. 52 %) · t -6.0 · 45 | -1.41 $ · 10 % (nec. 37 %) · t -8.9 · 145 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.25 $ · 59 % (nec. 86 %) · t -6.8 · 178 | -0.76 $ · 62 % (nec. 84 %) · t -3.9 · 104 | -1.00 $ · 58 % (nec. 84 %) · t -3.1 · 45 | -1.02 $ · 38 % (nec. 78 %) · t -8.6 · 145 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.55 $ · 43 % (nec. 77 %) · t -7.7 · 178 | -0.83 $ · 47 % (nec. 70 %) · t -3.9 · 104 | -1.23 $ · 40 % (nec. 73 %) · t -3.5 · 45 | -0.91 $ · 25 % (nec. 60 %) · t -8.1 · 145 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.21 $ · 29 % (nec. 66 %) · t -9.8 · 178 | -1.21 $ · 36 % (nec. 60 %) · t -4.5 · 104 | -1.97 $ · 27 % (nec. 64 %) · t -4.8 · 45 | -0.98 $ · 24 % (nec. 49 %) · t -6.5 · 145 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.09 $ · 31 % (nec. 76 %) · t -10.6 · 178 | -1.14 $ · 45 % (nec. 74 %) · t -4.8 · 104 | -1.72 $ · 31 % (nec. 70 %) · t -4.5 · 45 | -1.14 $ · 30 % (nec. 72 %) · t -8.9 · 145 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -3.44 $ · 8 % (nec. 69 %) · t -19.0 · 178 | -2.47 $ · 12 % (nec. 61 %) · t -9.7 · 104 | -2.98 $ · 9 % (nec. 60 %) · t -7.7 · 45 | -1.03 $ · 12 % (nec. 28 %) · t -3.3 · 145 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | -2.59 $ · 13 % (nec. 52 %) · t -10.8 · 149 | -1.68 $ · 19 % (nec. 45 %) · t -5.6 · 102 | -1.94 $ · 16 % (nec. 48 %) · t -4.2 · 38 | -1.28 $ · 10 % (nec. 30 %) · t -7.4 · 144 | -0.36 $ · 0 % · t – · 1 | – | – | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | – | – | – | – | – | – | – | – |
| todo a +20 %, stop −30 % | – | – | – | – | – | – | – | – |
| todo a +30 %, stop −20 % | – | – | – | – | – | – | – | – |
| todo a +50 %, stop −30 % | – | – | – | – | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | – | – | – | – | – | – | – | – |
| salir a los 30 min (stop −30 %) | – | – | – | – | – | – | – | – |
| mitad a 2x, resto trailing 40 % | – | – | – | – | – | – | – | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
