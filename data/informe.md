# Prueba en papel del radar

Actualizado: 2026-12-28 21:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2316** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2316 | 13.5 % | 71 % | 15.8 % | -7969.56 $ | -8037.94 $ | -3.471 $ | -62.8 |
| Alertas de explosión | 1533 | 10.9 % | 74 % | 14.4 % | -5731.29 $ | -5774.18 $ | -3.767 $ | -62.1 |
| Momentum | 753 | 17.8 % | 67 % | 19.0 % | -2220.58 $ | -2245.61 $ | -2.982 $ | -26.7 |
| Smart money | 30 | 36.7 % | 59 % | 6.7 % | -17.68 $ | -18.15 $ | -0.605 $ | -1.8 |
| Filtro ENTRAR YA | 144 | 18.1 % | 54 % | 20.8 % | -300.50 $ | -313.13 $ | -2.174 $ | -7.8 |
| Sin filtro ENTRAR YA | 2172 | 13.2 % | 72 % | 15.4 % | -7669.06 $ | -7724.82 $ | -3.557 $ | -64.1 |
| Anti-scam (todas) | 785 | 16.4 % | 58 % | 16.3 % | -1896.05 $ | -1950.42 $ | -2.485 $ | -23.6 |
| **Anti-scam desde 17/12 17:00** | 766 | 16.2 % | 58 % | 16.3 % | -1873.85 $ | -1927.35 $ | -2.516 $ | -23.8 |
| Rechazadas por anti-scam | 1531 | 12.0 % | 79 % | 15.5 % | -6073.51 $ | -6087.53 $ | -3.976 $ | -66.3 |
| **Anti-scam v2 desde 17/12 18:50** | 535 | 15.5 % | 56 % | 14.8 % | -1272.75 $ | -1308.95 $ | -2.447 $ | -19.0 |
| Rechazadas por v2 (desde 17/12 18:50) | 1721 | 12.8 % | 77 % | 16.3 % | -6533.13 $ | -6563.24 $ | -3.814 $ | -64.4 |

