# Prueba en papel del radar

Actualizado: 2026-12-26 00:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1827** · abiertas: **27**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1827 | 12.3 % | 71 % | 14.1 % | -6465.19 $ | -6520.63 $ | -3.569 $ | -59.5 |
| Alertas de explosión | 1194 | 10.0 % | 72 % | 12.9 % | -4533.05 $ | -4567.96 $ | -3.826 $ | -56.2 |
| Momentum | 610 | 15.7 % | 68 % | 16.6 % | -1917.29 $ | -1937.47 $ | -3.176 $ | -27.5 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 122 | 18.0 % | 52 % | 21.3 % | -255.84 $ | -266.55 $ | -2.185 $ | -6.9 |
| Sin filtro ENTRAR YA | 1705 | 11.9 % | 73 % | 13.5 % | -6209.35 $ | -6254.07 $ | -3.668 $ | -61.7 |
| Anti-scam (todas) | 665 | 15.5 % | 60 % | 15.3 % | -1716.02 $ | -1760.52 $ | -2.647 $ | -24.0 |
| **Anti-scam desde 17/12 17:00** | 646 | 15.2 % | 60 % | 15.3 % | -1693.82 $ | -1737.45 $ | -2.690 $ | -24.3 |
| Rechazadas por anti-scam | 1162 | 10.5 % | 79 % | 13.3 % | -4749.17 $ | -4760.11 $ | -4.096 $ | -62.8 |
| **Anti-scam v2 desde 17/12 18:50** | 457 | 14.9 % | 60 % | 14.4 % | -1172.87 $ | -1203.17 $ | -2.633 $ | -20.0 |
| Rechazadas por v2 (desde 17/12 18:50) | 1310 | 11.4 % | 75 % | 14.2 % | -5128.65 $ | -5151.71 $ | -3.933 $ | -60.2 |

