# Prueba en papel del radar

Actualizado: 2027-01-01 09:19 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2710** · abiertas: **12**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2710 | 14.1 % | 69 % | 16.6 % | -8994.67 $ | -9076.25 $ | -3.349 $ | -60.7 |
| Alertas de explosión | 1774 | 11.4 % | 70 % | 15.1 % | -6417.94 $ | -6469.04 $ | -3.647 $ | -56.5 |
| Momentum | 896 | 18.8 % | 67 % | 20.1 % | -2554.45 $ | -2584.34 $ | -2.884 $ | -28.1 |
| Smart money | 40 | 32.5 % | 56 % | 7.5 % | -22.28 $ | -22.87 $ | -0.572 $ | -2.1 |
| Filtro ENTRAR YA | 168 | 16.7 % | 53 % | 19.6 % | -359.82 $ | -374.66 $ | -2.230 $ | -8.8 |
| Sin filtro ENTRAR YA | 2542 | 14.0 % | 70 % | 16.4 % | -8634.85 $ | -8701.59 $ | -3.423 $ | -61.0 |
| Anti-scam (todas) | 899 | 17.5 % | 53 % | 16.6 % | -1962.84 $ | -2026.91 $ | -2.255 $ | -19.8 |
| **Anti-scam desde 17/12 17:00** | 880 | 17.3 % | 53 % | 16.6 % | -1940.65 $ | -2003.84 $ | -2.277 $ | -19.8 |
| Rechazadas por anti-scam | 1811 | 12.5 % | 80 % | 16.7 % | -7031.82 $ | -7049.34 $ | -3.893 $ | -69.6 |
| **Anti-scam v2 desde 17/12 18:50** | 613 | 17.1 % | 50 % | 15.2 % | -1278.08 $ | -1320.88 $ | -2.155 $ | -14.8 |
| Rechazadas por v2 (desde 17/12 18:50) | 2037 | 13.3 % | 77 % | 17.3 % | -7552.91 $ | -7589.62 $ | -3.726 $ | -67.3 |

