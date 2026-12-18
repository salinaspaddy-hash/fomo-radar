# Prueba en papel del radar

Actualizado: 2026-12-18 16:06 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **225** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 225 | 9.3 % | 72 % | 10.2 % | -823.27 $ | -830.14 $ | -3.690 $ | -24.3 |
| Alertas de explosión | 156 | 9.0 % | 75 % | 10.3 % | -591.29 $ | -595.58 $ | -3.818 $ | -22.0 |
| Momentum | 63 | 7.9 % | 62 % | 11.1 % | -224.61 $ | -227.19 $ | -3.606 $ | -11.6 |
| Smart money | 6 | 33.3 % | 77 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ | -2.0 |
| Filtro ENTRAR YA | 23 | 13.0 % | 74 % | 13.0 % | -65.73 $ | -67.53 $ | -2.936 $ | -6.5 |
| Sin filtro ENTRAR YA | 202 | 8.9 % | 72 % | 9.9 % | -757.54 $ | -762.61 $ | -3.775 $ | -23.6 |
| Anti-scam (todas) | 141 | 12.8 % | 67 % | 12.8 % | -435.53 $ | -442.12 $ | -3.136 $ | -14.9 |
| **Anti-scam desde 17/12 17:00** | 123 | 11.4 % | 74 % | 12.2 % | -413.21 $ | -418.93 $ | -3.406 $ | -17.2 |
| Rechazadas por anti-scam | 84 | 3.6 % | 94 % | 6.0 % | -387.74 $ | -388.02 $ | -4.619 $ | -29.3 |
| **Anti-scam v2 desde 17/12 18:50** | 70 | 12.9 % | 73 % | 12.9 % | -232.81 $ | -236.62 $ | -3.380 $ | -12.2 |
| Rechazadas por v2 (desde 17/12 18:50) | 100 | 5.0 % | 90 % | 9.0 % | -429.10 $ | -430.45 $ | -4.304 $ | -25.6 |

Cierres: liquidez desaparecida (rug): 128, stop -30 %: 81, TP hecho; resto al stop: 9, cierre a las 24h: 7

**Mejores:** CLANKER (+8.74 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 0 | – | – | – | – | – | – |
| Azar + anti-scam v1 · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 6 · confluencia 100

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 0 | – | – | – | – | – | – |
| Copia top semanal · espejo | 1 | 0.0 % | – | -0.61 $ | -0.61 $ | -0.611 $ | – |
| Copia backtest+ · plan | 0 | – | – | – | – | – | – |
| Copia backtest+ · espejo | 0 | – | – | – | – | – | – |
| Copia resto del top · espejo | 1 | 0.0 % | – | -0.61 $ | -0.61 $ | -0.611 $ | – |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · espejo | 1 | 0.0 % | – | -0.61 $ | -0.61 $ | -0.611 $ | – |
| Confluencia anti-scam v2 · plan | 202 | 3.5 % | 54 % | -548.57 $ | -563.22 $ | -2.788 $ | -28.1 |
| Confluencia (3+ top) · plan | 241 | 3.3 % | 56 % | -660.97 $ | -678.11 $ | -2.814 $ | -31.7 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) |
|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.74 $ · 4 % (nec. 60 %) · t -17.8 · 125 | -3.23 $ · 6 % (nec. 49 %) · t -8.6 · 52 | -3.67 $ · 4 % (nec. 38 %) · t -6.7 · 26 | -5.13 $ · 0 % · t -367.2 · 6 | – | – |
| todo a +20 %, stop −30 % | -1.50 $ · 61 % (nec. 88 %) · t -6.1 · 125 | -1.04 $ · 67 % (nec. 88 %) · t -3.0 · 52 | -1.31 $ · 62 % (nec. 87 %) · t -2.5 · 26 | -5.13 $ · 0 % · t -367.2 · 6 | – | – |
| todo a +30 %, stop −20 % | -1.81 $ · 48 % (nec. 80 %) · t -6.8 · 125 | -1.24 $ · 54 % (nec. 78 %) · t -3.2 · 52 | -1.74 $ · 42 % (nec. 77 %) · t -3.1 · 26 | -5.13 $ · 0 % · t -367.2 · 6 | – | – |
| todo a +50 %, stop −30 % | -2.43 $ · 34 % (nec. 70 %) · t -8.1 · 125 | -1.76 $ · 40 % (nec. 68 %) · t -3.8 · 52 | -2.64 $ · 31 % (nec. 70 %) · t -4.1 · 26 | -5.13 $ · 0 % · t -367.2 · 6 | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.38 $ · 27 % (nec. 67 %) · t -8.8 · 125 | -1.77 $ · 38 % (nec. 72 %) · t -4.3 · 52 | -2.33 $ · 27 % (nec. 66 %) · t -3.9 · 26 | -5.13 $ · 0 % · t -367.2 · 6 | – | – |
| salir a los 30 min (stop −30 %) | -4.71 $ · 2 % (nec. 86 %) · t -40.6 · 125 | -4.27 $ · 6 % (nec. 85 %) · t -17.0 · 52 | -4.61 $ · 4 % (nec. 79 %) · t -15.7 · 26 | -5.13 $ · 0 % · t -367.2 · 6 | – | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) |
|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | – | – | – | – | – | – |
| todo a +20 %, stop −30 % | – | – | – | – | – | – |
| todo a +30 %, stop −20 % | – | – | – | – | – | – |
| todo a +50 %, stop −30 % | – | – | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | – | – | – | – | – | – |
| salir a los 30 min (stop −30 %) | – | – | – | – | – | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
