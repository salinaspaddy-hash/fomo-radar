# Prueba en papel del radar

Actualizado: 2026-12-23 03:19 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1223** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1223 | 11.0 % | 71 % | 13.0 % | -4410.88 $ | -4447.02 $ | -3.636 $ | -50.8 |
| Alertas de explosión | 801 | 8.9 % | 73 % | 11.6 % | -3117.78 $ | -3139.23 $ | -3.919 $ | -49.6 |
| Momentum | 410 | 14.9 % | 67 % | 16.1 % | -1276.86 $ | -1291.33 $ | -3.150 $ | -22.1 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 76 | 18.4 % | 50 % | 19.7 % | -160.02 $ | -166.68 $ | -2.193 $ | -4.8 |
| Sin filtro ENTRAR YA | 1147 | 10.5 % | 73 % | 12.6 % | -4250.86 $ | -4280.34 $ | -3.732 $ | -53.8 |
| Anti-scam (todas) | 462 | 14.3 % | 61 % | 13.9 % | -1245.27 $ | -1274.69 $ | -2.759 $ | -21.0 |
| **Anti-scam desde 17/12 17:00** | 443 | 13.8 % | 61 % | 13.8 % | -1223.07 $ | -1251.62 $ | -2.825 $ | -21.4 |
| Rechazadas por anti-scam | 761 | 9.1 % | 79 % | 12.5 % | -3165.61 $ | -3172.33 $ | -4.169 $ | -54.2 |
| **Anti-scam v2 desde 17/12 18:50** | 311 | 13.8 % | 60 % | 13.2 % | -834.30 $ | -854.61 $ | -2.748 $ | -17.0 |
| Rechazadas por v2 (desde 17/12 18:50) | 852 | 9.9 % | 76 % | 13.3 % | -3412.90 $ | -3426.65 $ | -4.022 $ | -52.5 |

