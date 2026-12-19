# Prueba en papel del radar

Actualizado: 2026-12-19 19:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **504** · abiertas: **14**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 504 | 7.9 % | 72 % | 8.3 % | -1897.98 $ | -1913.16 $ | -3.796 $ | -38.6 |
| Alertas de explosión | 331 | 7.3 % | 74 % | 8.5 % | -1324.43 $ | -1332.60 $ | -4.026 $ | -35.2 |
| Momentum | 164 | 8.5 % | 68 % | 8.5 % | -561.59 $ | -568.39 $ | -3.466 $ | -18.8 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 469 | 7.9 % | 72 % | 8.3 % | -1792.06 $ | -1804.61 $ | -3.848 $ | -37.7 |
| Anti-scam (todas) | 232 | 11.2 % | 65 % | 10.3 % | -687.10 $ | -700.08 $ | -3.018 $ | -18.9 |
| **Anti-scam desde 17/12 17:00** | 213 | 9.9 % | 68 % | 9.9 % | -664.90 $ | -677.02 $ | -3.178 $ | -20.5 |
| Rechazadas por anti-scam | 272 | 5.1 % | 81 % | 6.6 % | -1210.88 $ | -1213.08 $ | -4.460 $ | -42.2 |
| **Anti-scam v2 desde 17/12 18:50** | 134 | 9.7 % | 73 % | 8.2 % | -429.12 $ | -437.03 $ | -3.261 $ | -17.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 310 | 6.1 % | 75 % | 8.4 % | -1305.18 $ | -1310.38 $ | -4.227 $ | -37.5 |

