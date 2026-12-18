# Prueba en papel del radar

Actualizado: 2026-12-18 22:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **305** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 305 | 8.5 % | 71 % | 9.2 % | -1120.73 $ | -1130.46 $ | -3.706 $ | -28.4 |
| Alertas de explosión | 213 | 8.0 % | 76 % | 9.4 % | -824.23 $ | -829.93 $ | -3.896 $ | -27.3 |
| Momentum | 85 | 8.2 % | 57 % | 9.4 % | -288.34 $ | -292.37 $ | -3.440 $ | -12.0 |
| Smart money | 7 | 28.6 % | 74 % | 0.0 % | -8.16 $ | -8.16 $ | -1.166 $ | -2.2 |
| Filtro ENTRAR YA | 27 | 11.1 % | 73 % | 11.1 % | -77.82 $ | -79.79 $ | -2.955 $ | -7.4 |
| Sin filtro ENTRAR YA | 278 | 8.3 % | 70 % | 9.0 % | -1042.92 $ | -1050.68 $ | -3.779 $ | -27.6 |
| Anti-scam (todas) | 175 | 12.0 % | 65 % | 11.4 % | -532.17 $ | -541.04 $ | -3.092 $ | -16.1 |
| **Anti-scam desde 17/12 17:00** | 156 | 10.3 % | 69 % | 10.9 % | -509.97 $ | -517.98 $ | -3.320 $ | -17.9 |
| Rechazadas por anti-scam | 130 | 3.8 % | 89 % | 6.2 % | -588.56 $ | -589.42 $ | -4.534 $ | -33.6 |
| **Anti-scam v2 desde 17/12 18:50** | 97 | 10.3 % | 73 % | 10.3 % | -329.11 $ | -334.56 $ | -3.449 $ | -15.6 |
| Rechazadas por v2 (desde 17/12 18:50) | 148 | 5.4 % | 75 % | 8.8 % | -627.95 $ | -630.14 $ | -4.258 $ | -26.7 |

Cierres: liquidez desaparecida (rug): 180, stop -30 %: 100, cierre a las 24h: 15, TP hecho; resto al stop: 10

**Mejores:** CLANKER (+8.74 $, momentum), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CLANKER (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 6 | 0.0 % | – | -20.95 $ | -21.45 $ | -3.575 $ | -4.9 |
| Azar + anti-scam v1 · plan | 6 | 0.0 % | – | -20.95 $ | -21.45 $ | -3.575 $ | -4.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 16 | 12.5 % | 97 % | -59.69 $ | -60.24 $ | -3.765 $ | -7.7 |
| 20 holders + anti-scam v2 · plan | 9 | 0.0 % | – | -34.44 $ | -35.00 $ | -3.889 $ | -7.7 |
| Control sin filtro · plan | 1 | 0.0 % | – | -5.12 $ | -5.19 $ | -5.186 $ | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 110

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
| Confluencia anti-scam v2 · plan | 272 | 6.2 % | 39 % | -646.66 $ | -666.34 $ | -2.450 $ | -16.1 |
| Confluencia (3+ top) · plan | 320 | 5.9 % | 41 % | -782.47 $ | -805.07 $ | -2.516 $ | -18.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): crypto1000x (+20 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.06 $ · 8 % (nec. 64 %) · t -15.8 · 163 | -2.26 $ · 12 % (nec. 57 %) · t -8.5 · 90 | -2.60 $ · 12 % (nec. 53 %) · t -5.5 · 40 | -1.73 $ · 8 % (nec. 45 %) · t -8.9 · 72 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +20 %, stop −30 % | -1.18 $ · 61 % (nec. 87 %) · t -6.1 · 163 | -0.80 $ · 63 % (nec. 84 %) · t -3.6 · 90 | -1.02 $ · 60 % (nec. 85 %) · t -2.8 · 40 | -1.16 $ · 39 % (nec. 80 %) · t -5.9 · 72 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +30 %, stop −20 % | -1.44 $ · 47 % (nec. 77 %) · t -6.7 · 163 | -0.88 $ · 49 % (nec. 72 %) · t -3.6 · 90 | -1.27 $ · 42 % (nec. 74 %) · t -3.2 · 40 | -1.08 $ · 25 % (nec. 63 %) · t -5.7 · 72 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| todo a +50 %, stop −30 % | -2.05 $ · 33 % (nec. 67 %) · t -8.4 · 163 | -1.36 $ · 34 % (nec. 61 %) · t -4.6 · 90 | -1.99 $ · 30 % (nec. 66 %) · t -4.2 · 40 | -1.13 $ · 25 % (nec. 52 %) · t -4.7 · 72 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -1.91 $ · 34 % (nec. 72 %) · t -8.6 · 163 | -1.25 $ · 44 % (nec. 75 %) · t -4.7 · 90 | -1.75 $ · 32 % (nec. 70 %) · t -4.1 · 40 | -1.33 $ · 28 % (nec. 74 %) · t -6.6 · 72 | -0.36 $ · 0 % · t – · 1 | – | – | – |
| salir a los 30 min (stop −30 %) | -3.74 $ · 6 % (nec. 75 %) · t -21.8 · 163 | -2.77 $ · 11 % (nec. 71 %) · t -10.7 · 90 | -3.21 $ · 8 % (nec. 55 %) · t -7.7 · 40 | -1.47 $ · 12 % (nec. 45 %) · t -6.4 · 72 | -0.04 $ · 0 % · t – · 1 | – | – | – |
| mitad a 2x, resto trailing 40 % | +105.27 $ · 14 % (nec. 0 %) · t +1.0 · 131 | -1.78 $ · 19 % (nec. 47 %) · t -5.4 · 86 | -1.75 $ · 19 % (nec. 48 %) · t -3.2 · 31 | -1.55 $ · 8 % (nec. 34 %) · t -6.8 · 71 | -0.36 $ · 0 % · t – · 1 | – | – | – |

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
