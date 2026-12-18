# Prueba en papel del radar

Actualizado: 2026-12-18 18:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **259** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 259 | 8.9 % | 73 % | 10.0 % | -942.10 $ | -949.72 $ | -3.667 $ | -26.2 |
| Alertas de explosión | 181 | 8.8 % | 76 % | 10.5 % | -686.16 $ | -690.67 $ | -3.816 $ | -23.8 |
| Momentum | 71 | 7.0 % | 61 % | 9.9 % | -247.78 $ | -250.90 $ | -3.534 $ | -12.3 |
| Smart money | 7 | 28.6 % | 74 % | 0.0 % | -8.16 $ | -8.16 $ | -1.166 $ | -2.2 |
| Filtro ENTRAR YA | 25 | 12.0 % | 74 % | 12.0 % | -74.13 $ | -75.99 $ | -3.040 $ | -7.1 |
| Sin filtro ENTRAR YA | 234 | 8.5 % | 72 % | 9.8 % | -867.97 $ | -873.73 $ | -3.734 $ | -25.3 |
| Anti-scam (todas) | 154 | 12.3 % | 68 % | 12.3 % | -469.63 $ | -476.78 $ | -3.096 $ | -15.6 |
| **Anti-scam desde 17/12 17:00** | 135 | 10.4 % | 74 % | 11.9 % | -447.43 $ | -453.71 $ | -3.361 $ | -18.0 |
| Rechazadas por anti-scam | 105 | 3.8 % | 89 % | 6.7 % | -472.47 $ | -472.94 $ | -4.504 $ | -29.1 |
| **Anti-scam v2 desde 17/12 18:50** | 80 | 11.2 % | 72 % | 12.5 % | -265.82 $ | -270.07 $ | -3.376 $ | -13.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 120 | 5.0 % | 87 % | 9.2 % | -512.95 $ | -514.36 $ | -4.286 $ | -27.2 |

Cierres: liquidez desaparecida (rug): 150, stop -30 %: 89, cierre a las 24h: 11, TP hecho; resto al stop: 9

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
| 20 holders · plan | 3 | 0.0 % | – | -15.30 $ | -15.36 $ | -5.121 $ | -245.8 |
| 20 holders + anti-scam v2 · plan | 1 | 0.0 % | – | -5.10 $ | -5.16 $ | -5.162 $ | – |
| Control sin filtro · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 108

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 2 | 0.0 % | – | -0.77 $ | -0.89 $ | -0.446 $ | – |
| Copia top semanal · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Copia backtest+ · plan | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia backtest+ · espejo | 1 | 0.0 % | – | -0.21 $ | -0.34 $ | -0.339 $ | – |
| Copia resto del top · espejo | 1 | 0.0 % | – | -0.61 $ | -0.61 $ | -0.611 $ | – |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 2 | 0.0 % | – | -0.77 $ | -0.89 $ | -0.446 $ | – |
| Copia anti-scam v2 · espejo | 2 | 0.0 % | – | -0.82 $ | -0.95 $ | -0.475 $ | – |
| Confluencia anti-scam v2 · plan | 229 | 3.9 % | 54 % | -617.16 $ | -633.46 $ | -2.766 $ | -27.9 |
| Confluencia (3+ top) · plan | 272 | 4.0 % | 56 % | -735.65 $ | -754.61 $ | -2.774 $ | -30.7 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.44 $ · 6 % (nec. 66 %) · t -17.3 · 144 | -2.83 $ · 9 % (nec. 58 %) · t -8.9 · 67 | -3.47 $ · 3 % (nec. 37 %) · t -7.0 · 30 | -2.34 $ · 8 % (nec. 55 %) · t -5.6 · 24 | – | – | – | – |
| todo a +20 %, stop −30 % | -1.34 $ · 61 % (nec. 87 %) · t -6.1 · 144 | -1.02 $ · 63 % (nec. 86 %) · t -3.5 · 67 | -1.39 $ · 57 % (nec. 86 %) · t -2.9 · 30 | -1.76 $ · 38 % (nec. 85 %) · t -3.8 · 24 | – | – | – | – |
| todo a +30 %, stop −20 % | -1.64 $ · 47 % (nec. 79 %) · t -6.8 · 144 | -1.17 $ · 48 % (nec. 74 %) · t -3.7 · 67 | -1.80 $ · 37 % (nec. 76 %) · t -3.6 · 30 | -1.83 $ · 21 % (nec. 72 %) · t -4.1 · 24 | – | – | – | – |
| todo a +50 %, stop −30 % | -2.20 $ · 35 % (nec. 68 %) · t -8.0 · 144 | -1.58 $ · 37 % (nec. 64 %) · t -4.1 · 67 | -2.58 $ · 27 % (nec. 67 %) · t -4.5 · 30 | -1.71 $ · 25 % (nec. 60 %) · t -3.3 · 24 | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.15 $ · 29 % (nec. 68 %) · t -8.7 · 144 | -1.63 $ · 37 % (nec. 71 %) · t -4.8 · 67 | -2.31 $ · 23 % (nec. 64 %) · t -4.3 · 30 | -1.91 $ · 25 % (nec. 76 %) · t -4.1 · 24 | – | – | – | – |
| salir a los 30 min (stop −30 %) | -4.30 $ · 3 % (nec. 86 %) · t -29.8 · 144 | -3.57 $ · 7 % (nec. 85 %) · t -13.5 · 67 | -4.27 $ · 3 % (nec. 78 %) · t -13.1 · 30 | -1.96 $ · 12 % (nec. 46 %) · t -3.7 · 24 | – | – | – | – |
| mitad a 2x, resto trailing 40 % | +312.05 $ · 20 % (nec. 0 %) · t +1.0 · 45 | -0.71 $ · 25 % (nec. 39 %) · t -1.4 · 28 | -1.03 $ · 12 % (nec. 29 %) · t -1.1 · 8 | -1.48 $ · 11 % (nec. 37 %) · t -3.4 · 19 | – | – | – | – |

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
