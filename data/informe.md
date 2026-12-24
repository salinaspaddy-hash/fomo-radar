# Prueba en papel del radar

Actualizado: 2026-12-24 20:35 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1577** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1577 | 12.2 % | 71 % | 13.9 % | -5563.48 $ | -5610.60 $ | -3.558 $ | -55.3 |
| Alertas de explosión | 1019 | 9.4 % | 73 % | 12.5 % | -3912.91 $ | -3941.56 $ | -3.868 $ | -54.2 |
| Momentum | 536 | 16.2 % | 66 % | 17.0 % | -1630.66 $ | -1648.78 $ | -3.076 $ | -24.3 |
| Smart money | 22 | 40.9 % | 73 % | 4.5 % | -19.92 $ | -20.26 $ | -0.921 $ | -2.6 |
| Filtro ENTRAR YA | 103 | 18.4 % | 52 % | 20.4 % | -214.53 $ | -223.53 $ | -2.170 $ | -6.1 |
| Sin filtro ENTRAR YA | 1474 | 11.7 % | 73 % | 13.4 % | -5348.96 $ | -5387.07 $ | -3.655 $ | -57.6 |
| Anti-scam (todas) | 588 | 15.8 % | 60 % | 15.1 % | -1509.59 $ | -1547.94 $ | -2.633 $ | -22.4 |
| **Anti-scam desde 17/12 17:00** | 569 | 15.5 % | 61 % | 15.1 % | -1487.39 $ | -1524.87 $ | -2.680 $ | -22.6 |
| Rechazadas por anti-scam | 989 | 10.0 % | 79 % | 13.1 % | -4053.89 $ | -4062.66 $ | -4.108 $ | -59.2 |
| **Anti-scam v2 desde 17/12 18:50** | 403 | 15.6 % | 60 % | 14.4 % | -1018.09 $ | -1044.29 $ | -2.591 $ | -18.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 1114 | 10.9 % | 76 % | 14.0 % | -4381.72 $ | -4400.55 $ | -3.950 $ | -56.8 |