Cierres: liquidez desaparecida (rug): 322, stop -30 %: 145, cierre a las 24h: 23, TP hecho; resto al stop: 14

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 36 | 22.2 % | 66 % | -86.65 $ | -89.92 $ | -2.498 $ | -5.2 |
| Azar + anti-scam v1 · plan | 31 | 25.8 % | 64 % | -61.15 $ | -64.24 $ | -2.072 $ | -4.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 119 | 21.0 % | 72 % | -364.56 $ | -366.91 $ | -3.083 $ | -8.9 |
| 20 holders + anti-scam v2 · plan | 40 | 12.5 % | 88 % | -134.94 $ | -136.94 $ | -3.424 $ | -10.6 |
| Control sin filtro · plan | 4 | 0.0 % | – | -10.63 $ | -10.88 $ | -2.720 $ | -1.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 101

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 16 | 6.2 % | 85 % | -27.31 $ | -28.33 $ | -1.771 $ | -4.6 |
| Copia top semanal · espejo | 14 | 28.6 % | 64 % | -13.44 $ | -14.18 $ | -1.013 $ | -1.8 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 12 | 33.3 % | 68 % | -12.40 $ | -12.89 $ | -1.074 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 14 | 7.1 % | 86 % | -26.46 $ | -27.37 $ | -1.955 $ | -4.8 |
| Copia anti-scam v2 · espejo | 12 | 33.3 % | 68 % | -12.60 $ | -13.22 $ | -1.101 $ | -1.7 |
| Confluencia anti-scam v2 · plan | 501 | 11.0 % | 33 % | -884.12 $ | -922.94 $ | -1.842 $ | -11.6 |
| Confluencia (3+ top) · plan | 586 | 10.9 % | 32 % | -1035.26 $ | -1080.43 $ | -1.844 $ | -11.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.18 $ · 8 % (nec. 70 %) · t -23.0 · 275 | -2.15 $ · 13 % (nec. 62 %) · t -11.6 · 150 | -2.61 $ · 10 % (nec. 57 %) · t -8.9 · 72 | -1.17 $ · 13 % (nec. 35 %) · t -9.1 · 321 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 33 % (nec. 54 %) · t -1.5 · 18 | -2.18 $ · 10 % (nec. 64 %) · t -3.9 · 21 | -0.31 $ · 0 % · t – · 1 |
| todo a +20 %, stop −30 % | -1.19 $ · 59 % (nec. 86 %) · t -8.2 · 275 | -0.56 $ · 65 % (nec. 82 %) · t -3.9 · 150 | -0.89 $ · 60 % (nec. 84 %) · t -3.6 · 72 | -0.87 $ · 42 % (nec. 78 %) · t -11.0 · 321 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.38 $ · 78 % (nec. 87 %) · t -0.8 · 18 | -1.56 $ · 57 % (nec. 88 %) · t -2.6 · 21 | -0.31 $ · 0 % · t – · 1 |
| todo a +30 %, stop −20 % | -1.53 $ · 42 % (nec. 76 %) · t -9.7 · 275 | -0.69 $ · 47 % (nec. 68 %) · t -4.2 · 150 | -1.12 $ · 40 % (nec. 71 %) · t -4.2 · 72 | -0.78 $ · 29 % (nec. 60 %) · t -10.3 · 321 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.23 $ · 67 % (nec. 73 %) · t -0.5 · 18 | -1.61 $ · 43 % (nec. 78 %) · t -2.7 · 21 | -0.31 $ · 0 % · t – · 1 |
| todo a +50 %, stop −30 % | -2.11 $ · 29 % (nec. 66 %) · t -11.8 · 275 | -1.16 $ · 34 % (nec. 59 %) · t -5.5 · 150 | -1.83 $ · 26 % (nec. 63 %) · t -5.9 · 72 | -0.89 $ · 26 % (nec. 49 %) · t -8.7 · 321 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.22 $ · 56 % (nec. 60 %) · t -0.4 · 18 | -0.97 $ · 52 % (nec. 68 %) · t -1.3 · 21 | -0.31 $ · 0 % · t – · 1 |
| mitad a +30 %, resto a 2x o a 0 % | -2.07 $ · 30 % (nec. 77 %) · t -13.6 · 275 | -1.00 $ · 47 % (nec. 75 %) · t -5.5 · 150 | -1.69 $ · 32 % (nec. 77 %) · t -6.3 · 72 | -0.96 $ · 34 % (nec. 70 %) · t -10.8 · 321 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.38 $ · 56 % (nec. 64 %) · t -0.6 · 18 | -0.87 $ · 48 % (nec. 61 %) · t -1.1 · 21 | -0.31 $ · 0 % · t – · 1 |
| salir a los 30 min (stop −30 %) | -3.34 $ · 8 % (nec. 69 %) · t -23.0 · 275 | -2.24 $ · 13 % (nec. 59 %) · t -10.8 · 150 | -2.62 $ · 8 % (nec. 54 %) · t -8.5 · 72 | -0.69 $ · 14 % (nec. 23 %) · t -1.9 · 321 | -0.10 $ · 0 % · t – · 2 | -2.01 $ · 11 % (nec. 92 %) · t -3.6 · 18 | -4.05 $ · 10 % (nec. 92 %) · t -9.3 · 21 | -0.31 $ · 0 % · t – · 1 |
| mitad a 2x, resto trailing 40 % | -2.97 $ · 11 % (nec. 55 %) · t -18.1 · 275 | -1.82 $ · 17 % (nec. 47 %) · t -7.9 · 150 | -2.52 $ · 11 % (nec. 53 %) · t -8.2 · 72 | -1.12 $ · 13 % (nec. 33 %) · t -9.2 · 321 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 33 % (nec. 54 %) · t -1.5 · 18 | -2.20 $ · 10 % (nec. 66 %) · t -4.0 · 21 | -0.31 $ · 0 % · t – · 1 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.33 $ · 1 % (nec. 79 %) · t -26.6 · 111 | -3.33 $ · 0 % · t -4.8 · 8 | -3.90 $ · 0 % · t -12.8 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -5.15 $ · 0 % · t -560.4 · 9 | -3.43 $ · 2 % (nec. 73 %) · t -11.7 · 64 | – |
| todo a +20 %, stop −30 % | -1.62 $ · 59 % (nec. 88 %) · t -6.2 · 111 | -2.20 $ · 38 % (nec. 88 %) · t -2.4 · 8 | -1.48 $ · 58 % (nec. 87 %) · t -3.5 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -1.35 $ · 67 % (nec. 90 %) · t -1.4 · 9 | -2.23 $ · 50 % (nec. 89 %) · t -6.1 · 64 | – |
| todo a +30 %, stop −20 % | -2.05 $ · 44 % (nec. 80 %) · t -7.2 · 111 | -2.51 $ · 12 % (nec. 75 %) · t -3.1 · 8 | -1.74 $ · 45 % (nec. 78 %) · t -3.8 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -1.72 $ · 56 % (nec. 83 %) · t -1.6 · 9 | -2.22 $ · 45 % (nec. 81 %) · t -5.7 · 64 | – |
| todo a +50 %, stop −30 % | -2.79 $ · 30 % (nec. 70 %) · t -9.0 · 111 | -2.15 $ · 25 % (nec. 64 %) · t -2.1 · 8 | -2.01 $ · 38 % (nec. 68 %) · t -3.8 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -3.57 $ · 22 % (nec. 73 %) · t -3.4 · 9 | -2.18 $ · 41 % (nec. 71 %) · t -4.9 · 64 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.86 $ · 19 % (nec. 71 %) · t -11.5 · 111 | -2.59 $ · 25 % (nec. 95 %) · t -3.2 · 8 | -2.42 $ · 22 % (nec. 65 %) · t -5.4 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -3.45 $ · 0 % · t -6.4 · 9 | -2.06 $ · 38 % (nec. 67 %) · t -4.6 · 64 | – |
| salir a los 30 min (stop −30 %) | -4.93 $ · 0 % · t -70.0 · 111 | -4.33 $ · 0 % · t -8.2 · 8 | -4.70 $ · 0 % · t -27.2 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -5.15 $ · 0 % · t -560.4 · 9 | -5.06 $ · 0 % · t -97.9 · 64 | – |
| mitad a 2x, resto trailing 40 % | -4.15 $ · 5 % (nec. 59 %) · t -19.6 · 111 | -2.91 $ · 12 % (nec. 56 %) · t -2.9 · 8 | -3.61 $ · 8 % (nec. 54 %) · t -8.7 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -5.15 $ · 0 % · t -560.4 · 9 | -3.27 $ · 5 % (nec. 49 %) · t -9.7 · 64 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
