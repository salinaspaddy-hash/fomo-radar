# Prueba en papel del radar

Actualizado: 2026-12-30 19:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2550** · abiertas: **15**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2550 | 14.2 % | 69 % | 16.6 % | -8526.55 $ | -8602.85 $ | -3.374 $ | -58.9 |
| Alertas de explosión | 1669 | 11.4 % | 69 % | 15.1 % | -6061.23 $ | -6109.46 $ | -3.661 $ | -54.4 |
| Momentum | 843 | 18.6 % | 67 % | 20.0 % | -2443.76 $ | -2471.23 $ | -2.931 $ | -27.6 |
| Smart money | 38 | 34.2 % | 57 % | 7.9 % | -21.56 $ | -22.15 $ | -0.583 $ | -2.1 |
| Filtro ENTRAR YA | 161 | 17.4 % | 52 % | 20.5 % | -334.04 $ | -348.31 $ | -2.163 $ | -8.3 |
| Sin filtro ENTRAR YA | 2389 | 13.9 % | 70 % | 16.4 % | -8192.51 $ | -8254.54 $ | -3.455 $ | -59.4 |
| Anti-scam (todas) | 847 | 17.4 % | 53 % | 16.8 % | -1883.73 $ | -1943.64 $ | -2.295 $ | -19.3 |
| **Anti-scam desde 17/12 17:00** | 828 | 17.1 % | 53 % | 16.8 % | -1861.53 $ | -1920.57 $ | -2.320 $ | -19.3 |
| Rechazadas por anti-scam | 1703 | 12.6 % | 79 % | 16.6 % | -6642.82 $ | -6659.21 $ | -3.910 $ | -67.5 |
| **Anti-scam v2 desde 17/12 18:50** | 579 | 16.8 % | 50 % | 15.4 % | -1243.65 $ | -1283.72 $ | -2.217 $ | -14.6 |
| Rechazadas por v2 (desde 17/12 18:50) | 1911 | 13.4 % | 76 % | 17.3 % | -7119.23 $ | -7153.38 $ | -3.743 $ | -65.0 |

