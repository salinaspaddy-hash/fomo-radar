# Prueba en papel del radar

Actualizado: 2026-12-26 12:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1942** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1942 | 12.5 % | 70 % | 14.2 % | -6856.81 $ | -6915.06 $ | -3.561 $ | -60.5 |
| Alertas de explosión | 1283 | 9.7 % | 72 % | 12.6 % | -4903.12 $ | -4940.01 $ | -3.850 $ | -59.3 |
| Momentum | 636 | 16.8 % | 67 % | 17.6 % | -1938.84 $ | -1959.85 $ | -3.082 $ | -26.1 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 124 | 18.5 % | 53 % | 21.8 % | -255.56 $ | -266.42 $ | -2.149 $ | -6.8 |
| Sin filtro ENTRAR YA | 1818 | 12.0 % | 72 % | 13.7 % | -6601.26 $ | -6648.64 $ | -3.657 $ | -62.5 |
| Anti-scam (todas) | 696 | 15.7 % | 60 % | 15.5 % | -1781.21 $ | -1828.21 $ | -2.627 $ | -24.5 |
| **Anti-scam desde 17/12 17:00** | 677 | 15.4 % | 60 % | 15.5 % | -1759.02 $ | -1805.15 $ | -2.666 $ | -24.7 |
| Rechazadas por anti-scam | 1246 | 10.7 % | 78 % | 13.5 % | -5075.60 $ | -5086.84 $ | -4.083 $ | -62.8 |
| **Anti-scam v2 desde 17/12 18:50** | 475 | 14.9 % | 60 % | 14.5 % | -1209.09 $ | -1240.71 $ | -2.612 $ | -20.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 1407 | 11.6 % | 75 % | 14.4 % | -5484.04 $ | -5508.59 $ | -3.915 $ | -60.7 |

Cierres: liquidez desaparecida (rug): 1358, stop -30 %: 430, TP hecho; resto al stop: 81, cierre a las 24h: 73

