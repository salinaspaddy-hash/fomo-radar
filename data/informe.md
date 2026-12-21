# Prueba en papel del radar

Actualizado: 2026-12-21 20:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **964** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 964 | 10.8 % | 71 % | 12.4 % | -3514.60 $ | -3542.29 $ | -3.675 $ | -45.7 |
| Alertas de explosión | 636 | 8.5 % | 75 % | 11.0 % | -2521.47 $ | -2536.61 $ | -3.988 $ | -46.8 |
| Momentum | 318 | 15.1 % | 66 % | 15.7 % | -980.77 $ | -993.13 $ | -3.123 $ | -18.6 |
| Smart money | 10 | 20.0 % | 72 % | 0.0 % | -12.35 $ | -12.56 $ | -1.256 $ | -3.2 |
| Filtro ENTRAR YA | 52 | 15.4 % | 45 % | 17.3 % | -113.88 $ | -118.05 $ | -2.270 $ | -3.8 |
| Sin filtro ENTRAR YA | 912 | 10.5 % | 74 % | 12.2 % | -3400.72 $ | -3424.24 $ | -3.755 $ | -48.7 |
| Anti-scam (todas) | 364 | 14.8 % | 61 % | 14.0 % | -983.47 $ | -1006.42 $ | -2.765 $ | -18.2 |
| **Anti-scam desde 17/12 17:00** | 345 | 14.2 % | 62 % | 13.9 % | -961.27 $ | -983.36 $ | -2.850 $ | -18.6 |
| Rechazadas por anti-scam | 600 | 8.3 % | 81 % | 11.5 % | -2531.13 $ | -2535.86 $ | -4.226 $ | -51.2 |
| **Anti-scam v2 desde 17/12 18:50** | 245 | 14.7 % | 61 % | 13.5 % | -667.17 $ | -683.32 $ | -2.789 $ | -14.6 |
| Rechazadas por v2 (desde 17/12 18:50) | 659 | 9.1 % | 78 % | 12.4 % | -2683.75 $ | -2693.21 $ | -4.087 $ | -49.1 |

