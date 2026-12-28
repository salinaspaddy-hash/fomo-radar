# Prueba en papel del radar

Actualizado: 2026-12-28 09:49 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2251** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2251 | 13.3 % | 71 % | 15.5 % | -7786.76 $ | -7853.08 $ | -3.489 $ | -62.2 |
| Alertas de explosión | 1492 | 10.7 % | 73 % | 13.9 % | -5604.21 $ | -5645.94 $ | -3.784 $ | -61.7 |
| Momentum | 731 | 17.8 % | 67 % | 18.9 % | -2166.74 $ | -2190.86 $ | -2.997 $ | -26.3 |
| Smart money | 28 | 39.3 % | 60 % | 7.1 % | -15.81 $ | -16.28 $ | -0.581 $ | -1.6 |
| Filtro ENTRAR YA | 139 | 18.0 % | 53 % | 20.9 % | -287.41 $ | -299.57 $ | -2.155 $ | -7.6 |
| Sin filtro ENTRAR YA | 2112 | 13.0 % | 72 % | 15.1 % | -7499.35 $ | -7553.51 $ | -3.576 $ | -63.5 |
| Anti-scam (todas) | 766 | 16.4 % | 58 % | 16.2 % | -1857.60 $ | -1910.61 $ | -2.494 $ | -23.3 |
| **Anti-scam desde 17/12 17:00** | 747 | 16.2 % | 58 % | 16.2 % | -1835.41 $ | -1887.54 $ | -2.527 $ | -23.5 |
| Rechazadas por anti-scam | 1485 | 11.7 % | 79 % | 15.1 % | -5929.16 $ | -5942.47 $ | -4.002 $ | -66.0 |
| **Anti-scam v2 desde 17/12 18:50** | 521 | 15.5 % | 56 % | 14.8 % | -1244.91 $ | -1280.25 $ | -2.457 $ | -18.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 1670 | 12.6 % | 76 % | 15.9 % | -6378.18 $ | -6407.08 $ | -3.837 $ | -64.0 |

