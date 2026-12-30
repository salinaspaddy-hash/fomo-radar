# Prueba en papel del radar

Actualizado: 2026-12-30 23:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2565** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2565 | 14.2 % | 69 % | 16.6 % | -8572.00 $ | -8648.83 $ | -3.372 $ | -59.1 |
| Alertas de explosión | 1676 | 11.5 % | 69 % | 15.2 % | -6084.92 $ | -6133.30 $ | -3.659 $ | -54.5 |
| Momentum | 851 | 18.7 % | 67 % | 20.0 % | -2465.52 $ | -2493.37 $ | -2.930 $ | -27.8 |
| Smart money | 38 | 34.2 % | 57 % | 7.9 % | -21.56 $ | -22.15 $ | -0.583 $ | -2.1 |
| Filtro ENTRAR YA | 162 | 17.3 % | 52 % | 20.4 % | -337.27 $ | -351.62 $ | -2.171 $ | -8.4 |
| Sin filtro ENTRAR YA | 2403 | 14.0 % | 70 % | 16.4 % | -8234.73 $ | -8297.20 $ | -3.453 $ | -59.6 |
| Anti-scam (todas) | 853 | 17.4 % | 53 % | 16.6 % | -1899.20 $ | -1959.58 $ | -2.297 $ | -19.4 |
| **Anti-scam desde 17/12 17:00** | 834 | 17.1 % | 53 % | 16.7 % | -1877.00 $ | -1936.51 $ | -2.322 $ | -19.4 |
| Rechazadas por anti-scam | 1712 | 12.6 % | 79 % | 16.6 % | -6672.80 $ | -6689.24 $ | -3.907 $ | -67.6 |
| **Anti-scam v2 desde 17/12 18:50** | 582 | 16.8 % | 51 % | 15.3 % | -1250.99 $ | -1291.35 $ | -2.219 $ | -14.7 |
| Rechazadas por v2 (desde 17/12 18:50) | 1923 | 13.4 % | 76 % | 17.3 % | -7157.33 $ | -7191.72 $ | -3.740 $ | -65.2 |

