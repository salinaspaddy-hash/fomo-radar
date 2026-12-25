# Prueba en papel del radar

Actualizado: 2026-12-25 17:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1768** · abiertas: **18**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1768 | 12.3 % | 70 % | 14.1 % | -6241.35 $ | -6294.55 $ | -3.560 $ | -58.2 |
| Alertas de explosión | 1151 | 9.9 % | 72 % | 12.9 % | -4373.78 $ | -4406.97 $ | -3.829 $ | -55.2 |
| Momentum | 594 | 15.8 % | 68 % | 16.7 % | -1852.72 $ | -1872.38 $ | -3.152 $ | -26.9 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 119 | 18.5 % | 52 % | 21.8 % | -243.83 $ | -254.31 $ | -2.137 $ | -6.6 |
| Sin filtro ENTRAR YA | 1649 | 11.9 % | 72 % | 13.5 % | -5997.53 $ | -6040.23 $ | -3.663 $ | -60.5 |
| Anti-scam (todas) | 645 | 15.5 % | 59 % | 15.3 % | -1652.57 $ | -1695.58 $ | -2.629 $ | -23.4 |
| **Anti-scam desde 17/12 17:00** | 626 | 15.2 % | 60 % | 15.3 % | -1630.37 $ | -1672.52 $ | -2.672 $ | -23.7 |
| Rechazadas por anti-scam | 1123 | 10.5 % | 79 % | 13.4 % | -4588.79 $ | -4598.96 $ | -4.095 $ | -61.5 |
| **Anti-scam v2 desde 17/12 18:50** | 443 | 14.9 % | 60 % | 14.4 % | -1125.37 $ | -1154.65 $ | -2.606 $ | -19.5 |
| Rechazadas por v2 (desde 17/12 18:50) | 1265 | 11.4 % | 75 % | 14.2 % | -4952.31 $ | -4974.14 $ | -3.932 $ | -59.0 |

