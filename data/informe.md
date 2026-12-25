# Prueba en papel del radar

Actualizado: 2026-12-25 18:32 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1776** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1776 | 12.3 % | 70 % | 14.0 % | -6276.54 $ | -6329.83 $ | -3.564 $ | -58.5 |
| Alertas de explosión | 1156 | 9.9 % | 72 % | 12.8 % | -4393.67 $ | -4426.95 $ | -3.830 $ | -55.4 |
| Momentum | 597 | 15.7 % | 68 % | 16.6 % | -1868.02 $ | -1887.68 $ | -3.162 $ | -27.1 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 119 | 18.5 % | 52 % | 21.8 % | -243.83 $ | -254.31 $ | -2.137 $ | -6.6 |
| Sin filtro ENTRAR YA | 1657 | 11.8 % | 72 % | 13.5 % | -6032.72 $ | -6075.52 $ | -3.667 $ | -60.8 |
| Anti-scam (todas) | 646 | 15.5 % | 59 % | 15.3 % | -1654.49 $ | -1697.51 $ | -2.628 $ | -23.4 |
| **Anti-scam desde 17/12 17:00** | 627 | 15.2 % | 60 % | 15.3 % | -1632.29 $ | -1674.44 $ | -2.671 $ | -23.7 |
| Rechazadas por anti-scam | 1130 | 10.4 % | 79 % | 13.3 % | -4622.05 $ | -4632.32 $ | -4.099 $ | -61.9 |
| **Anti-scam v2 desde 17/12 18:50** | 443 | 14.9 % | 60 % | 14.4 % | -1125.37 $ | -1154.65 $ | -2.606 $ | -19.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 1273 | 11.3 % | 75 % | 14.1 % | -4987.50 $ | -5009.43 $ | -3.935 $ | -59.3 |

