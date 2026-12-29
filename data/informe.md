# Prueba en papel del radar

Actualizado: 2026-12-29 22:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2465** · abiertas: **14**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2465 | 13.8 % | 69 % | 16.3 % | -8321.90 $ | -8395.71 $ | -3.406 $ | -59.3 |
| Alertas de explosión | 1618 | 11.2 % | 70 % | 14.8 % | -5939.49 $ | -5986.23 $ | -3.700 $ | -55.6 |
| Momentum | 810 | 18.0 % | 66 % | 19.6 % | -2361.22 $ | -2387.82 $ | -2.948 $ | -27.1 |
| Smart money | 37 | 35.1 % | 58 % | 8.1 % | -21.19 $ | -21.66 $ | -0.585 $ | -2.0 |
| Filtro ENTRAR YA | 156 | 17.3 % | 52 % | 20.5 % | -328.43 $ | -342.24 $ | -2.194 $ | -8.2 |
| Sin filtro ENTRAR YA | 2309 | 13.6 % | 70 % | 16.0 % | -7993.47 $ | -8053.47 $ | -3.488 $ | -60.0 |
| Anti-scam (todas) | 827 | 16.8 % | 54 % | 16.3 % | -1904.06 $ | -1962.26 $ | -2.373 $ | -20.3 |
| **Anti-scam desde 17/12 17:00** | 808 | 16.6 % | 54 % | 16.3 % | -1881.86 $ | -1939.19 $ | -2.400 $ | -20.3 |
| Rechazadas por anti-scam | 1638 | 12.3 % | 79 % | 16.2 % | -6417.84 $ | -6433.46 $ | -3.928 $ | -66.5 |
| **Anti-scam v2 desde 17/12 18:50** | 567 | 16.2 % | 51 % | 15.0 % | -1257.46 $ | -1296.71 $ | -2.287 $ | -15.2 |
| Rechazadas por v2 (desde 17/12 18:50) | 1838 | 13.1 % | 76 % | 16.9 % | -6900.77 $ | -6933.25 $ | -3.772 $ | -65.1 |