Cierres: liquidez desaparecida (rug): 1578, stop -30 %: 484, TP hecho; resto al stop: 100, cierre a las 24h: 89

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 296 | 12.8 % | 71 % | -949.93 $ | -971.64 $ | -3.283 $ | -22.9 |
| Azar + anti-scam v1 · plan | 271 | 14.0 % | 71 % | -832.43 $ | -853.26 $ | -3.149 $ | -20.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1010 | 19.9 % | 61 % | -2561.26 $ | -2596.58 $ | -2.571 $ | -23.1 |
| 20 holders + anti-scam v2 · plan | 426 | 16.7 % | 46 % | -837.37 $ | -864.33 $ | -2.029 $ | -11.6 |
| Control sin filtro · plan | 796 | 0.6 % | 34 % | -3312.85 $ | -3354.70 $ | -4.214 $ | -53.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 15 · confluencia 92

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 228 | 23.7 % | 39 % | -178.92 $ | -194.85 $ | -0.855 $ | -4.0 |
| Copia top semanal · espejo | 224 | 24.1 % | 38 % | -162.59 $ | -178.46 $ | -0.797 $ | -3.3 |
| Copia backtest+ · plan | 26 | 23.1 % | 25 % | -1.83 $ | -3.87 $ | -0.149 $ | -0.2 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 198 | 24.7 % | 43 % | -169.31 $ | -182.97 $ | -0.924 $ | -4.1 |
| Copia con 2+ traders vigilados · plan | 12 | 33.3 % | 39 % | -3.39 $ | -3.94 $ | -0.328 $ | -0.3 |
| Copia anti-scam v2 · plan | 200 | 24.0 % | 39 % | -149.70 $ | -163.20 $ | -0.816 $ | -3.9 |
| Copia anti-scam v2 · espejo | 198 | 24.7 % | 39 % | -137.94 $ | -151.62 $ | -0.766 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 2833 | 15.2 % | 33 % | -3778.83 $ | -3998.78 $ | -1.412 $ | -18.4 |
| Confluencia (3+ top) · plan | 3391 | 15.1 % | 34 % | -4764.33 $ | -5024.46 $ | -1.482 $ | -21.6 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Deestar (+10 %)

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
| plan actual (−30 %, mitad a 2x) | -3.10 $ · 8 % (nec. 65 %) · t -50.1 · 1628 | -1.59 $ · 18 % (nec. 55 %) · t -14.3 · 474 | -2.41 $ · 10 % (nec. 53 %) · t -19.6 · 508 | -1.04 $ · 16 % (nec. 36 %) · t -18.4 · 2130 | -0.86 $ · 24 % (nec. 45 %) · t -5.3 · 188 | -2.90 $ · 11 % (nec. 71 %) · t -19.5 · 245 | -2.32 $ · 10 % (nec. 55 %) · t -24.6 · 821 | -0.48 $ · 7 % (nec. 33 %) · t -3.8 · 67 |
| todo a +20 %, stop −30 % | -1.05 $ · 63 % (nec. 86 %) · t -17.7 · 1628 | -0.71 $ · 58 % (nec. 82 %) · t -9.0 · 474 | -0.81 $ · 64 % (nec. 85 %) · t -8.5 · 508 | -0.79 $ · 45 % (nec. 77 %) · t -25.7 · 2130 | -0.67 $ · 49 % (nec. 77 %) · t -6.8 · 188 | -1.00 $ · 62 % (nec. 87 %) · t -7.1 · 245 | -1.38 $ · 47 % (nec. 84 %) · t -16.6 · 821 | -0.50 $ · 10 % (nec. 55 %) · t -4.4 · 67 |
| todo a +30 %, stop −20 % | -1.30 $ · 48 % (nec. 76 %) · t -19.6 · 1628 | -0.75 $ · 41 % (nec. 66 %) · t -9.1 · 474 | -0.87 $ · 51 % (nec. 73 %) · t -8.2 · 508 | -0.75 $ · 30 % (nec. 59 %) · t -25.4 · 2130 | -0.69 $ · 29 % (nec. 58 %) · t -8.0 · 188 | -1.18 $ · 47 % (nec. 76 %) · t -7.5 · 245 | -1.35 $ · 40 % (nec. 74 %) · t -15.3 · 821 | -0.49 $ · 9 % (nec. 46 %) · t -4.3 · 67 |
| todo a +50 %, stop −30 % | -1.83 $ · 37 % (nec. 67 %) · t -23.3 · 1628 | -0.79 $ · 38 % (nec. 56 %) · t -7.2 · 474 | -1.18 $ · 43 % (nec. 64 %) · t -8.7 · 508 | -0.85 $ · 27 % (nec. 49 %) · t -21.4 · 2130 | -0.60 $ · 35 % (nec. 51 %) · t -4.5 · 188 | -1.53 $ · 37 % (nec. 66 %) · t -8.3 · 245 | -1.49 $ · 35 % (nec. 64 %) · t -14.5 · 821 | -0.45 $ · 9 % (nec. 32 %) · t -3.4 · 67 |
| mitad a +30 %, resto a 2x o a 0 % | -1.83 $ · 31 % (nec. 68 %) · t -27.1 · 1628 | -0.90 $ · 44 % (nec. 70 %) · t -9.2 · 474 | -1.15 $ · 40 % (nec. 64 %) · t -9.4 · 508 | -0.85 $ · 37 % (nec. 67 %) · t -23.5 · 2130 | -0.72 $ · 40 % (nec. 66 %) · t -6.0 · 188 | -1.86 $ · 30 % (nec. 74 %) · t -12.3 · 245 | -1.42 $ · 33 % (nec. 62 %) · t -14.3 · 821 | -0.45 $ · 9 % (nec. 31 %) · t -3.3 · 67 |
| salir a los 30 min (stop −30 %) | -3.25 $ · 7 % (nec. 35 %) · t -9.3 · 1628 | -1.51 $ · 16 % (nec. 42 %) · t -10.5 · 474 | -3.20 $ · 8 % (nec. 49 %) · t -22.6 · 508 | -0.83 $ · 16 % (nec. 32 %) · t -12.1 · 2130 | -0.55 $ · 26 % (nec. 45 %) · t -4.1 · 188 | -3.00 $ · 10 % (nec. 82 %) · t -19.9 · 245 | -3.16 $ · 8 % (nec. 61 %) · t -33.8 · 821 | -0.50 $ · 1 % (nec. 74 %) · t -4.8 · 67 |
| mitad a 2x, resto trailing 40 % | -2.66 $ · 11 % (nec. 42 %) · t -14.2 · 1628 | -1.22 $ · 19 % (nec. 39 %) · t -9.3 · 474 | -2.10 $ · 14 % (nec. 44 %) · t -15.0 · 508 | -0.94 $ · 16 % (nec. 32 %) · t -16.8 · 2130 | -0.75 $ · 24 % (nec. 41 %) · t -4.7 · 188 | -2.81 $ · 11 % (nec. 62 %) · t -17.6 · 245 | -2.10 $ · 11 % (nec. 43 %) · t -17.9 · 821 | -0.44 $ · 7 % (nec. 25 %) · t -3.0 · 67 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