Cierres: liquidez desaparecida (rug): 1232, stop -30 %: 402, TP hecho; resto al stop: 75, cierre a las 24h: 67

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 218 | 13.3 % | 71 % | -691.16 $ | -707.19 $ | -3.244 $ | -19.1 |
| Azar + anti-scam v1 · plan | 197 | 14.7 % | 70 % | -594.05 $ | -609.33 $ | -3.093 $ | -17.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 823 | 18.7 % | 65 % | -2238.84 $ | -2265.41 $ | -2.753 $ | -24.3 |
| 20 holders + anti-scam v2 · plan | 345 | 16.2 % | 51 % | -726.47 $ | -747.03 $ | -2.165 $ | -12.2 |
| Control sin filtro · plan | 548 | 0.5 % | 31 % | -2228.77 $ | -2258.36 $ | -4.121 $ | -42.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 18 · confluencia 81

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 137 | 23.4 % | 37 % | -99.58 $ | -110.84 $ | -0.809 $ | -2.9 |
| Copia top semanal · espejo | 137 | 20.4 % | 38 % | -121.38 $ | -132.12 $ | -0.964 $ | -3.4 |
| Copia backtest+ · plan | 8 | 0.0 % | – | -12.84 $ | -13.59 $ | -1.699 $ | -4.8 |
| Copia backtest+ · espejo | 8 | 12.5 % | 38 % | -7.03 $ | -7.69 $ | -0.961 $ | -1.4 |
| Copia resto del top · espejo | 129 | 20.9 % | 38 % | -114.35 $ | -124.43 $ | -0.965 $ | -3.3 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 119 | 21.8 % | 39 % | -101.92 $ | -111.17 $ | -0.934 $ | -3.7 |
| Copia anti-scam v2 · espejo | 119 | 19.3 % | 42 % | -122.94 $ | -131.74 $ | -1.107 $ | -4.5 |
| Confluencia anti-scam v2 · plan | 2226 | 15.5 % | 32 % | -2893.14 $ | -3064.22 $ | -1.377 $ | -15.4 |
| Confluencia (3+ top) · plan | 2643 | 15.3 % | 12 % | +2230.78 $ | +1955.59 $ | +0.740 $ | +0.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 15. Con backtest positivo (copia a 60 s, 7 días): Manmemes (+14 %), TermiApes (+14 %), MINHxDYNASTY (+6 %)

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
| plan actual (−30 %, mitad a 2x) | -3.24 $ · 7 % (nec. 67 %) · t -45.8 · 1166 | -1.73 $ · 18 % (nec. 58 %) · t -13.2 · 343 | -2.62 $ · 9 % (nec. 57 %) · t -19.3 · 390 | -0.98 $ · 17 % (nec. 36 %) · t -13.9 · 1537 | -1.06 $ · 19 % (nec. 46 %) · t -5.9 · 108 | -2.98 $ · 12 % (nec. 71 %) · t -16.3 · 172 | -2.53 $ · 9 % (nec. 64 %) · t -25.8 · 647 | -0.43 $ · 8 % (nec. 35 %) · t -3.6 · 53 |
| todo a +20 %, stop −30 % | -1.21 $ · 60 % (nec. 87 %) · t -16.8 · 1166 | -0.82 $ · 55 % (nec. 82 %) · t -8.5 · 343 | -0.97 $ · 62 % (nec. 85 %) · t -8.5 · 390 | -0.79 $ · 45 % (nec. 77 %) · t -21.6 · 1537 | -0.83 $ · 43 % (nec. 77 %) · t -6.8 · 108 | -0.96 $ · 65 % (nec. 87 %) · t -5.5 · 172 | -1.56 $ · 44 % (nec. 84 %) · t -16.3 · 647 | -0.41 $ · 11 % (nec. 52 %) · t -3.9 · 53 |
| todo a +30 %, stop −20 % | -1.45 $ · 46 % (nec. 77 %) · t -18.2 · 1166 | -0.88 $ · 39 % (nec. 67 %) · t -8.5 · 343 | -1.02 $ · 50 % (nec. 74 %) · t -8.1 · 390 | -0.78 $ · 29 % (nec. 59 %) · t -22.1 · 1537 | -0.76 $ · 27 % (nec. 58 %) · t -6.9 · 108 | -1.08 $ · 52 % (nec. 77 %) · t -5.6 · 172 | -1.53 $ · 37 % (nec. 75 %) · t -15.0 · 647 | -0.43 $ · 9 % (nec. 45 %) · t -3.9 · 53 |
| todo a +50 %, stop −30 % | -1.95 $ · 35 % (nec. 67 %) · t -20.8 · 1166 | -0.92 $ · 36 % (nec. 57 %) · t -6.9 · 343 | -1.31 $ · 41 % (nec. 64 %) · t -8.3 · 390 | -0.86 $ · 27 % (nec. 49 %) · t -18.2 · 1537 | -0.82 $ · 29 % (nec. 52 %) · t -5.0 · 108 | -1.47 $ · 41 % (nec. 68 %) · t -6.4 · 172 | -1.70 $ · 32 % (nec. 65 %) · t -14.6 · 647 | -0.38 $ · 9 % (nec. 31 %) · t -3.0 · 53 |
| mitad a +30 %, resto a 2x o a 0 % | -1.99 $ · 29 % (nec. 69 %) · t -24.8 · 1166 | -1.05 $ · 41 % (nec. 71 %) · t -8.9 · 343 | -1.34 $ · 38 % (nec. 65 %) · t -9.5 · 390 | -0.84 $ · 36 % (nec. 65 %) · t -19.4 · 1537 | -0.83 $ · 36 % (nec. 66 %) · t -5.5 · 108 | -1.83 $ · 31 % (nec. 73 %) · t -9.8 · 172 | -1.61 $ · 30 % (nec. 62 %) · t -14.2 · 647 | -0.39 $ · 9 % (nec. 32 %) · t -3.0 · 53 |
| salir a los 30 min (stop −30 %) | -3.73 $ · 6 % (nec. 56 %) · t -49.4 · 1166 | -1.65 $ · 15 % (nec. 43 %) · t -9.4 · 343 | -3.34 $ · 7 % (nec. 51 %) · t -21.7 · 390 | -0.73 $ · 17 % (nec. 30 %) · t -8.3 · 1537 | -0.50 $ · 26 % (nec. 41 %) · t -2.6 · 108 | -3.18 $ · 10 % (nec. 83 %) · t -17.6 · 172 | -3.36 $ · 7 % (nec. 74 %) · t -37.0 · 647 | -0.45 $ · 0 % · t -4.8 · 53 |
| mitad a 2x, resto trailing 40 % | -2.99 $ · 10 % (nec. 50 %) · t -34.4 · 1166 | -1.32 $ · 20 % (nec. 41 %) · t -8.3 · 343 | -2.30 $ · 13 % (nec. 45 %) · t -14.6 · 390 | -0.89 $ · 17 % (nec. 33 %) · t -13.2 · 1537 | -0.90 $ · 20 % (nec. 40 %) · t -4.6 · 108 | -2.93 $ · 12 % (nec. 66 %) · t -15.4 · 172 | -2.38 $ · 10 % (nec. 51 %) · t -21.3 · 647 | -0.40 $ · 8 % (nec. 28 %) · t -3.1 · 53 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