Cierres: liquidez desaparecida (rug): 1088, stop -30 %: 361, TP hecho; resto al stop: 66, cierre a las 24h: 62

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 185 | 14.1 % | 69 % | -573.08 $ | -586.64 $ | -3.171 $ | -16.7 |
| Azar + anti-scam v1 · plan | 166 | 15.7 % | 69 % | -481.21 $ | -494.21 $ | -2.977 $ | -14.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 731 | 18.9 % | 64 % | -1965.25 $ | -1989.12 $ | -2.721 $ | -22.3 |
| 20 holders + anti-scam v2 · plan | 300 | 16.7 % | 50 % | -609.16 $ | -627.58 $ | -2.092 $ | -10.8 |
| Control sin filtro · plan | 463 | 0.6 % | 31 % | -1854.47 $ | -1880.31 $ | -4.061 $ | -36.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 12 · confluencia 126

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 128 | 24.2 % | 38 % | -89.02 $ | -99.57 $ | -0.778 $ | -2.7 |
| Copia top semanal · espejo | 123 | 22.0 % | 38 % | -95.91 $ | -105.89 $ | -0.861 $ | -2.8 |
| Copia backtest+ · plan | 6 | 0.0 % | – | -8.87 $ | -9.52 $ | -1.587 $ | -3.3 |
| Copia backtest+ · espejo | 5 | 0.0 % | – | -4.64 $ | -5.22 $ | -1.044 $ | -1.8 |
| Copia resto del top · espejo | 118 | 22.9 % | 38 % | -91.27 $ | -100.67 $ | -0.853 $ | -2.7 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 112 | 23.2 % | 38 % | -85.93 $ | -94.59 $ | -0.845 $ | -3.1 |
| Copia anti-scam v2 · espejo | 107 | 20.6 % | 42 % | -102.29 $ | -110.53 $ | -1.033 $ | -3.9 |
| Confluencia anti-scam v2 · plan | 1993 | 15.4 % | 33 % | -2711.65 $ | -2862.68 $ | -1.436 $ | -15.4 |
| Confluencia (3+ top) · plan | 2350 | 14.9 % | 33 % | -3376.03 $ | -3552.47 $ | -1.512 $ | -17.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 15. Con backtest positivo (copia a 60 s, 7 días): Crypton_on_x (+5 %), Js2112 (+11 %), TermiApes (+10 %)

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
| plan actual (−30 %, mitad a 2x) | -3.28 $ · 7 % (nec. 67 %) · t -42.9 · 994 | -1.77 $ · 18 % (nec. 59 %) · t -12.0 · 288 | -2.58 $ · 9 % (nec. 56 %) · t -17.3 · 340 | -0.98 $ · 17 % (nec. 36 %) · t -12.7 · 1233 | -1.05 $ · 18 % (nec. 44 %) · t -5.2 · 92 | -2.98 $ · 12 % (nec. 70 %) · t -14.5 · 143 | -2.52 $ · 9 % (nec. 62 %) · t -23.9 · 573 | -0.44 $ · 8 % (nec. 36 %) · t -3.4 · 49 |
| todo a +20 %, stop −30 % | -1.22 $ · 60 % (nec. 87 %) · t -15.5 · 994 | -0.80 $ · 57 % (nec. 82 %) · t -7.5 · 288 | -0.87 $ · 64 % (nec. 85 %) · t -7.3 · 340 | -0.76 $ · 47 % (nec. 77 %) · t -18.8 · 1233 | -0.76 $ · 46 % (nec. 77 %) · t -5.7 · 92 | -0.94 $ · 66 % (nec. 88 %) · t -4.9 · 143 | -1.57 $ · 45 % (nec. 85 %) · t -15.3 · 573 | -0.42 $ · 12 % (nec. 53 %) · t -3.7 · 49 |
| todo a +30 %, stop −20 % | -1.49 $ · 46 % (nec. 77 %) · t -17.1 · 994 | -0.86 $ · 40 % (nec. 67 %) · t -7.5 · 288 | -0.95 $ · 51 % (nec. 74 %) · t -7.1 · 340 | -0.76 $ · 30 % (nec. 59 %) · t -19.2 · 1233 | -0.73 $ · 28 % (nec. 58 %) · t -5.9 · 92 | -1.03 $ · 54 % (nec. 77 %) · t -4.9 · 143 | -1.51 $ · 38 % (nec. 75 %) · t -13.9 · 573 | -0.43 $ · 10 % (nec. 46 %) · t -3.6 · 49 |
| todo a +50 %, stop −30 % | -1.93 $ · 36 % (nec. 67 %) · t -19.0 · 994 | -0.91 $ · 37 % (nec. 57 %) · t -6.2 · 288 | -1.20 $ · 43 % (nec. 64 %) · t -7.1 · 340 | -0.83 $ · 28 % (nec. 50 %) · t -15.7 · 1233 | -0.80 $ · 29 % (nec. 52 %) · t -4.5 · 92 | -1.46 $ · 42 % (nec. 68 %) · t -5.7 · 143 | -1.66 $ · 33 % (nec. 65 %) · t -13.3 · 573 | -0.39 $ · 10 % (nec. 32 %) · t -2.8 · 49 |
| mitad a +30 %, resto a 2x o a 0 % | -2.02 $ · 30 % (nec. 70 %) · t -23.1 · 994 | -1.06 $ · 42 % (nec. 71 %) · t -8.3 · 288 | -1.28 $ · 39 % (nec. 65 %) · t -8.6 · 340 | -0.81 $ · 37 % (nec. 65 %) · t -16.7 · 1233 | -0.82 $ · 38 % (nec. 69 %) · t -5.2 · 92 | -1.78 $ · 32 % (nec. 72 %) · t -8.5 · 143 | -1.58 $ · 31 % (nec. 62 %) · t -12.9 · 573 | -0.40 $ · 10 % (nec. 33 %) · t -2.8 · 49 |
| salir a los 30 min (stop −30 %) | -3.80 $ · 6 % (nec. 57 %) · t -46.8 · 994 | -1.70 $ · 15 % (nec. 43 %) · t -8.7 · 288 | -3.32 $ · 7 % (nec. 50 %) · t -19.5 · 340 | -0.75 $ · 17 % (nec. 31 %) · t -7.4 · 1233 | -0.65 $ · 26 % (nec. 51 %) · t -3.8 · 92 | -3.24 $ · 10 % (nec. 83 %) · t -16.3 · 143 | -3.40 $ · 6 % (nec. 74 %) · t -35.3 · 573 | -0.46 $ · 0 % · t -4.5 · 49 |
| mitad a 2x, resto trailing 40 % | -3.03 $ · 10 % (nec. 50 %) · t -32.2 · 994 | -1.37 $ · 20 % (nec. 42 %) · t -7.8 · 288 | -2.25 $ · 13 % (nec. 44 %) · t -13.1 · 340 | -0.87 $ · 18 % (nec. 33 %) · t -11.3 · 1233 | -0.99 $ · 20 % (nec. 42 %) · t -4.9 · 92 | -2.95 $ · 12 % (nec. 66 %) · t -14.2 · 143 | -2.37 $ · 10 % (nec. 51 %) · t -20.0 · 573 | -0.41 $ · 8 % (nec. 29 %) · t -2.9 · 49 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