Cierres: liquidez desaparecida (rug): 674, stop -30 %: 219, cierre a las 24h: 37, TP hecho; resto al stop: 34

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), e/opt (+5.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 106 | 15.1 % | 72 % | -329.66 $ | -337.50 $ | -3.184 $ | -12.6 |
| Azar + anti-scam v1 · plan | 92 | 17.4 % | 71 % | -263.30 $ | -270.64 $ | -2.942 $ | -10.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 388 | 19.1 % | 68 % | -1154.09 $ | -1164.90 $ | -3.002 $ | -17.6 |
| 20 holders + anti-scam v2 · plan | 148 | 19.6 % | 57 % | -351.88 $ | -360.24 $ | -2.434 $ | -8.7 |
| Control sin filtro · plan | 191 | 0.0 % | – | -781.66 $ | -792.04 $ | -4.147 $ | -29.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 14 · confluencia 97

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 45 | 20.0 % | 47 % | -47.39 $ | -50.40 $ | -1.120 $ | -3.0 |
| Copia top semanal · espejo | 45 | 24.4 % | 38 % | -27.36 $ | -30.39 $ | -0.675 $ | -1.2 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 43 | 25.6 % | 39 % | -26.31 $ | -29.10 $ | -0.677 $ | -1.1 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 39 | 15.4 % | 39 % | -45.63 $ | -48.02 $ | -1.231 $ | -2.9 |
| Copia anti-scam v2 · espejo | 39 | 17.9 % | 48 % | -46.94 $ | -49.08 $ | -1.259 $ | -3.1 |
| Confluencia anti-scam v2 · plan | 1054 | 14.9 % | 30 % | -1357.39 $ | -1441.71 $ | -1.368 $ | -9.4 |
| Confluencia (3+ top) · plan | 1216 | 14.2 % | 30 % | -1685.71 $ | -1782.05 $ | -1.466 $ | -11.0 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): ninguno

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
| plan actual (−30 %, mitad a 2x) | -3.48 $ · 6 % (nec. 65 %) · t -31.1 · 502 | -1.63 $ · 23 % (nec. 57 %) · t -5.3 · 111 | -2.71 $ · 9 % (nec. 54 %) · t -11.8 · 174 | -0.94 $ · 17 % (nec. 32 %) · t -5.8 · 442 | -0.72 $ · 26 % (nec. 44 %) · t -1.5 · 23 | -3.33 $ · 9 % (nec. 79 %) · t -12.5 · 69 | -2.98 $ · 6 % (nec. 69 %) · t -20.7 · 278 | -0.58 $ · 10 % (nec. 42 %) · t -2.1 · 21 |
| todo a +20 %, stop −30 % | -1.36 $ · 60 % (nec. 87 %) · t -11.7 · 502 | -0.93 $ · 57 % (nec. 84 %) · t -5.0 · 111 | -0.85 $ · 66 % (nec. 86 %) · t -5.0 · 174 | -0.83 $ · 48 % (nec. 79 %) · t -11.4 · 442 | -0.42 $ · 57 % (nec. 75 %) · t -1.7 · 23 | -0.95 $ · 68 % (nec. 89 %) · t -3.4 · 69 | -1.74 $ · 47 % (nec. 86 %) · t -11.3 · 278 | -0.65 $ · 10 % (nec. 68 %) · t -2.6 · 21 |
| todo a +30 %, stop −20 % | -1.65 $ · 46 % (nec. 78 %) · t -13.0 · 502 | -1.07 $ · 39 % (nec. 70 %) · t -5.3 · 111 | -0.93 $ · 53 % (nec. 75 %) · t -4.9 · 174 | -0.84 $ · 30 % (nec. 61 %) · t -11.6 · 442 | -0.28 $ · 43 % (nec. 55 %) · t -1.1 · 23 | -1.12 $ · 55 % (nec. 79 %) · t -3.5 · 69 | -1.72 $ · 40 % (nec. 77 %) · t -10.5 · 278 | -0.60 $ · 10 % (nec. 55 %) · t -2.4 · 21 |
| todo a +50 %, stop −30 % | -2.12 $ · 35 % (nec. 68 %) · t -14.5 · 502 | -1.04 $ · 38 % (nec. 59 %) · t -4.1 · 111 | -1.23 $ · 44 % (nec. 65 %) · t -5.2 · 174 | -0.96 $ · 27 % (nec. 51 %) · t -10.3 · 442 | -0.34 $ · 43 % (nec. 54 %) · t -0.9 · 23 | -1.74 $ · 39 % (nec. 70 %) · t -4.7 · 69 | -1.94 $ · 34 % (nec. 67 %) · t -10.3 · 278 | -0.58 $ · 10 % (nec. 41 %) · t -2.1 · 21 |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 27 % (nec. 69 %) · t -17.5 · 502 | -1.15 $ · 41 % (nec. 70 %) · t -5.0 · 111 | -1.32 $ · 38 % (nec. 65 %) · t -6.2 · 174 | -0.93 $ · 37 % (nec. 68 %) · t -10.9 · 442 | -0.49 $ · 57 % (nec. 79 %) · t -1.9 · 23 | -1.98 $ · 29 % (nec. 72 %) · t -6.5 · 69 | -1.85 $ · 31 % (nec. 64 %) · t -10.3 · 278 | -0.54 $ · 10 % (nec. 35 %) · t -1.9 · 21 |
| salir a los 30 min (stop −30 %) | -4.02 $ · 5 % (nec. 49 %) · t -32.7 · 502 | -1.53 $ · 16 % (nec. 36 %) · t -3.7 · 111 | -3.40 $ · 7 % (nec. 40 %) · t -11.9 · 174 | -0.73 $ · 17 % (nec. 29 %) · t -3.3 · 442 | -0.43 $ · 30 % (nec. 58 %) · t -2.1 · 23 | -3.75 $ · 4 % (nec. 86 %) · t -14.7 · 69 | -3.91 $ · 4 % (nec. 81 %) · t -32.6 · 278 | -0.58 $ · 0 % · t -2.5 · 21 |
| mitad a 2x, resto trailing 40 % | -3.20 $ · 9 % (nec. 47 %) · t -22.8 · 502 | -1.12 $ · 24 % (nec. 41 %) · t -3.3 · 111 | -2.41 $ · 12 % (nec. 42 %) · t -9.5 · 174 | -0.91 $ · 17 % (nec. 32 %) · t -6.0 · 442 | -0.87 $ · 26 % (nec. 51 %) · t -2.4 · 23 | -3.33 $ · 9 % (nec. 79 %) · t -12.5 · 69 | -2.83 $ · 8 % (nec. 52 %) · t -17.0 · 278 | -0.55 $ · 10 % (nec. 36 %) · t -1.9 · 21 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
