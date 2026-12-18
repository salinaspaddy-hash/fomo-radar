# Prueba en papel del radar

Actualizado: 2026-12-18 18:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **255** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 255 | 9.0 % | 73 % | 10.2 % | -928.87 $ | -936.39 $ | -3.672 $ | -26.0 |
| Alertas de explosión | 179 | 8.9 % | 76 % | 10.6 % | -675.96 $ | -680.47 $ | -3.801 $ | -23.5 |
| Momentum | 70 | 7.1 % | 61 % | 10.0 % | -245.54 $ | -248.55 $ | -3.551 $ | -12.2 |
| Smart money | 6 | 33.3 % | 77 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ | -2.0 |
| Filtro ENTRAR YA | 25 | 12.0 % | 74 % | 12.0 % | -74.13 $ | -75.99 $ | -3.040 $ | -7.1 |
| Sin filtro ENTRAR YA | 230 | 8.7 % | 72 % | 10.0 % | -854.74 $ | -860.40 $ | -3.741 $ | -25.1 |
| Anti-scam (todas) | 152 | 12.5 % | 68 % | 12.5 % | -466.60 $ | -473.65 $ | -3.116 $ | -15.6 |
| **Anti-scam desde 17/12 17:00** | 133 | 10.5 % | 74 % | 12.0 % | -444.40 $ | -450.58 $ | -3.388 $ | -17.9 |
| Rechazadas por anti-scam | 103 | 3.9 % | 89 % | 6.8 % | -462.27 $ | -462.74 $ | -4.493 $ | -28.5 |
| **Anti-scam v2 desde 17/12 18:50** | 79 | 11.4 % | 72 % | 12.7 % | -263.57 $ | -267.73 $ | -3.389 $ | -13.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 118 | 5.1 % | 87 % | 9.3 % | -502.75 $ | -504.16 $ | -4.273 $ | -26.7 |

Cierres: liquidez desaparecida (rug): 148, stop -30 %: 88, cierre a las 24h: 10, TP hecho; resto al stop: 9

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
| 20 holders · plan | 2 | 0.0 % | – | -10.20 $ | -10.20 $ | -5.100 $ | – |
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
| Confluencia anti-scam v2 · plan | 227 | 4.0 % | 54 % | -613.17 $ | -629.27 $ | -2.772 $ | -27.7 |
| Confluencia (3+ top) · plan | 269 | 4.1 % | 56 % | -729.22 $ | -747.87 $ | -2.780 $ | -30.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.49 $ · 6 % (nec. 66 %) · t -17.3 · 141 | -2.89 $ · 9 % (nec. 59 %) · t -8.8 · 64 | -3.57 $ · 3 % (nec. 37 %) · t -7.1 · 29 | -2.52 $ · 11 % (nec. 58 %) · t -4.6 · 18 | – | – | – | – |
| todo a +20 %, stop −30 % | -1.36 $ · 61 % (nec. 87 %) · t -6.1 · 141 | -1.05 $ · 62 % (nec. 86 %) · t -3.5 · 64 | -1.45 $ · 55 % (nec. 86 %) · t -3.0 · 29 | -2.29 $ · 28 % (nec. 86 %) · t -4.2 · 18 | – | – | – | – |
| todo a +30 %, stop −20 % | -1.65 $ · 48 % (nec. 79 %) · t -6.7 · 141 | -1.17 $ · 50 % (nec. 76 %) · t -3.5 · 64 | -1.84 $ · 38 % (nec. 77 %) · t -3.6 · 29 | -2.38 $ · 11 % (nec. 72 %) · t -4.7 · 18 | – | – | – | – |
| todo a +50 %, stop −30 % | -2.21 $ · 35 % (nec. 69 %) · t -7.9 · 141 | -1.58 $ · 39 % (nec. 65 %) · t -4.0 · 64 | -2.65 $ · 28 % (nec. 68 %) · t -4.5 · 29 | -2.33 $ · 17 % (nec. 61 %) · t -4.0 · 18 | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.17 $ · 30 % (nec. 68 %) · t -8.6 · 141 | -1.64 $ · 39 % (nec. 72 %) · t -4.6 · 64 | -2.37 $ · 24 % (nec. 65 %) · t -4.3 · 29 | -2.29 $ · 17 % (nec. 65 %) · t -3.9 · 18 | – | – | – | – |
| salir a los 30 min (stop −30 %) | -4.37 $ · 4 % (nec. 87 %) · t -31.1 · 141 | -3.70 $ · 8 % (nec. 85 %) · t -13.9 · 64 | -4.40 $ · 3 % (nec. 79 %) · t -14.2 · 29 | -2.12 $ · 17 % (nec. 50 %) · t -3.0 · 18 | – | – | – | – |
| mitad a 2x, resto trailing 40 % | +334.44 $ · 21 % (nec. 0 %) · t +1.0 · 42 | -0.63 $ · 28 % (nec. 40 %) · t -1.1 · 25 | -1.09 $ · 14 % (nec. 31 %) · t -1.0 · 7 | -1.01 $ · 17 % (nec. 35 %) · t -1.7 · 12 | – | – | – | – |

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