Cierres: liquidez desaparecida (rug): 1867, stop -30 %: 597, cierre a las 24h: 125, TP hecho; resto al stop: 121

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), Max (+17.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 420 | 11.9 % | 65 % | -1305.47 $ | -1336.38 $ | -3.182 $ | -24.7 |
| Azar + anti-scam v1 · plan | 388 | 12.9 % | 64 % | -1152.26 $ | -1182.30 $ | -3.047 $ | -22.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1285 | 20.1 % | 58 % | -3032.78 $ | -3081.52 $ | -2.398 $ | -20.2 |
| 20 holders + anti-scam v2 · plan | 560 | 16.4 % | 46 % | -1064.78 $ | -1101.02 $ | -1.966 $ | -13.5 |
| Control sin filtro · plan | 1158 | 1.4 % | 35 % | -4684.61 $ | -4745.40 $ | -4.098 $ | -57.4 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 21 · confluencia 124

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 305 | 22.6 % | 41 % | -283.38 $ | -304.68 $ | -0.999 $ | -5.8 |
| Copia top semanal · espejo | 304 | 23.0 % | 43 % | -295.02 $ | -316.48 $ | -1.041 $ | -5.4 |
| Copia backtest+ · plan | 34 | 29.4 % | 28 % | +5.56 $ | +2.79 $ | +0.082 $ | +0.1 |
| Copia backtest+ · espejo | 34 | 20.6 % | 20 % | +4.76 $ | +1.82 $ | +0.053 $ | +0.1 |
| Copia resto del top · espejo | 270 | 23.3 % | 47 % | -299.79 $ | -318.30 $ | -1.179 $ | -6.4 |
| Copia con 2+ traders vigilados · plan | 22 | 31.8 % | 32 % | +0.21 $ | -0.82 $ | -0.037 $ | -0.1 |
| Copia anti-scam v2 · plan | 273 | 23.1 % | 41 % | -245.96 $ | -264.42 $ | -0.969 $ | -5.6 |
| Copia anti-scam v2 · espejo | 272 | 23.9 % | 44 % | -252.74 $ | -271.47 $ | -0.998 $ | -5.2 |
| Confluencia anti-scam v2 · plan | 3909 | 15.1 % | 32 % | -5211.59 $ | -5519.84 $ | -1.412 $ | -21.8 |
| Confluencia (3+ top) · plan | 4699 | 15.0 % | 34 % | -6633.81 $ | -7000.97 $ | -1.490 $ | -25.8 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 17. Con backtest positivo (copia a 60 s, 7 días): muhhharmmard (+8 %), mistxyz (+11 %)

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
| plan actual (−30 %, mitad a 2x) | +3.47 $ · 12 % (nec. 6 %) · t +0.6 · 2205 | -1.37 $ · 19 % (nec. 47 %) · t -11.4 · 627 | -1.85 $ · 13 % (nec. 38 %) · t -7.5 · 698 | -1.03 $ · 16 % (nec. 36 %) · t -22.0 · 3062 | -0.87 $ · 23 % (nec. 44 %) · t -6.4 · 249 | -2.75 $ · 12 % (nec. 65 %) · t -21.0 · 368 | -2.10 $ · 11 % (nec. 55 %) · t -27.2 · 1169 | -0.53 $ · 6 % (nec. 35 %) · t -5.5 · 104 |
| todo a +20 %, stop −30 % | -0.90 $ · 65 % (nec. 86 %) · t -18.5 · 2205 | -0.64 $ · 58 % (nec. 80 %) · t -10.0 · 627 | -0.70 $ · 66 % (nec. 84 %) · t -8.9 · 698 | -0.80 $ · 44 % (nec. 77 %) · t -31.8 · 3062 | -0.67 $ · 49 % (nec. 77 %) · t -7.9 · 249 | -1.04 $ · 60 % (nec. 86 %) · t -9.1 · 368 | -1.15 $ · 51 % (nec. 83 %) · t -17.2 · 1169 | -0.52 $ · 10 % (nec. 55 %) · t -5.8 · 104 |
| todo a +30 %, stop −20 % | -1.11 $ · 50 % (nec. 75 %) · t -20.3 · 2205 | -0.68 $ · 40 % (nec. 64 %) · t -10.1 · 627 | -0.73 $ · 53 % (nec. 72 %) · t -8.4 · 698 | -0.76 $ · 29 % (nec. 59 %) · t -31.6 · 3062 | -0.69 $ · 29 % (nec. 58 %) · t -9.2 · 249 | -1.29 $ · 43 % (nec. 76 %) · t -10.1 · 368 | -1.11 $ · 43 % (nec. 72 %) · t -15.6 · 1169 | -0.51 $ · 8 % (nec. 44 %) · t -5.6 · 104 |
| todo a +50 %, stop −30 % | -1.55 $ · 40 % (nec. 66 %) · t -23.2 · 2205 | -0.74 $ · 37 % (nec. 54 %) · t -8.1 · 627 | -0.99 $ · 45 % (nec. 63 %) · t -8.8 · 698 | -0.88 $ · 26 % (nec. 49 %) · t -26.9 · 3062 | -0.61 $ · 34 % (nec. 50 %) · t -5.2 · 249 | -1.57 $ · 35 % (nec. 65 %) · t -10.6 · 368 | -1.18 $ · 38 % (nec. 62 %) · t -13.9 · 1169 | -0.49 $ · 8 % (nec. 32 %) · t -4.7 · 104 |
| mitad a +30 %, resto a 2x o a 0 % | -1.58 $ · 35 % (nec. 68 %) · t -27.3 · 2205 | -0.84 $ · 44 % (nec. 70 %) · t -10.6 · 627 | -0.96 $ · 43 % (nec. 64 %) · t -9.4 · 698 | -0.86 $ · 35 % (nec. 67 %) · t -29.2 · 3062 | -0.74 $ · 39 % (nec. 65 %) · t -7.1 · 249 | -1.83 $ · 31 % (nec. 75 %) · t -14.6 · 368 | -1.16 $ · 37 % (nec. 62 %) · t -14.2 · 1169 | -0.50 $ · 8 % (nec. 35 %) · t -4.9 · 104 |
| salir a los 30 min (stop −30 %) | +99.60 $ · 11 % (nec. 0 %) · t +2.1 · 2205 | -1.39 $ · 16 % (nec. 43 %) · t -11.8 · 627 | +46.12 $ · 11 % (nec. 1 %) · t +1.0 · 698 | -0.83 $ · 16 % (nec. 32 %) · t -14.5 · 3062 | -0.60 $ · 23 % (nec. 46 %) · t -5.5 · 249 | -2.73 $ · 11 % (nec. 75 %) · t -21.4 · 368 | -2.87 $ · 9 % (nec. 59 %) · t -35.5 · 1169 | -0.52 $ · 2 % (nec. 51 %) · t -6.1 · 104 |
| mitad a 2x, resto trailing 40 % | +34.49 $ · 15 % (nec. 1 %) · t +2.3 · 2205 | -1.14 $ · 19 % (nec. 39 %) · t -10.5 · 627 | +12.54 $ · 17 % (nec. 3 %) · t +0.9 · 698 | -0.94 $ · 16 % (nec. 33 %) · t -20.9 · 3062 | -0.78 $ · 23 % (nec. 41 %) · t -5.7 · 249 | -2.67 $ · 12 % (nec. 57 %) · t -19.8 · 368 | +50.43 $ · 13 % (nec. 1 %) · t +1.4 · 1169 | -0.50 $ · 6 % (nec. 27 %) · t -4.7 · 104 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