Cierres: liquidez desaparecida (rug): 1620, stop -30 %: 499, TP hecho; resto al stop: 105, cierre a las 24h: 92

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 310 | 12.3 % | 71 % | -1006.73 $ | -1029.40 $ | -3.321 $ | -24.1 |
| Azar + anti-scam v1 · plan | 285 | 13.3 % | 71 % | -889.22 $ | -911.01 $ | -3.197 $ | -21.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1050 | 19.4 % | 61 % | -2664.41 $ | -2701.31 $ | -2.573 $ | -23.9 |
| 20 holders + anti-scam v2 · plan | 446 | 15.9 % | 46 % | -892.63 $ | -920.81 $ | -2.065 $ | -12.3 |
| Control sin filtro · plan | 841 | 0.6 % | 34 % | -3495.91 $ | -3539.79 $ | -4.209 $ | -55.6 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 18 · confluencia 99

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 237 | 22.8 % | 38 % | -195.21 $ | -211.66 $ | -0.893 $ | -4.4 |
| Copia top semanal · espejo | 232 | 23.7 % | 39 % | -180.58 $ | -196.93 $ | -0.849 $ | -3.6 |
| Copia backtest+ · plan | 26 | 23.1 % | 25 % | -1.83 $ | -3.87 $ | -0.149 $ | -0.2 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 206 | 24.3 % | 44 % | -187.29 $ | -201.43 $ | -0.978 $ | -4.5 |
| Copia con 2+ traders vigilados · plan | 12 | 33.3 % | 39 % | -3.39 $ | -3.94 $ | -0.328 $ | -0.3 |
| Copia anti-scam v2 · plan | 209 | 23.0 % | 39 % | -165.98 $ | -180.02 $ | -0.861 $ | -4.3 |
| Copia anti-scam v2 · espejo | 204 | 24.5 % | 40 % | -146.22 $ | -160.25 $ | -0.786 $ | -3.3 |
| Confluencia anti-scam v2 · plan | 2956 | 15.1 % | 33 % | -3996.55 $ | -4225.53 $ | -1.429 $ | -19.2 |
| Confluencia (3+ top) · plan | 3530 | 14.9 % | 34 % | -5020.88 $ | -5291.13 $ | -1.499 $ | -22.5 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 15. Con backtest positivo (copia a 60 s, 7 días): nftimm (+13 %)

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
| plan actual (−30 %, mitad a 2x) | -3.04 $ · 9 % (nec. 65 %) · t -49.7 · 1701 | -1.58 $ · 18 % (nec. 55 %) · t -14.5 · 486 | -2.40 $ · 10 % (nec. 54 %) · t -19.8 · 525 | -1.04 $ · 16 % (nec. 37 %) · t -18.9 · 2226 | -0.89 $ · 23 % (nec. 45 %) · t -5.7 · 196 | -2.96 $ · 11 % (nec. 71 %) · t -20.6 · 257 | -2.30 $ · 9 % (nec. 56 %) · t -25.3 · 866 | -0.49 $ · 7 % (nec. 33 %) · t -3.9 · 68 |
| todo a +20 %, stop −30 % | -1.02 $ · 63 % (nec. 86 %) · t -17.7 · 1701 | -0.70 $ · 58 % (nec. 82 %) · t -9.0 · 486 | -0.82 $ · 64 % (nec. 85 %) · t -8.6 · 525 | -0.79 $ · 45 % (nec. 77 %) · t -26.3 · 2226 | -0.68 $ · 49 % (nec. 77 %) · t -7.1 · 196 | -1.09 $ · 60 % (nec. 87 %) · t -7.7 · 257 | -1.35 $ · 48 % (nec. 84 %) · t -16.8 · 866 | -0.50 $ · 10 % (nec. 56 %) · t -4.5 · 68 |
| todo a +30 %, stop −20 % | -1.26 $ · 49 % (nec. 76 %) · t -19.5 · 1701 | -0.73 $ · 41 % (nec. 65 %) · t -9.0 · 486 | -0.86 $ · 51 % (nec. 73 %) · t -8.3 · 525 | -0.76 $ · 30 % (nec. 59 %) · t -26.1 · 2226 | -0.70 $ · 29 % (nec. 58 %) · t -8.3 · 196 | -1.26 $ · 46 % (nec. 76 %) · t -8.2 · 257 | -1.33 $ · 40 % (nec. 74 %) · t -15.5 · 866 | -0.50 $ · 9 % (nec. 46 %) · t -4.4 · 68 |
| todo a +50 %, stop −30 % | -1.78 $ · 37 % (nec. 67 %) · t -23.1 · 1701 | -0.77 $ · 38 % (nec. 55 %) · t -7.1 · 486 | -1.18 $ · 42 % (nec. 64 %) · t -8.9 · 525 | -0.85 $ · 27 % (nec. 49 %) · t -21.9 · 2226 | -0.62 $ · 34 % (nec. 51 %) · t -4.7 · 196 | -1.60 $ · 36 % (nec. 66 %) · t -8.9 · 257 | -1.46 $ · 35 % (nec. 64 %) · t -14.5 · 866 | -0.46 $ · 9 % (nec. 32 %) · t -3.5 · 68 |
| mitad a +30 %, resto a 2x o a 0 % | -1.79 $ · 32 % (nec. 68 %) · t -27.0 · 1701 | -0.88 $ · 44 % (nec. 70 %) · t -9.2 · 486 | -1.14 $ · 41 % (nec. 64 %) · t -9.5 · 525 | -0.85 $ · 36 % (nec. 67 %) · t -24.1 · 2226 | -0.75 $ · 39 % (nec. 66 %) · t -6.4 · 196 | -1.94 $ · 28 % (nec. 75 %) · t -13.1 · 257 | -1.39 $ · 34 % (nec. 62 %) · t -14.4 · 866 | -0.45 $ · 9 % (nec. 31 %) · t -3.4 · 68 |
| salir a los 30 min (stop −30 %) | +17.37 $ · 8 % (nec. 2 %) · t +0.9 · 1701 | -1.52 $ · 15 % (nec. 42 %) · t -10.8 · 486 | +61.21 $ · 8 % (nec. 0 %) · t +1.0 · 525 | -0.82 $ · 16 % (nec. 32 %) · t -12.0 · 2226 | -0.58 $ · 26 % (nec. 46 %) · t -4.4 · 196 | -3.04 $ · 9 % (nec. 82 %) · t -20.7 · 257 | -3.13 $ · 8 % (nec. 62 %) · t -34.7 · 866 | -0.50 $ · 1 % (nec. 74 %) · t -4.9 · 68 |
| mitad a 2x, resto trailing 40 % | +3.53 $ · 12 % (nec. 6 %) · t +0.6 · 1701 | -1.22 $ · 19 % (nec. 39 %) · t -9.5 · 486 | +16.66 $ · 15 % (nec. 2 %) · t +0.9 · 525 | -0.93 $ · 16 % (nec. 32 %) · t -17.0 · 2226 | -0.78 $ · 23 % (nec. 41 %) · t -5.1 · 196 | -2.88 $ · 11 % (nec. 62 %) · t -18.6 · 257 | -2.09 $ · 11 % (nec. 43 %) · t -18.6 · 866 | -0.44 $ · 7 % (nec. 25 %) · t -3.1 · 68 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