Cierres: liquidez desaparecida (rug): 1773, stop -30 %: 549, TP hecho; resto al stop: 118, cierre a las 24h: 110

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), Max (+17.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 367 | 11.2 % | 65 % | -1170.86 $ | -1197.75 $ | -3.264 $ | -23.7 |
| Azar + anti-scam v1 · plan | 339 | 12.1 % | 64 % | -1038.05 $ | -1064.06 $ | -3.139 $ | -21.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1186 | 19.9 % | 58 % | -2845.81 $ | -2890.46 $ | -2.437 $ | -19.3 |
| 20 holders + anti-scam v2 · plan | 511 | 16.0 % | 46 % | -983.05 $ | -1016.41 $ | -1.989 $ | -13.0 |
| Control sin filtro · plan | 1015 | 0.9 % | 32 % | -4181.08 $ | -4233.44 $ | -4.171 $ | -57.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 12 · confluencia 106

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 267 | 22.5 % | 40 % | -242.52 $ | -261.13 $ | -0.978 $ | -5.2 |
| Copia top semanal · espejo | 266 | 22.9 % | 42 % | -253.04 $ | -271.51 $ | -1.021 $ | -4.8 |
| Copia backtest+ · plan | 27 | 22.2 % | 25 % | -3.77 $ | -5.92 $ | -0.219 $ | -0.3 |
| Copia backtest+ · espejo | 28 | 17.9 % | 17 % | +5.60 $ | +3.15 $ | +0.113 $ | +0.1 |
| Copia resto del top · espejo | 238 | 23.5 % | 47 % | -258.64 $ | -274.66 $ | -1.154 $ | -5.8 |
| Copia con 2+ traders vigilados · plan | 17 | 29.4 % | 38 % | -7.01 $ | -7.83 $ | -0.460 $ | -0.6 |
| Copia anti-scam v2 · plan | 238 | 22.7 % | 40 % | -212.77 $ | -228.83 $ | -0.961 $ | -5.2 |
| Copia anti-scam v2 · espejo | 237 | 23.6 % | 43 % | -218.15 $ | -234.19 $ | -0.988 $ | -4.6 |
| Confluencia anti-scam v2 · plan | 3424 | 15.0 % | 33 % | -4662.66 $ | -4928.42 $ | -1.439 $ | -20.7 |
| Confluencia (3+ top) · plan | 4113 | 14.8 % | 34 % | -5909.90 $ | -6225.85 $ | -1.514 $ | -24.4 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 19. Con backtest positivo (copia a 60 s, 7 días): CryptoHood55 (+14 %), Flipper_Ethh (+19 %), mistxyz (+15 %)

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
| plan actual (−30 %, mitad a 2x) | +3.84 $ · 11 % (nec. 5 %) · t +0.6 · 1996 | -1.41 $ · 18 % (nec. 47 %) · t -10.7 · 565 | -2.12 $ · 11 % (nec. 42 %) · t -10.8 · 630 | -1.02 $ · 16 % (nec. 37 %) · t -20.0 · 2588 | -0.90 $ · 22 % (nec. 45 %) · t -6.4 · 223 | -2.83 $ · 11 % (nec. 64 %) · t -19.6 · 317 | -2.18 $ · 11 % (nec. 56 %) · t -26.4 · 1042 | -0.53 $ · 7 % (nec. 35 %) · t -4.8 · 91 |
| todo a +20 %, stop −30 % | -0.93 $ · 65 % (nec. 86 %) · t -17.9 · 1996 | -0.66 $ · 58 % (nec. 81 %) · t -9.6 · 565 | -0.74 $ · 66 % (nec. 84 %) · t -8.7 · 630 | -0.79 $ · 45 % (nec. 77 %) · t -28.8 · 2588 | -0.70 $ · 47 % (nec. 76 %) · t -8.0 · 223 | -1.10 $ · 59 % (nec. 87 %) · t -8.7 · 317 | -1.22 $ · 50 % (nec. 83 %) · t -17.0 · 1042 | -0.53 $ · 10 % (nec. 55 %) · t -5.2 · 91 |
| todo a +30 %, stop −20 % | -1.15 $ · 50 % (nec. 76 %) · t -19.7 · 1996 | -0.69 $ · 41 % (nec. 64 %) · t -9.5 · 565 | -0.76 $ · 53 % (nec. 72 %) · t -8.2 · 630 | -0.75 $ · 29 % (nec. 59 %) · t -28.2 · 2588 | -0.71 $ · 28 % (nec. 58 %) · t -9.3 · 223 | -1.28 $ · 44 % (nec. 76 %) · t -9.2 · 317 | -1.19 $ · 42 % (nec. 73 %) · t -15.5 · 1042 | -0.53 $ · 8 % (nec. 46 %) · t -5.2 · 91 |
| todo a +50 %, stop −30 % | -1.61 $ · 39 % (nec. 66 %) · t -22.8 · 1996 | -0.74 $ · 38 % (nec. 55 %) · t -7.5 · 565 | -1.06 $ · 44 % (nec. 63 %) · t -8.8 · 630 | -0.85 $ · 27 % (nec. 49 %) · t -23.6 · 2588 | -0.64 $ · 33 % (nec. 50 %) · t -5.2 · 223 | -1.61 $ · 35 % (nec. 66 %) · t -9.9 · 317 | -1.27 $ · 38 % (nec. 63 %) · t -14.0 · 1042 | -0.50 $ · 8 % (nec. 34 %) · t -4.5 · 91 |
| mitad a +30 %, resto a 2x o a 0 % | -1.64 $ · 34 % (nec. 68 %) · t -26.7 · 1996 | -0.85 $ · 45 % (nec. 71 %) · t -10.0 · 565 | -1.03 $ · 42 % (nec. 64 %) · t -9.5 · 630 | -0.85 $ · 36 % (nec. 67 %) · t -26.1 · 2588 | -0.76 $ · 38 % (nec. 64 %) · t -7.0 · 223 | -1.88 $ · 30 % (nec. 74 %) · t -13.9 · 317 | -1.24 $ · 36 % (nec. 62 %) · t -14.2 · 1042 | -0.50 $ · 8 % (nec. 33 %) · t -4.3 · 91 |
| salir a los 30 min (stop −30 %) | +91.94 $ · 10 % (nec. 0 %) · t +1.9 · 1996 | -1.40 $ · 16 % (nec. 42 %) · t -10.8 · 565 | +50.94 $ · 9 % (nec. 1 %) · t +0.9 · 630 | -0.81 $ · 16 % (nec. 31 %) · t -12.6 · 2588 | -0.60 $ · 23 % (nec. 45 %) · t -5.1 · 223 | -2.89 $ · 10 % (nec. 77 %) · t -21.2 · 317 | -2.93 $ · 9 % (nec. 59 %) · t -34.0 · 1042 | -0.52 $ · 2 % (nec. 52 %) · t -5.5 · 91 |
| mitad a 2x, resto trailing 40 % | +32.81 $ · 14 % (nec. 1 %) · t +2.0 · 1996 | -1.18 $ · 19 % (nec. 39 %) · t -10.1 · 565 | +13.80 $ · 16 % (nec. 3 %) · t +0.9 · 630 | -0.92 $ · 16 % (nec. 32 %) · t -18.3 · 2588 | -0.79 $ · 23 % (nec. 41 %) · t -5.6 · 223 | -2.77 $ · 11 % (nec. 58 %) · t -19.2 · 317 | +56.74 $ · 13 % (nec. 1 %) · t +1.4 · 1042 | -0.49 $ · 7 % (nec. 27 %) · t -4.0 · 91 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
