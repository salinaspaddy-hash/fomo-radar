# Prueba en papel del radar

Actualizado: 2026-12-30 09:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2499** · abiertas: **19**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2499 | 13.9 % | 69 % | 16.3 % | -8418.20 $ | -8493.24 $ | -3.399 $ | -59.7 |
| Alertas de explosión | 1639 | 11.2 % | 70 % | 14.7 % | -6016.46 $ | -6063.83 $ | -3.700 $ | -56.1 |
| Momentum | 822 | 18.5 % | 67 % | 20.0 % | -2380.18 $ | -2407.26 $ | -2.929 $ | -27.2 |
| Smart money | 38 | 34.2 % | 57 % | 7.9 % | -21.56 $ | -22.15 $ | -0.583 $ | -2.1 |
| Filtro ENTRAR YA | 159 | 17.6 % | 53 % | 20.8 % | -331.11 $ | -345.16 $ | -2.171 $ | -8.2 |
| Sin filtro ENTRAR YA | 2340 | 13.7 % | 71 % | 16.0 % | -8087.09 $ | -8148.07 $ | -3.482 $ | -60.4 |
| Anti-scam (todas) | 838 | 16.9 % | 55 % | 16.3 % | -1917.23 $ | -1976.31 $ | -2.358 $ | -20.4 |
| **Anti-scam desde 17/12 17:00** | 819 | 16.7 % | 55 % | 16.4 % | -1895.03 $ | -1953.25 $ | -2.385 $ | -20.4 |
| Rechazadas por anti-scam | 1661 | 12.4 % | 79 % | 16.3 % | -6500.97 $ | -6516.92 $ | -3.923 $ | -67.0 |
| **Anti-scam v2 desde 17/12 18:50** | 574 | 16.4 % | 52 % | 15.0 % | -1265.84 $ | -1305.53 $ | -2.274 $ | -15.3 |
| Rechazadas por v2 (desde 17/12 18:50) | 1865 | 13.2 % | 76 % | 17.0 % | -6988.69 $ | -7021.95 $ | -3.765 $ | -65.5 |