Cierres: liquidez desaparecida (rug): 852, stop -30 %: 276, TP hecho; resto al stop: 48, cierre a las 24h: 47

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 143 | 15.4 % | 69 % | -431.55 $ | -442.15 $ | -3.092 $ | -13.7 |
| Azar + anti-scam v1 · plan | 126 | 17.5 % | 68 % | -349.89 $ | -359.98 $ | -2.857 $ | -11.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 549 | 17.9 % | 67 % | -1594.02 $ | -1610.38 $ | -2.933 $ | -21.3 |
| 20 holders + anti-scam v2 · plan | 222 | 15.8 % | 54 % | -516.83 $ | -529.52 $ | -2.385 $ | -11.0 |
| Control sin filtro · plan | 307 | 0.3 % | 97 % | -1249.58 $ | -1266.93 $ | -4.127 $ | -37.4 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 110

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 95 | 20.0 % | 37 % | -84.89 $ | -91.94 $ | -0.968 $ | -2.9 |
| Copia top semanal · espejo | 101 | 21.8 % | 37 % | -76.49 $ | -84.54 $ | -0.837 $ | -2.5 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 99 | 22.2 % | 38 % | -75.45 $ | -83.25 $ | -0.841 $ | -2.4 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 83 | 18.1 % | 39 % | -88.35 $ | -93.94 $ | -1.132 $ | -3.8 |
| Copia anti-scam v2 · espejo | 90 | 20.0 % | 39 % | -80.95 $ | -87.65 $ | -0.974 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 1447 | 15.3 % | 33 % | -1987.24 $ | -2097.98 $ | -1.450 $ | -12.8 |
| Confluencia (3+ top) · plan | 1697 | 14.7 % | 33 % | -2477.52 $ | -2606.15 $ | -1.536 $ | -14.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): TermiApes (+27 %)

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
| plan actual (−30 %, mitad a 2x) | -3.41 $ · 6 % (nec. 66 %) · t -37.4 · 703 | -1.80 $ · 17 % (nec. 56 %) · t -9.1 · 190 | -2.74 $ · 8 % (nec. 54 %) · t -15.2 · 240 | -1.00 $ · 17 % (nec. 36 %) · t -9.3 · 736 | -1.06 $ · 20 % (nec. 47 %) · t -4.4 · 66 | -3.06 $ · 10 % (nec. 70 %) · t -12.9 · 105 | -2.80 $ · 7 % (nec. 72 %) · t -23.6 · 404 | -0.55 $ · 6 % (nec. 39 %) · t -3.0 · 32 |
| todo a +20 %, stop −30 % | -1.36 $ · 58 % (nec. 87 %) · t -14.2 · 703 | -0.88 $ · 54 % (nec. 82 %) · t -6.7 · 190 | -0.94 $ · 62 % (nec. 85 %) · t -6.5 · 240 | -0.80 $ · 47 % (nec. 78 %) · t -14.5 · 736 | -0.77 $ · 45 % (nec. 77 %) · t -4.7 · 66 | -1.00 $ · 65 % (nec. 88 %) · t -4.5 · 105 | -1.67 $ · 45 % (nec. 85 %) · t -13.4 · 404 | -0.52 $ · 9 % (nec. 60 %) · t -3.1 · 32 |
| todo a +30 %, stop −20 % | -1.62 $ · 45 % (nec. 78 %) · t -15.3 · 703 | -0.94 $ · 39 % (nec. 68 %) · t -6.5 · 190 | -1.00 $ · 50 % (nec. 74 %) · t -6.2 · 240 | -0.83 $ · 29 % (nec. 61 %) · t -15.5 · 736 | -0.75 $ · 27 % (nec. 59 %) · t -5.1 · 66 | -1.13 $ · 53 % (nec. 78 %) · t -4.5 · 105 | -1.65 $ · 38 % (nec. 76 %) · t -12.5 · 404 | -0.55 $ · 6 % (nec. 52 %) · t -3.3 · 32 |
| todo a +50 %, stop −30 % | -2.09 $ · 34 % (nec. 67 %) · t -17.2 · 703 | -1.05 $ · 34 % (nec. 57 %) · t -5.8 · 190 | -1.28 $ · 42 % (nec. 64 %) · t -6.4 · 240 | -0.90 $ · 28 % (nec. 51 %) · t -12.7 · 736 | -0.73 $ · 32 % (nec. 53 %) · t -3.4 · 66 | -1.58 $ · 41 % (nec. 69 %) · t -5.3 · 105 | -1.86 $ · 32 % (nec. 66 %) · t -12.4 · 404 | -0.54 $ · 6 % (nec. 38 %) · t -3.0 · 32 |
| mitad a +30 %, resto a 2x o a 0 % | -2.18 $ · 28 % (nec. 70 %) · t -21.1 · 703 | -1.21 $ · 39 % (nec. 74 %) · t -7.8 · 190 | -1.41 $ · 36 % (nec. 65 %) · t -8.0 · 240 | -0.87 $ · 37 % (nec. 67 %) · t -13.3 · 736 | -0.79 $ · 39 % (nec. 69 %) · t -4.1 · 66 | -1.87 $ · 30 % (nec. 71 %) · t -7.5 · 105 | -1.78 $ · 30 % (nec. 64 %) · t -12.3 · 404 | -0.52 $ · 6 % (nec. 32 %) · t -2.7 · 32 |
| salir a los 30 min (stop −30 %) | -3.87 $ · 5 % (nec. 53 %) · t -38.5 · 703 | -1.57 $ · 15 % (nec. 39 %) · t -5.9 · 190 | -3.37 $ · 6 % (nec. 43 %) · t -15.3 · 240 | -0.73 $ · 18 % (nec. 31 %) · t -4.9 · 736 | -0.57 $ · 29 % (nec. 55 %) · t -3.2 · 66 | -3.48 $ · 7 % (nec. 81 %) · t -15.7 · 105 | -3.62 $ · 5 % (nec. 79 %) · t -34.0 · 404 | -0.52 $ · 0 % · t -3.3 · 32 |
| mitad a 2x, resto trailing 40 % | -3.17 $ · 8 % (nec. 48 %) · t -28.2 · 703 | -1.43 $ · 18 % (nec. 39 %) · t -6.4 · 190 | -2.47 $ · 10 % (nec. 43 %) · t -12.3 · 240 | -0.90 $ · 17 % (nec. 32 %) · t -8.4 · 736 | -1.04 $ · 20 % (nec. 46 %) · t -4.6 · 66 | -3.08 $ · 10 % (nec. 73 %) · t -13.5 · 105 | -2.65 $ · 9 % (nec. 54 %) · t -19.5 · 404 | -0.53 $ · 6 % (nec. 33 %) · t -2.8 · 32 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