Cierres: liquidez desaparecida (rug): 1718, stop -30 %: 532, TP hecho; resto al stop: 111, cierre a las 24h: 104

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 340 | 11.5 % | 69 % | -1094.68 $ | -1119.76 $ | -3.293 $ | -25.1 |
| Azar + anti-scam v1 · plan | 314 | 12.4 % | 69 % | -972.08 $ | -996.27 $ | -3.173 $ | -22.9 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1135 | 19.8 % | 58 % | -2738.67 $ | -2781.06 $ | -2.450 $ | -18.8 |
| 20 holders + anti-scam v2 · plan | 487 | 16.2 % | 47 % | -946.52 $ | -978.18 $ | -2.009 $ | -12.8 |
| Control sin filtro · plan | 938 | 0.5 % | 33 % | -3901.75 $ | -3949.87 $ | -4.211 $ | -59.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 9 · confluencia 87

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 258 | 22.9 % | 40 % | -222.39 $ | -240.44 $ | -0.932 $ | -4.9 |
| Copia top semanal · espejo | 253 | 23.7 % | 41 % | -225.36 $ | -242.94 $ | -0.960 $ | -4.3 |
| Copia backtest+ · plan | 27 | 22.2 % | 25 % | -3.77 $ | -5.92 $ | -0.219 $ | -0.3 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 227 | 24.2 % | 46 % | -232.08 $ | -247.44 $ | -1.090 $ | -5.3 |
| Copia con 2+ traders vigilados · plan | 15 | 33.3 % | 39 % | -4.02 $ | -4.74 $ | -0.316 $ | -0.4 |
| Copia anti-scam v2 · plan | 229 | 23.1 % | 40 % | -192.64 $ | -208.14 $ | -0.909 $ | -4.8 |
| Copia anti-scam v2 · espejo | 224 | 24.6 % | 42 % | -190.47 $ | -205.61 $ | -0.918 $ | -4.1 |
| Confluencia anti-scam v2 · plan | 3197 | 15.1 % | 33 % | -4355.79 $ | -4602.97 $ | -1.440 $ | -20.4 |
| Confluencia (3+ top) · plan | 3834 | 14.9 % | 34 % | -5549.07 $ | -5841.70 $ | -1.524 $ | -24.2 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 20. Con backtest positivo (copia a 60 s, 7 días): nftimm (+11 %), Deestar (+11 %), Preshhz (+1 %)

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
| plan actual (−30 %, mitad a 2x) | -2.84 $ · 10 % (nec. 56 %) · t -33.7 · 1884 | -1.45 $ · 18 % (nec. 49 %) · t -10.9 · 535 | -2.12 $ · 11 % (nec. 41 %) · t -10.2 · 592 | -1.05 $ · 16 % (nec. 38 %) · t -20.8 · 2462 | -0.90 $ · 22 % (nec. 45 %) · t -6.2 · 214 | -2.89 $ · 11 % (nec. 70 %) · t -20.8 · 283 | -2.22 $ · 11 % (nec. 56 %) · t -26.2 · 980 | -0.56 $ · 6 % (nec. 35 %) · t -4.6 · 82 |
| todo a +20 %, stop −30 % | -0.95 $ · 64 % (nec. 86 %) · t -17.8 · 1884 | -0.66 $ · 59 % (nec. 81 %) · t -9.2 · 535 | -0.76 $ · 65 % (nec. 84 %) · t -8.7 · 592 | -0.79 $ · 44 % (nec. 77 %) · t -28.1 · 2462 | -0.71 $ · 47 % (nec. 77 %) · t -7.8 · 214 | -1.12 $ · 60 % (nec. 87 %) · t -8.2 · 283 | -1.27 $ · 49 % (nec. 84 %) · t -17.0 · 980 | -0.56 $ · 10 % (nec. 57 %) · t -5.0 · 82 |
| todo a +30 %, stop −20 % | -1.18 $ · 50 % (nec. 76 %) · t -19.5 · 1884 | -0.69 $ · 41 % (nec. 65 %) · t -9.1 · 535 | -0.78 $ · 53 % (nec. 72 %) · t -8.1 · 592 | -0.75 $ · 29 % (nec. 59 %) · t -27.6 · 2462 | -0.72 $ · 28 % (nec. 58 %) · t -9.1 · 214 | -1.27 $ · 46 % (nec. 76 %) · t -8.6 · 283 | -1.25 $ · 41 % (nec. 73 %) · t -15.7 · 980 | -0.56 $ · 7 % (nec. 48 %) · t -5.0 · 82 |
| todo a +50 %, stop −30 % | -1.66 $ · 39 % (nec. 67 %) · t -22.7 · 1884 | -0.75 $ · 38 % (nec. 55 %) · t -7.3 · 535 | -1.06 $ · 44 % (nec. 63 %) · t -8.5 · 592 | -0.85 $ · 27 % (nec. 49 %) · t -23.1 · 2462 | -0.65 $ · 33 % (nec. 51 %) · t -5.2 · 214 | -1.60 $ · 36 % (nec. 66 %) · t -9.3 · 283 | -1.34 $ · 37 % (nec. 63 %) · t -14.3 · 980 | -0.53 $ · 7 % (nec. 33 %) · t -4.3 · 82 |
| mitad a +30 %, resto a 2x o a 0 % | -1.68 $ · 33 % (nec. 68 %) · t -26.6 · 1884 | -0.85 $ · 45 % (nec. 71 %) · t -9.6 · 535 | -1.03 $ · 42 % (nec. 64 %) · t -9.1 · 592 | -0.85 $ · 36 % (nec. 67 %) · t -25.8 · 2462 | -0.77 $ · 38 % (nec. 65 %) · t -7.0 · 214 | -1.87 $ · 30 % (nec. 74 %) · t -12.9 · 283 | -1.30 $ · 35 % (nec. 63 %) · t -14.4 · 980 | -0.53 $ · 7 % (nec. 33 %) · t -4.2 · 82 |
| salir a los 30 min (stop −30 %) | +16.12 $ · 9 % (nec. 2 %) · t +0.9 · 1884 | -1.45 $ · 16 % (nec. 43 %) · t -11.0 · 535 | +54.39 $ · 9 % (nec. 1 %) · t +1.0 · 592 | -0.84 $ · 16 % (nec. 32 %) · t -13.4 · 2462 | -0.59 $ · 23 % (nec. 45 %) · t -4.8 · 214 | -2.93 $ · 11 % (nec. 77 %) · t -20.1 · 283 | -2.99 $ · 9 % (nec. 61 %) · t -34.8 · 980 | -0.55 $ · 1 % (nec. 76 %) · t -5.3 · 82 |
| mitad a 2x, resto trailing 40 % | +3.56 $ · 13 % (nec. 7 %) · t +0.7 · 1884 | -1.21 $ · 19 % (nec. 40 %) · t -10.1 · 535 | +14.79 $ · 15 % (nec. 3 %) · t +0.9 · 592 | -0.94 $ · 16 % (nec. 33 %) · t -18.5 · 2462 | -0.80 $ · 23 % (nec. 41 %) · t -5.6 · 214 | -2.81 $ · 11 % (nec. 60 %) · t -18.7 · 283 | +26.86 $ · 12 % (nec. 1 %) · t +0.9 · 980 | -0.52 $ · 6 % (nec. 26 %) · t -3.9 · 82 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