Cierres: liquidez desaparecida (rug): 1226, stop -30 %: 400, TP hecho; resto al stop: 75, cierre a las 24h: 67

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
| 20 holders · plan | 819 | 18.7 % | 66 % | -2230.25 $ | -2256.49 $ | -2.755 $ | -24.4 |
| 20 holders + anti-scam v2 · plan | 342 | 16.1 % | 51 % | -722.98 $ | -743.20 $ | -2.173 $ | -12.3 |
| Control sin filtro · plan | 544 | 0.6 % | 31 % | -2208.37 $ | -2237.77 $ | -4.114 $ | -41.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 19 · confluencia 87

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 134 | 23.1 % | 38 % | -103.09 $ | -114.12 $ | -0.852 $ | -3.1 |
| Copia top semanal · espejo | 136 | 20.6 % | 38 % | -121.06 $ | -131.67 $ | -0.968 $ | -3.4 |
| Copia backtest+ · plan | 7 | 0.0 % | – | -10.91 $ | -11.57 $ | -1.652 $ | -4.1 |
| Copia backtest+ · espejo | 8 | 12.5 % | 38 % | -7.03 $ | -7.69 $ | -0.961 $ | -1.4 |
| Copia resto del top · espejo | 128 | 21.1 % | 39 % | -114.03 $ | -123.99 $ | -0.969 $ | -3.3 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 118 | 22.0 % | 39 % | -99.99 $ | -109.14 $ | -0.925 $ | -3.6 |
| Copia anti-scam v2 · espejo | 119 | 19.3 % | 42 % | -122.94 $ | -131.74 $ | -1.107 $ | -4.5 |
| Confluencia anti-scam v2 · plan | 2218 | 15.5 % | 32 % | -2885.15 $ | -3055.50 $ | -1.378 $ | -15.4 |
| Confluencia (3+ top) · plan | 2632 | 15.2 % | 12 % | +2235.68 $ | +1961.55 $ | +0.745 $ | +0.3 |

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
| plan actual (−30 %, mitad a 2x) | -3.24 $ · 7 % (nec. 67 %) · t -45.6 · 1162 | -1.73 $ · 18 % (nec. 58 %) · t -13.2 · 343 | -2.61 $ · 9 % (nec. 57 %) · t -19.2 · 389 | -0.98 $ · 17 % (nec. 36 %) · t -14.0 · 1530 | -1.08 $ · 19 % (nec. 46 %) · t -6.0 · 107 | -2.98 $ · 12 % (nec. 71 %) · t -16.3 · 172 | -2.53 $ · 9 % (nec. 64 %) · t -25.7 · 645 | -0.43 $ · 8 % (nec. 35 %) · t -3.6 · 53 |
| todo a +20 %, stop −30 % | -1.21 $ · 60 % (nec. 86 %) · t -16.8 · 1162 | -0.82 $ · 55 % (nec. 82 %) · t -8.5 · 343 | -0.98 $ · 61 % (nec. 85 %) · t -8.5 · 389 | -0.79 $ · 45 % (nec. 77 %) · t -21.6 · 1530 | -0.85 $ · 42 % (nec. 77 %) · t -6.9 · 107 | -0.96 $ · 65 % (nec. 87 %) · t -5.5 · 172 | -1.56 $ · 44 % (nec. 84 %) · t -16.2 · 645 | -0.41 $ · 11 % (nec. 52 %) · t -3.9 · 53 |
| todo a +30 %, stop −20 % | -1.45 $ · 46 % (nec. 77 %) · t -18.1 · 1162 | -0.88 $ · 39 % (nec. 67 %) · t -8.5 · 343 | -1.01 $ · 50 % (nec. 74 %) · t -8.0 · 389 | -0.78 $ · 29 % (nec. 59 %) · t -22.1 · 1530 | -0.77 $ · 26 % (nec. 58 %) · t -7.0 · 107 | -1.08 $ · 52 % (nec. 77 %) · t -5.6 · 172 | -1.52 $ · 38 % (nec. 75 %) · t -15.0 · 645 | -0.43 $ · 9 % (nec. 45 %) · t -3.9 · 53 |
| todo a +50 %, stop −30 % | -1.94 $ · 35 % (nec. 67 %) · t -20.7 · 1162 | -0.92 $ · 36 % (nec. 57 %) · t -6.9 · 343 | -1.30 $ · 41 % (nec. 64 %) · t -8.3 · 389 | -0.86 $ · 27 % (nec. 49 %) · t -18.2 · 1530 | -0.84 $ · 28 % (nec. 52 %) · t -5.1 · 107 | -1.47 $ · 41 % (nec. 68 %) · t -6.4 · 172 | -1.70 $ · 33 % (nec. 65 %) · t -14.5 · 645 | -0.38 $ · 9 % (nec. 31 %) · t -3.0 · 53 |
| mitad a +30 %, resto a 2x o a 0 % | -1.98 $ · 30 % (nec. 69 %) · t -24.7 · 1162 | -1.05 $ · 41 % (nec. 71 %) · t -8.9 · 343 | -1.34 $ · 38 % (nec. 65 %) · t -9.4 · 389 | -0.84 $ · 36 % (nec. 66 %) · t -19.4 · 1530 | -0.87 $ · 36 % (nec. 67 %) · t -5.8 · 107 | -1.83 $ · 31 % (nec. 73 %) · t -9.8 · 172 | -1.60 $ · 31 % (nec. 62 %) · t -14.1 · 645 | -0.39 $ · 9 % (nec. 32 %) · t -3.0 · 53 |
| salir a los 30 min (stop −30 %) | -3.73 $ · 6 % (nec. 56 %) · t -49.2 · 1162 | -1.65 $ · 15 % (nec. 43 %) · t -9.4 · 343 | -3.34 $ · 7 % (nec. 51 %) · t -21.6 · 389 | -0.75 $ · 17 % (nec. 31 %) · t -8.5 · 1530 | -0.54 $ · 25 % (nec. 42 %) · t -2.8 · 107 | -3.18 $ · 10 % (nec. 83 %) · t -17.6 · 172 | -3.36 $ · 7 % (nec. 74 %) · t -36.9 · 645 | -0.45 $ · 0 % · t -4.8 · 53 |
| mitad a 2x, resto trailing 40 % | -2.98 $ · 10 % (nec. 50 %) · t -34.2 · 1162 | -1.32 $ · 20 % (nec. 41 %) · t -8.3 · 343 | -2.30 $ · 13 % (nec. 45 %) · t -14.5 · 389 | -0.90 $ · 17 % (nec. 33 %) · t -13.4 · 1530 | -0.95 $ · 20 % (nec. 41 %) · t -4.9 · 107 | -2.93 $ · 12 % (nec. 66 %) · t -15.4 · 172 | -2.37 $ · 10 % (nec. 51 %) · t -21.2 · 645 | -0.40 $ · 8 % (nec. 28 %) · t -3.1 · 53 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