Cierres: liquidez desaparecida (rug): 1272, stop -30 %: 412, TP hecho; resto al stop: 76, cierre a las 24h: 67

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 228 | 13.2 % | 72 % | -724.65 $ | -741.36 $ | -3.252 $ | -19.7 |
| Azar + anti-scam v1 · plan | 207 | 14.5 % | 71 % | -627.54 $ | -643.50 $ | -3.109 $ | -17.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 844 | 18.7 % | 65 % | -2295.64 $ | -2323.25 $ | -2.753 $ | -24.7 |
| 20 holders + anti-scam v2 · plan | 356 | 16.0 % | 51 % | -759.26 $ | -780.62 $ | -2.193 $ | -12.6 |
| Control sin filtro · plan | 573 | 0.5 % | 31 % | -2341.37 $ | -2372.15 $ | -4.140 $ | -43.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 16 · confluencia 74

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 146 | 23.3 % | 38 % | -108.48 $ | -120.10 $ | -0.823 $ | -3.2 |
| Copia top semanal · espejo | 143 | 21.0 % | 37 % | -114.27 $ | -125.37 $ | -0.877 $ | -3.1 |
| Copia backtest+ · plan | 9 | 11.1 % | 47 % | -10.92 $ | -11.68 $ | -1.298 $ | -2.5 |
| Copia backtest+ · espejo | 8 | 12.5 % | 38 % | -7.03 $ | -7.69 $ | -0.961 $ | -1.4 |
| Copia resto del top · espejo | 135 | 21.5 % | 37 % | -107.24 $ | -117.69 $ | -0.872 $ | -3.0 |
| Copia con 2+ traders vigilados · plan | 3 | 66.7 % | 28 % | +7.68 $ | +7.53 $ | +2.512 $ | +0.9 |
| Copia anti-scam v2 · plan | 128 | 21.9 % | 40 % | -110.81 $ | -120.43 $ | -0.941 $ | -3.9 |
| Copia anti-scam v2 · espejo | 125 | 20.0 % | 40 % | -115.83 $ | -125.00 $ | -1.000 $ | -3.9 |
| Confluencia anti-scam v2 · plan | 2277 | 15.6 % | 32 % | -2974.16 $ | -3149.02 $ | -1.383 $ | -15.8 |
| Confluencia (3+ top) · plan | 2708 | 15.4 % | 12 % | +2134.31 $ | +1854.38 $ | +0.685 $ | +0.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 19. Con backtest positivo (copia a 60 s, 7 días): MINHxDYNASTY (+6 %)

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
| plan actual (−30 %, mitad a 2x) | -3.23 $ · 7 % (nec. 68 %) · t -46.8 · 1216 | -1.75 $ · 18 % (nec. 58 %) · t -13.9 · 363 | -2.62 $ · 8 % (nec. 57 %) · t -19.7 · 400 | -0.99 $ · 17 % (nec. 36 %) · t -14.6 · 1603 | -1.00 $ · 21 % (nec. 48 %) · t -5.9 · 117 | -2.96 $ · 12 % (nec. 72 %) · t -16.7 · 179 | -2.52 $ · 9 % (nec. 63 %) · t -25.7 · 662 | -0.52 $ · 7 % (nec. 39 %) · t -3.5 · 54 |
| todo a +20 %, stop −30 % | -1.19 $ · 61 % (nec. 87 %) · t -16.9 · 1216 | -0.81 $ · 56 % (nec. 82 %) · t -8.7 · 363 | -0.95 $ · 62 % (nec. 85 %) · t -8.4 · 400 | -0.79 $ · 45 % (nec. 77 %) · t -22.1 · 1603 | -0.79 $ · 44 % (nec. 77 %) · t -6.8 · 117 | -0.94 $ · 66 % (nec. 88 %) · t -5.5 · 179 | -1.54 $ · 45 % (nec. 84 %) · t -16.2 · 662 | -0.50 $ · 11 % (nec. 56 %) · t -3.7 · 54 |
| todo a +30 %, stop −20 % | -1.44 $ · 47 % (nec. 77 %) · t -18.4 · 1216 | -0.86 $ · 40 % (nec. 67 %) · t -8.6 · 363 | -1.01 $ · 50 % (nec. 74 %) · t -8.1 · 400 | -0.78 $ · 29 % (nec. 59 %) · t -22.5 · 1603 | -0.70 $ · 29 % (nec. 58 %) · t -6.5 · 117 | -1.06 $ · 52 % (nec. 77 %) · t -5.7 · 179 | -1.51 $ · 38 % (nec. 75 %) · t -15.1 · 662 | -0.51 $ · 9 % (nec. 49 %) · t -3.7 · 54 |
| todo a +50 %, stop −30 % | -1.94 $ · 35 % (nec. 67 %) · t -21.2 · 1216 | -0.92 $ · 36 % (nec. 57 %) · t -7.1 · 363 | -1.32 $ · 41 % (nec. 64 %) · t -8.5 · 400 | -0.86 $ · 27 % (nec. 49 %) · t -18.6 · 1603 | -0.72 $ · 31 % (nec. 51 %) · t -4.5 · 117 | -1.43 $ · 41 % (nec. 68 %) · t -6.4 · 179 | -1.69 $ · 33 % (nec. 65 %) · t -14.6 · 662 | -0.47 $ · 9 % (nec. 34 %) · t -3.0 · 54 |
| mitad a +30 %, resto a 2x o a 0 % | -1.97 $ · 30 % (nec. 69 %) · t -25.0 · 1216 | -1.04 $ · 42 % (nec. 71 %) · t -9.1 · 363 | -1.34 $ · 38 % (nec. 65 %) · t -9.6 · 400 | -0.84 $ · 36 % (nec. 65 %) · t -19.8 · 1603 | -0.76 $ · 38 % (nec. 65 %) · t -5.2 · 117 | -1.81 $ · 32 % (nec. 75 %) · t -10.0 · 179 | -1.59 $ · 31 % (nec. 62 %) · t -14.2 · 662 | -0.48 $ · 9 % (nec. 36 %) · t -3.1 · 54 |
| salir a los 30 min (stop −30 %) | -3.71 $ · 6 % (nec. 55 %) · t -49.3 · 1216 | -1.66 $ · 15 % (nec. 42 %) · t -9.6 · 363 | -3.35 $ · 7 % (nec. 51 %) · t -22.1 · 400 | -0.76 $ · 17 % (nec. 30 %) · t -8.8 · 1603 | -0.37 $ · 28 % (nec. 39 %) · t -1.9 · 117 | -3.15 $ · 10 % (nec. 82 %) · t -17.7 · 179 | -3.35 $ · 7 % (nec. 71 %) · t -36.5 · 662 | -0.54 $ · 0 % · t -4.2 · 54 |
| mitad a 2x, resto trailing 40 % | -2.96 $ · 10 % (nec. 50 %) · t -34.6 · 1216 | -1.33 $ · 19 % (nec. 40 %) · t -8.5 · 363 | -2.32 $ · 12 % (nec. 45 %) · t -15.0 · 400 | -0.89 $ · 17 % (nec. 32 %) · t -13.4 · 1603 | -0.80 $ · 22 % (nec. 40 %) · t -4.1 · 117 | -2.91 $ · 12 % (nec. 67 %) · t -15.8 · 179 | -2.36 $ · 10 % (nec. 51 %) · t -21.4 · 662 | -0.49 $ · 7 % (nec. 32 %) · t -3.1 · 54 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
