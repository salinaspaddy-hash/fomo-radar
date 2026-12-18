# Prueba en papel del radar

Actualizado: 2026-12-18 17:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **235** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 235 | 9.8 % | 73 % | 10.6 % | -850.75 $ | -857.90 $ | -3.651 $ | -24.4 |
| Alertas de explosión | 164 | 9.8 % | 76 % | 11.0 % | -612.78 $ | -617.16 $ | -3.763 $ | -21.8 |
| Momentum | 65 | 7.7 % | 62 % | 10.8 % | -230.60 $ | -233.36 $ | -3.590 $ | -11.7 |
| Smart money | 6 | 33.3 % | 77 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ | -2.0 |
| Filtro ENTRAR YA | 23 | 13.0 % | 74 % | 13.0 % | -65.73 $ | -67.53 $ | -2.936 $ | -6.5 |
| Sin filtro ENTRAR YA | 212 | 9.4 % | 73 % | 10.4 % | -785.02 $ | -790.37 $ | -3.728 $ | -23.6 |
| Anti-scam (todas) | 144 | 13.2 % | 68 % | 12.5 % | -443.08 $ | -449.82 $ | -3.124 $ | -15.1 |
| **Anti-scam desde 17/12 17:00** | 125 | 11.2 % | 74 % | 12.0 % | -420.88 $ | -426.75 $ | -3.414 $ | -17.4 |
| Rechazadas por anti-scam | 91 | 4.4 % | 89 % | 7.7 % | -407.68 $ | -408.08 $ | -4.484 $ | -26.0 |
| **Anti-scam v2 desde 17/12 18:50** | 72 | 12.5 % | 72 % | 12.5 % | -240.47 $ | -244.44 $ | -3.395 $ | -12.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 106 | 5.7 % | 87 % | 10.4 % | -448.15 $ | -449.50 $ | -4.241 $ | -24.5 |

Cierres: liquidez desaparecida (rug): 135, stop -30 %: 82, cierre a las 24h: 9, TP hecho; resto al stop: 9

**Mejores:** CLANKER (+8.74 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 1 | 0.0 % | – | -1.94 $ | -2.04 $ | -2.039 $ | – |
| Azar + anti-scam v1 · plan | 1 | 0.0 % | – | -1.94 $ | -2.04 $ | -2.039 $ | – |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 0 | – | – | – | – | – | – |
| 20 holders + anti-scam v2 · plan | 0 | – | – | – | – | – | – |
| Control sin filtro · plan | 0 | – | – | – | – | – | – |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 6 · confluencia 104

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
| Confluencia anti-scam v2 · plan | 210 | 3.3 % | 54 % | -573.35 $ | -588.45 $ | -2.802 $ | -28.8 |
| Confluencia (3+ top) · plan | 249 | 3.2 % | 56 % | -685.75 $ | -703.33 $ | -2.825 $ | -32.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.67 $ · 5 % (nec. 66 %) · t -17.4 · 131 | -3.12 $ · 9 % (nec. 59 %) · t -8.4 · 55 | -3.72 $ · 4 % (nec. 39 %) · t -7.0 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| todo a +20 %, stop −30 % | -1.43 $ · 63 % (nec. 88 %) · t -6.0 · 131 | -1.06 $ · 67 % (nec. 88 %) · t -3.1 · 55 | -1.45 $ · 59 % (nec. 87 %) · t -2.8 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| todo a +30 %, stop −20 % | -1.77 $ · 49 % (nec. 80 %) · t -6.8 · 131 | -1.27 $ · 53 % (nec. 78 %) · t -3.3 · 55 | -1.87 $ · 41 % (nec. 78 %) · t -3.4 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| todo a +50 %, stop −30 % | -2.36 $ · 36 % (nec. 70 %) · t -7.9 · 131 | -1.68 $ · 42 % (nec. 68 %) · t -3.7 · 55 | -2.74 $ · 30 % (nec. 70 %) · t -4.3 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.31 $ · 29 % (nec. 68 %) · t -8.6 · 131 | -1.76 $ · 40 % (nec. 73 %) · t -4.4 · 55 | -2.44 $ · 26 % (nec. 66 %) · t -4.2 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| salir a los 30 min (stop −30 %) | -4.67 $ · 2 % (nec. 86 %) · t -39.4 · 131 | -4.16 $ · 5 % (nec. 85 %) · t -16.4 · 55 | -4.63 $ · 4 % (nec. 80 %) · t -16.4 · 27 | -5.13 $ · 0 % · t -367.2 · 6 | – | – | – | – |
| mitad a 2x, resto trailing 40 % | +1567.40 $ · 33 % (nec. 0 %) · t +1.0 · 9 | -1.18 $ · 25 % (nec. 70 %) · t -1.8 · 4 | – | – | – | – | – | – |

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
