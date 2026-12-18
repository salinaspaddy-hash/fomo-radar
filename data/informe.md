# Prueba en papel del radar

Actualizado: 2026-12-18 18:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **249** · abiertas: **26**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 249 | 9.2 % | 73 % | 10.4 % | -906.30 $ | -913.64 $ | -3.669 $ | -25.6 |
| Alertas de explosión | 175 | 9.1 % | 76 % | 10.9 % | -655.56 $ | -660.00 $ | -3.771 $ | -22.9 |
| Momentum | 68 | 7.4 % | 62 % | 10.3 % | -243.37 $ | -246.26 $ | -3.622 $ | -12.3 |
| Smart money | 6 | 33.3 % | 77 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ | -2.0 |
| Filtro ENTRAR YA | 25 | 12.0 % | 74 % | 12.0 % | -74.13 $ | -75.99 $ | -3.040 $ | -7.1 |
| Sin filtro ENTRAR YA | 224 | 8.9 % | 73 % | 10.3 % | -832.17 $ | -837.65 $ | -3.739 $ | -24.6 |
| Anti-scam (todas) | 149 | 12.8 % | 68 % | 12.8 % | -459.33 $ | -466.20 $ | -3.129 $ | -15.4 |
| **Anti-scam desde 17/12 17:00** | 130 | 10.8 % | 74 % | 12.3 % | -437.13 $ | -443.13 $ | -3.409 $ | -17.9 |
| Rechazadas por anti-scam | 100 | 4.0 % | 89 % | 7.0 % | -446.97 $ | -447.44 $ | -4.474 $ | -27.6 |
| **Anti-scam v2 desde 17/12 18:50** | 77 | 11.7 % | 72 % | 13.0 % | -256.72 $ | -260.82 $ | -3.387 $ | -13.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 115 | 5.2 % | 87 % | 9.6 % | -487.45 $ | -488.86 $ | -4.251 $ | -26.0 |

Cierres: liquidez desaparecida (rug): 144, stop -30 %: 87, cierre a las 24h: 9, TP hecho; resto al stop: 9

**Mejores:** CLANKER (+8.74 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 4 | 0.0 % | – | -17.33 $ | -17.62 $ | -4.405 $ | -5.6 |
| Azar + anti-scam v1 · plan | 4 | 0.0 % | – | -17.33 $ | -17.62 $ | -4.405 $ | -5.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1 | 0.0 % | – | -5.10 $ | -5.10 $ | -5.100 $ | – |
| 20 holders + anti-scam v2 · plan | 0 | – | – | – | – | – | – |
| Control sin filtro · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 5 · confluencia 101

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia top semanal · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Copia backtest+ · plan | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia backtest+ · espejo | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia resto del top · espejo | 1 | 0.0 % | – | -0.61 $ | -0.61 $ | -0.611 $ | – |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia anti-scam v2 · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Confluencia anti-scam v2 · plan | 225 | 4.0 % | 54 % | -602.97 $ | -618.95 $ | -2.751 $ | -27.5 |
| Confluencia (3+ top) · plan | 267 | 4.1 % | 56 % | -719.02 $ | -737.54 $ | -2.762 $ | -30.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.50 $ · 6 % (nec. 66 %) · t -17.2 · 140 | -2.91 $ · 10 % (nec. 59 %) · t -8.7 · 63 | -3.57 $ · 3 % (nec. 37 %) · t -7.1 · 29 | -3.16 $ · 8 % (nec. 75 %) · t -5.5 · 13 | – | – | – | – |
| todo a +20 %, stop −30 % | -1.37 $ · 61 % (nec. 87 %) · t -6.1 · 140 | -1.08 $ · 62 % (nec. 86 %) · t -3.5 · 63 | -1.45 $ · 55 % (nec. 86 %) · t -3.0 · 29 | -3.02 $ · 15 % (nec. 87 %) · t -5.0 · 13 | – | – | – | – |
| todo a +30 %, stop −20 % | -1.67 $ · 48 % (nec. 79 %) · t -6.8 · 140 | -1.21 $ · 49 % (nec. 76 %) · t -3.6 · 63 | -1.84 $ · 38 % (nec. 77 %) · t -3.6 · 29 | -2.95 $ · 8 % (nec. 77 %) · t -4.8 · 13 | – | – | – | – |
| todo a +50 %, stop −30 % | -2.21 $ · 36 % (nec. 69 %) · t -7.8 · 140 | -1.58 $ · 40 % (nec. 66 %) · t -3.9 · 63 | -2.65 $ · 28 % (nec. 68 %) · t -4.5 · 29 | -3.10 $ · 8 % (nec. 64 %) · t -5.1 · 13 | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.19 $ · 29 % (nec. 68 %) · t -8.7 · 140 | -1.66 $ · 38 % (nec. 72 %) · t -4.7 · 63 | -2.37 $ · 24 % (nec. 65 %) · t -4.3 · 29 | -2.92 $ · 8 % (nec. 56 %) · t -4.3 · 13 | – | – | – | – |
| salir a los 30 min (stop −30 %) | -4.41 $ · 3 % (nec. 85 %) · t -32.0 · 140 | -3.76 $ · 6 % (nec. 84 %) · t -14.4 · 63 | -4.40 $ · 3 % (nec. 79 %) · t -14.2 · 29 | -2.80 $ · 8 % (nec. 38 %) · t -3.3 · 13 | – | – | – | – |
| mitad a 2x, resto trailing 40 % | +360.48 $ · 23 % (nec. 0 %) · t +1.0 · 39 | -0.37 $ · 30 % (nec. 38 %) · t -0.6 · 23 | -1.09 $ · 14 % (nec. 31 %) · t -1.0 · 7 | -1.12 $ · 14 % (nec. 35 %) · t -1.4 · 7 | – | – | – | – |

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