Cierres: liquidez desaparecida (rug): 1782, stop -30 %: 554, TP hecho; resto al stop: 118, cierre a las 24h: 111

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), Max (+17.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 372 | 11.6 % | 65 % | -1173.44 $ | -1200.93 $ | -3.228 $ | -23.5 |
| Azar + anti-scam v1 · plan | 344 | 12.5 % | 64 % | -1040.63 $ | -1067.25 $ | -3.102 $ | -21.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1206 | 19.8 % | 58 % | -2893.08 $ | -2938.54 $ | -2.437 $ | -19.6 |
| 20 holders + anti-scam v2 · plan | 524 | 15.8 % | 46 % | -1023.10 $ | -1057.02 $ | -2.017 $ | -13.3 |
| Control sin filtro · plan | 1033 | 1.0 % | 33 % | -4244.35 $ | -4297.83 $ | -4.161 $ | -57.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 15 · confluencia 107

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 272 | 22.1 % | 40 % | -255.51 $ | -274.34 $ | -1.009 $ | -5.5 |
| Copia top semanal · espejo | 269 | 22.7 % | 42 % | -262.62 $ | -281.19 $ | -1.045 $ | -4.9 |
| Copia backtest+ · plan | 28 | 21.4 % | 24 % | -5.48 $ | -7.74 $ | -0.276 $ | -0.3 |
| Copia backtest+ · espejo | 28 | 17.9 % | 17 % | +5.60 $ | +3.15 $ | +0.113 $ | +0.1 |
| Copia resto del top · espejo | 241 | 23.2 % | 47 % | -268.22 $ | -284.34 $ | -1.180 $ | -5.9 |
| Copia con 2+ traders vigilados · plan | 17 | 29.4 % | 38 % | -7.01 $ | -7.83 $ | -0.460 $ | -0.6 |
| Copia anti-scam v2 · plan | 243 | 22.2 % | 41 % | -225.76 $ | -242.04 $ | -0.996 $ | -5.5 |
| Copia anti-scam v2 · espejo | 240 | 23.3 % | 43 % | -227.73 $ | -243.86 $ | -1.016 $ | -4.8 |
| Confluencia anti-scam v2 · plan | 3476 | 15.0 % | 33 % | -4718.45 $ | -4988.65 $ | -1.435 $ | -20.8 |
| Confluencia (3+ top) · plan | 4175 | 14.8 % | 34 % | -5989.97 $ | -6311.13 $ | -1.512 $ | -24.6 |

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
| plan actual (−30 %, mitad a 2x) | +3.78 $ · 11 % (nec. 5 %) · t +0.6 · 2019 | -1.40 $ · 19 % (nec. 47 %) · t -10.8 · 576 | -2.09 $ · 12 % (nec. 43 %) · t -10.8 · 639 | -1.03 $ · 16 % (nec. 37 %) · t -20.5 · 2648 | -0.93 $ · 22 % (nec. 45 %) · t -6.7 · 228 | -2.81 $ · 11 % (nec. 64 %) · t -19.6 · 321 | -2.18 $ · 11 % (nec. 56 %) · t -26.7 · 1057 | -0.53 $ · 7 % (nec. 35 %) · t -4.9 · 92 |
| todo a +20 %, stop −30 % | -0.92 $ · 65 % (nec. 86 %) · t -17.9 · 2019 | -0.66 $ · 58 % (nec. 81 %) · t -9.7 · 576 | -0.73 $ · 66 % (nec. 84 %) · t -8.7 · 639 | -0.79 $ · 45 % (nec. 77 %) · t -29.2 · 2648 | -0.72 $ · 47 % (nec. 77 %) · t -8.1 · 228 | -1.09 $ · 60 % (nec. 87 %) · t -8.6 · 321 | -1.22 $ · 50 % (nec. 83 %) · t -17.0 · 1057 | -0.53 $ · 10 % (nec. 55 %) · t -5.3 · 92 |
| todo a +30 %, stop −20 % | -1.14 $ · 50 % (nec. 76 %) · t -19.7 · 2019 | -0.69 $ · 41 % (nec. 64 %) · t -9.6 · 576 | -0.75 $ · 53 % (nec. 72 %) · t -8.1 · 639 | -0.75 $ · 29 % (nec. 59 %) · t -28.7 · 2648 | -0.74 $ · 28 % (nec. 58 %) · t -9.4 · 228 | -1.26 $ · 45 % (nec. 76 %) · t -9.1 · 321 | -1.19 $ · 42 % (nec. 73 %) · t -15.7 · 1057 | -0.53 $ · 8 % (nec. 46 %) · t -5.3 · 92 |
| todo a +50 %, stop −30 % | -1.60 $ · 39 % (nec. 66 %) · t -22.8 · 2019 | -0.73 $ · 38 % (nec. 55 %) · t -7.5 · 576 | -1.04 $ · 44 % (nec. 63 %) · t -8.7 · 639 | -0.85 $ · 26 % (nec. 49 %) · t -24.1 · 2648 | -0.64 $ · 33 % (nec. 51 %) · t -5.3 · 228 | -1.57 $ · 36 % (nec. 65 %) · t -9.7 · 321 | -1.27 $ · 38 % (nec. 62 %) · t -14.1 · 1057 | -0.50 $ · 8 % (nec. 34 %) · t -4.5 · 92 |
| mitad a +30 %, resto a 2x o a 0 % | -1.62 $ · 34 % (nec. 68 %) · t -26.7 · 2019 | -0.85 $ · 45 % (nec. 71 %) · t -10.1 · 576 | -1.01 $ · 42 % (nec. 64 %) · t -9.3 · 639 | -0.85 $ · 36 % (nec. 67 %) · t -26.6 · 2648 | -0.78 $ · 38 % (nec. 65 %) · t -7.2 · 228 | -1.86 $ · 30 % (nec. 75 %) · t -13.8 · 321 | -1.24 $ · 36 % (nec. 62 %) · t -14.4 · 1057 | -0.50 $ · 8 % (nec. 33 %) · t -4.4 · 92 |
| salir a los 30 min (stop −30 %) | +90.86 $ · 10 % (nec. 0 %) · t +1.9 · 2019 | -1.39 $ · 16 % (nec. 42 %) · t -10.9 · 576 | +50.20 $ · 10 % (nec. 1 %) · t +0.9 · 639 | -0.82 $ · 16 % (nec. 32 %) · t -13.0 · 2648 | -0.62 $ · 23 % (nec. 46 %) · t -5.2 · 228 | -2.86 $ · 10 % (nec. 76 %) · t -21.0 · 321 | -2.93 $ · 9 % (nec. 59 %) · t -34.4 · 1057 | -0.52 $ · 2 % (nec. 51 %) · t -5.5 · 92 |
| mitad a 2x, resto trailing 40 % | +32.42 $ · 14 % (nec. 1 %) · t +2.0 · 2019 | -1.17 $ · 19 % (nec. 39 %) · t -10.1 · 576 | +13.61 $ · 16 % (nec. 3 %) · t +0.9 · 639 | -0.92 $ · 16 % (nec. 33 %) · t -18.8 · 2648 | -0.83 $ · 22 % (nec. 41 %) · t -6.0 · 228 | -2.75 $ · 11 % (nec. 58 %) · t -19.2 · 321 | +55.90 $ · 13 % (nec. 1 %) · t +1.4 · 1057 | -0.49 $ · 7 % (nec. 27 %) · t -4.1 · 92 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