**Mejores:** LAMPORT (+23.93 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 242 | 13.2 % | 72 % | -778.07 $ | -795.59 $ | -3.288 $ | -20.5 |
| Azar + anti-scam v1 · plan | 220 | 14.5 % | 71 % | -675.86 $ | -692.63 $ | -3.148 $ | -18.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 881 | 18.4 % | 65 % | -2411.27 $ | -2439.53 $ | -2.769 $ | -25.6 |
| 20 holders + anti-scam v2 · plan | 365 | 15.6 % | 51 % | -788.96 $ | -810.66 $ | -2.221 $ | -13.0 |
| Control sin filtro · plan | 617 | 0.6 % | 37 % | -2523.60 $ | -2556.74 $ | -4.144 $ | -45.9 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 19 · confluencia 102

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 152 | 24.3 % | 39 % | -107.80 $ | -119.74 $ | -0.788 $ | -3.1 |
| Copia top semanal · espejo | 150 | 23.3 % | 39 % | -110.54 $ | -121.97 $ | -0.813 $ | -3.0 |
| Copia backtest+ · plan | 9 | 11.1 % | 47 % | -10.92 $ | -11.68 $ | -1.298 $ | -2.5 |
| Copia backtest+ · espejo | 8 | 12.5 % | 38 % | -7.03 $ | -7.69 $ | -0.961 $ | -1.4 |
| Copia resto del top · espejo | 142 | 23.9 % | 39 % | -103.51 $ | -114.28 $ | -0.805 $ | -2.8 |
| Copia con 2+ traders vigilados · plan | 4 | 75.0 % | 31 % | +10.32 $ | +10.01 $ | +2.504 $ | +1.2 |
| Copia anti-scam v2 · plan | 134 | 23.1 % | 40 % | -110.13 $ | -120.07 $ | -0.896 $ | -3.9 |
| Copia anti-scam v2 · espejo | 132 | 22.7 % | 42 % | -112.10 $ | -121.59 $ | -0.921 $ | -3.7 |
| Confluencia anti-scam v2 · plan | 2395 | 15.3 % | 33 % | -3177.61 $ | -3361.61 $ | -1.404 $ | -16.6 |
| Confluencia (3+ top) · plan | 2853 | 15.1 % | 34 % | -3996.30 $ | -4213.77 $ | -1.477 $ | -19.5 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 20. Con backtest positivo (copia a 60 s, 7 días): CryptoHood55 (+15 %), TermiApes (+27 %), BasedShillBH (+1 %)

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
| plan actual (−30 %, mitad a 2x) | -3.23 $ · 8 % (nec. 67 %) · t -48.5 · 1318 | -1.73 $ · 18 % (nec. 59 %) · t -14.3 · 388 | -2.53 $ · 9 % (nec. 55 %) · t -19.3 · 424 | -1.02 $ · 16 % (nec. 36 %) · t -15.9 · 1706 | -0.95 $ · 23 % (nec. 48 %) · t -5.7 · 123 | -2.97 $ · 12 % (nec. 73 %) · t -17.4 · 193 | -2.53 $ · 9 % (nec. 64 %) · t -26.5 · 694 | -0.47 $ · 8 % (nec. 33 %) · t -3.3 · 59 |
| todo a +20 %, stop −30 % | -1.18 $ · 61 % (nec. 87 %) · t -17.4 · 1318 | -0.79 $ · 57 % (nec. 82 %) · t -8.7 · 388 | -0.88 $ · 63 % (nec. 85 %) · t -8.1 · 424 | -0.80 $ · 45 % (nec. 77 %) · t -23.3 · 1706 | -0.78 $ · 44 % (nec. 77 %) · t -6.9 · 123 | -0.92 $ · 66 % (nec. 87 %) · t -5.7 · 193 | -1.54 $ · 45 % (nec. 85 %) · t -16.6 · 694 | -0.49 $ · 12 % (nec. 56 %) · t -3.9 · 59 |
| todo a +30 %, stop −20 % | -1.43 $ · 47 % (nec. 77 %) · t -19.1 · 1318 | -0.82 $ · 40 % (nec. 67 %) · t -8.5 · 388 | -0.93 $ · 51 % (nec. 74 %) · t -7.8 · 424 | -0.78 $ · 29 % (nec. 59 %) · t -23.4 · 1706 | -0.69 $ · 29 % (nec. 59 %) · t -6.7 · 123 | -1.09 $ · 51 % (nec. 77 %) · t -6.0 · 193 | -1.52 $ · 38 % (nec. 75 %) · t -15.4 · 694 | -0.49 $ · 10 % (nec. 46 %) · t -3.8 · 59 |
| todo a +50 %, stop −30 % | -1.96 $ · 35 % (nec. 67 %) · t -22.3 · 1318 | -0.90 $ · 37 % (nec. 57 %) · t -7.2 · 388 | -1.23 $ · 42 % (nec. 64 %) · t -8.2 · 424 | -0.88 $ · 26 % (nec. 49 %) · t -19.6 · 1706 | -0.70 $ · 32 % (nec. 52 %) · t -4.5 · 123 | -1.43 $ · 41 % (nec. 67 %) · t -6.7 · 193 | -1.69 $ · 33 % (nec. 65 %) · t -14.9 · 694 | -0.44 $ · 10 % (nec. 32 %) · t -3.0 · 59 |
| mitad a +30 %, resto a 2x o a 0 % | -1.97 $ · 30 % (nec. 69 %) · t -26.1 · 1318 | -1.01 $ · 43 % (nec. 71 %) · t -9.1 · 388 | -1.23 $ · 39 % (nec. 65 %) · t -9.1 · 424 | -0.86 $ · 36 % (nec. 66 %) · t -21.0 · 1706 | -0.75 $ · 38 % (nec. 65 %) · t -5.2 · 123 | -1.84 $ · 31 % (nec. 75 %) · t -10.6 · 193 | -1.60 $ · 31 % (nec. 63 %) · t -14.6 · 694 | -0.43 $ · 10 % (nec. 31 %) · t -2.8 · 59 |
| salir a los 30 min (stop −30 %) | -3.70 $ · 6 % (nec. 54 %) · t -49.6 · 1318 | -1.64 $ · 15 % (nec. 42 %) · t -9.9 · 388 | -3.29 $ · 7 % (nec. 47 %) · t -20.7 · 424 | -0.78 $ · 17 % (nec. 31 %) · t -9.6 · 1706 | -0.37 $ · 28 % (nec. 39 %) · t -2.0 · 123 | -3.12 $ · 11 % (nec. 81 %) · t -18.1 · 193 | -3.35 $ · 7 % (nec. 72 %) · t -37.5 · 694 | -0.53 $ · 0 % · t -4.5 · 59 |
| mitad a 2x, resto trailing 40 % | -2.97 $ · 10 % (nec. 50 %) · t -36.1 · 1318 | -1.32 $ · 19 % (nec. 40 %) · t -8.8 · 388 | -2.22 $ · 13 % (nec. 44 %) · t -14.6 · 424 | -0.92 $ · 17 % (nec. 32 %) · t -14.4 · 1706 | -0.76 $ · 24 % (nec. 40 %) · t -3.9 · 123 | -2.90 $ · 12 % (nec. 65 %) · t -16.0 · 193 | -2.37 $ · 11 % (nec. 51 %) · t -21.8 · 694 | -0.42 $ · 8 % (nec. 25 %) · t -2.6 · 59 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