Cierres: liquidez desaparecida (rug): 1738, stop -30 %: 541, TP hecho; resto al stop: 114, cierre a las 24h: 106

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 355 | 11.3 % | 69 % | -1146.83 $ | -1173.03 $ | -3.304 $ | -25.9 |
| Azar + anti-scam v1 · plan | 328 | 12.2 % | 69 % | -1019.12 $ | -1044.45 $ | -3.184 $ | -23.7 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1159 | 20.0 % | 58 % | -2768.64 $ | -2812.06 $ | -2.426 $ | -18.9 |
| 20 holders + anti-scam v2 · plan | 499 | 16.0 % | 46 % | -957.44 $ | -989.83 $ | -1.984 $ | -12.8 |
| Control sin filtro · plan | 983 | 0.8 % | 30 % | -4047.04 $ | -4097.72 $ | -4.169 $ | -55.7 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 10 · confluencia 119

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 265 | 22.3 % | 40 % | -242.05 $ | -260.57 $ | -0.983 $ | -5.2 |
| Copia top semanal · espejo | 262 | 22.9 % | 41 % | -249.40 $ | -267.57 $ | -1.021 $ | -4.7 |
| Copia backtest+ · plan | 27 | 22.2 % | 25 % | -3.77 $ | -5.92 $ | -0.219 $ | -0.3 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 236 | 23.3 % | 46 % | -256.12 $ | -272.08 $ | -1.153 $ | -5.7 |
| Copia con 2+ traders vigilados · plan | 17 | 29.4 % | 38 % | -7.01 $ | -7.83 $ | -0.460 $ | -0.6 |
| Copia anti-scam v2 · plan | 236 | 22.5 % | 40 % | -212.30 $ | -228.27 $ | -0.967 $ | -5.2 |
| Copia anti-scam v2 · espejo | 233 | 23.6 % | 43 % | -214.51 $ | -230.25 $ | -0.988 $ | -4.6 |
| Confluencia anti-scam v2 · plan | 3336 | 14.9 % | 33 % | -4611.72 $ | -4869.15 $ | -1.460 $ | -21.1 |
| Confluencia (3+ top) · plan | 4002 | 14.7 % | 34 % | -5850.98 $ | -6156.40 $ | -1.538 $ | -24.9 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 18. Con backtest positivo (copia a 60 s, 7 días): mistxyz (+14 %)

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
| plan actual (−30 %, mitad a 2x) | -2.81 $ · 10 % (nec. 56 %) · t -33.7 · 1933 | -1.45 $ · 18 % (nec. 49 %) · t -11.2 · 552 | -2.11 $ · 11 % (nec. 41 %) · t -10.4 · 607 | -1.04 $ · 16 % (nec. 37 %) · t -20.5 · 2540 | -0.92 $ · 22 % (nec. 45 %) · t -6.4 · 218 | -2.87 $ · 11 % (nec. 70 %) · t -21.4 · 302 | -2.17 $ · 11 % (nec. 56 %) · t -26.0 · 1014 | -0.55 $ · 6 % (nec. 34 %) · t -4.8 · 85 |
| todo a +20 %, stop −30 % | -0.95 $ · 64 % (nec. 86 %) · t -17.9 · 1933 | -0.67 $ · 58 % (nec. 81 %) · t -9.5 · 552 | -0.75 $ · 66 % (nec. 84 %) · t -8.7 · 607 | -0.80 $ · 44 % (nec. 77 %) · t -28.8 · 2540 | -0.71 $ · 47 % (nec. 76 %) · t -8.0 · 218 | -1.08 $ · 60 % (nec. 87 %) · t -8.4 · 302 | -1.23 $ · 50 % (nec. 83 %) · t -16.8 · 1014 | -0.55 $ · 9 % (nec. 56 %) · t -5.1 · 85 |
| todo a +30 %, stop −20 % | -1.17 $ · 50 % (nec. 76 %) · t -19.7 · 1933 | -0.69 $ · 41 % (nec. 65 %) · t -9.4 · 552 | -0.78 $ · 53 % (nec. 72 %) · t -8.1 · 607 | -0.75 $ · 29 % (nec. 59 %) · t -28.2 · 2540 | -0.72 $ · 28 % (nec. 58 %) · t -9.3 · 218 | -1.24 $ · 45 % (nec. 76 %) · t -8.7 · 302 | -1.20 $ · 42 % (nec. 73 %) · t -15.4 · 1014 | -0.55 $ · 7 % (nec. 47 %) · t -5.2 · 85 |
| todo a +50 %, stop −30 % | -1.65 $ · 39 % (nec. 67 %) · t -22.9 · 1933 | -0.74 $ · 38 % (nec. 55 %) · t -7.4 · 552 | -1.04 $ · 44 % (nec. 63 %) · t -8.5 · 607 | -0.85 $ · 26 % (nec. 49 %) · t -23.7 · 2540 | -0.65 $ · 33 % (nec. 51 %) · t -5.3 · 218 | -1.56 $ · 36 % (nec. 65 %) · t -9.4 · 302 | -1.28 $ · 38 % (nec. 63 %) · t -13.9 · 1014 | -0.53 $ · 7 % (nec. 33 %) · t -4.4 · 85 |
| mitad a +30 %, resto a 2x o a 0 % | -1.67 $ · 34 % (nec. 68 %) · t -26.8 · 1933 | -0.86 $ · 45 % (nec. 71 %) · t -9.9 · 552 | -1.02 $ · 42 % (nec. 64 %) · t -9.2 · 607 | -0.85 $ · 36 % (nec. 66 %) · t -26.1 · 2540 | -0.78 $ · 38 % (nec. 66 %) · t -7.2 · 218 | -1.85 $ · 30 % (nec. 73 %) · t -13.3 · 302 | -1.24 $ · 36 % (nec. 62 %) · t -14.0 · 1014 | -0.52 $ · 7 % (nec. 32 %) · t -4.3 · 85 |
| salir a los 30 min (stop −30 %) | +69.01 $ · 9 % (nec. 1 %) · t +1.6 · 1933 | -1.43 $ · 16 % (nec. 42 %) · t -10.9 · 552 | +52.97 $ · 9 % (nec. 1 %) · t +1.0 · 607 | -0.82 $ · 16 % (nec. 31 %) · t -12.7 · 2540 | -0.59 $ · 23 % (nec. 45 %) · t -4.9 · 218 | -2.89 $ · 10 % (nec. 76 %) · t -20.7 · 302 | -2.94 $ · 9 % (nec. 58 %) · t -33.5 · 1014 | -0.55 $ · 1 % (nec. 76 %) · t -5.4 · 85 |
| mitad a 2x, resto trailing 40 % | +19.00 $ · 13 % (nec. 2 %) · t +1.5 · 1933 | -1.21 $ · 19 % (nec. 40 %) · t -10.3 · 552 | +14.42 $ · 15 % (nec. 3 %) · t +0.9 · 607 | -0.93 $ · 16 % (nec. 33 %) · t -18.5 · 2540 | -0.82 $ · 22 % (nec. 41 %) · t -5.8 · 218 | -2.78 $ · 11 % (nec. 60 %) · t -19.1 · 302 | +25.97 $ · 13 % (nec. 1 %) · t +0.9 · 1014 | -0.51 $ · 6 % (nec. 26 %) · t -4.0 · 85 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
