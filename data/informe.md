# Prueba en papel del radar

Actualizado: 2027-01-02 18:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2809** · abiertas: **10**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2809 | 14.3 % | 69 % | 16.8 % | -9313.79 $ | -9397.71 $ | -3.346 $ | -62.0 |
| Alertas de explosión | 1844 | 11.8 % | 71 % | 15.5 % | -6634.57 $ | -6687.29 $ | -3.627 $ | -57.4 |
| Momentum | 924 | 18.5 % | 67 % | 19.9 % | -2657.42 $ | -2688.02 $ | -2.909 $ | -28.8 |
| Smart money | 41 | 34.1 % | 57 % | 7.3 % | -21.80 $ | -22.39 $ | -0.546 $ | -2.1 |
| Filtro ENTRAR YA | 174 | 16.7 % | 53 % | 19.5 % | -372.32 $ | -387.77 $ | -2.229 $ | -9.1 |
| Sin filtro ENTRAR YA | 2635 | 14.2 % | 71 % | 16.7 % | -8941.47 $ | -9009.94 $ | -3.419 $ | -62.2 |
| Anti-scam (todas) | 914 | 17.6 % | 53 % | 16.5 % | -1982.45 $ | -2047.90 $ | -2.241 $ | -19.9 |
| **Anti-scam desde 17/12 17:00** | 895 | 17.4 % | 53 % | 16.5 % | -1960.25 $ | -2024.84 $ | -2.262 $ | -19.9 |
| Rechazadas por anti-scam | 1895 | 12.8 % | 80 % | 17.0 % | -7331.34 $ | -7349.81 $ | -3.879 $ | -70.9 |
| **Anti-scam v2 desde 17/12 18:50** | 626 | 17.1 % | 50 % | 15.0 % | -1304.10 $ | -1348.10 $ | -2.154 $ | -15.0 |
| Rechazadas por v2 (desde 17/12 18:50) | 2123 | 13.6 % | 77 % | 17.6 % | -7846.01 $ | -7883.86 $ | -3.714 $ | -68.4 |

Cierres: liquidez desaparecida (rug): 1945, stop -30 %: 610, cierre a las 24h: 129, TP hecho; resto al stop: 125

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), Max (+17.03 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 471 | 12.3 % | 65 % | -1436.00 $ | -1471.34 $ | -3.124 $ | -25.8 |
| Azar + anti-scam v1 · plan | 437 | 13.3 % | 64 % | -1272.60 $ | -1307.05 $ | -2.991 $ | -23.4 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1395 | 20.3 % | 58 % | -3174.86 $ | -3230.69 $ | -2.316 $ | -20.4 |
| 20 holders + anti-scam v2 · plan | 629 | 16.5 % | 45 % | -1111.96 $ | -1154.41 $ | -1.835 $ | -12.8 |
| Control sin filtro · plan | 1289 | 1.6 % | 34 % | -5123.77 $ | -5193.23 $ | -4.029 $ | -55.3 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 18 · confluencia 132

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 361 | 21.9 % | 40 % | -322.94 $ | -347.88 $ | -0.964 $ | -6.2 |
| Copia top semanal · espejo | 361 | 23.8 % | 35 % | -218.16 $ | -244.58 $ | -0.678 $ | -2.4 |
| Copia backtest+ · plan | 47 | 21.3 % | 26 % | -12.73 $ | -16.15 $ | -0.344 $ | -0.6 |
| Copia backtest+ · espejo | 49 | 18.4 % | 21 % | -4.90 $ | -8.77 $ | -0.179 $ | -0.3 |
| Copia resto del top · espejo | 312 | 24.7 % | 37 % | -213.26 $ | -235.82 $ | -0.756 $ | -2.4 |
| Copia con 2+ traders vigilados · plan | 27 | 33.3 % | 34 % | +0.24 $ | -1.23 $ | -0.046 $ | -0.1 |
| Copia anti-scam v2 · plan | 322 | 22.4 % | 40 % | -280.17 $ | -301.65 $ | -0.937 $ | -6.0 |
| Copia anti-scam v2 · espejo | 323 | 24.1 % | 35 % | -188.63 $ | -211.66 $ | -0.655 $ | -2.2 |
| Confluencia anti-scam v2 · plan | 4353 | 15.0 % | 32 % | -5802.44 $ | -6147.23 $ | -1.412 $ | -23.3 |
| Confluencia (3+ top) · plan | 5234 | 14.9 % | 34 % | -7342.61 $ | -7754.47 $ | -1.482 $ | -27.2 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): RustyR (+12 %)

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
| plan actual (−30 %, mitad a 2x) | +3.12 $ · 12 % (nec. 6 %) · t +0.6 · 2355 | -1.37 $ · 19 % (nec. 48 %) · t -11.7 · 648 | -1.90 $ · 13 % (nec. 39 %) · t -8.2 · 742 | -1.04 $ · 16 % (nec. 36 %) · t -23.5 · 3436 | -0.87 $ · 22 % (nec. 43 %) · t -6.9 · 288 | -2.70 $ · 12 % (nec. 66 %) · t -22.3 · 414 | -2.02 $ · 12 % (nec. 54 %) · t -26.8 · 1281 | -0.57 $ · 7 % (nec. 42 %) · t -6.1 · 121 |
| todo a +20 %, stop −30 % | -0.87 $ · 65 % (nec. 85 %) · t -18.7 · 2355 | -0.64 $ · 58 % (nec. 80 %) · t -10.2 · 648 | -0.69 $ · 66 % (nec. 84 %) · t -9.0 · 742 | -0.80 $ · 43 % (nec. 77 %) · t -34.2 · 3436 | -0.65 $ · 48 % (nec. 76 %) · t -8.5 · 288 | -1.02 $ · 60 % (nec. 86 %) · t -9.5 · 414 | -1.09 $ · 51 % (nec. 83 %) · t -17.5 · 1281 | -0.55 $ · 11 % (nec. 59 %) · t -6.2 · 121 |
| todo a +30 %, stop −20 % | -1.09 $ · 50 % (nec. 75 %) · t -20.6 · 2355 | -0.67 $ · 40 % (nec. 64 %) · t -10.3 · 648 | -0.73 $ · 52 % (nec. 72 %) · t -8.7 · 742 | -0.76 $ · 28 % (nec. 59 %) · t -33.8 · 3436 | -0.69 $ · 28 % (nec. 58 %) · t -10.1 · 288 | -1.23 $ · 44 % (nec. 75 %) · t -10.4 · 414 | -1.06 $ · 43 % (nec. 72 %) · t -15.8 · 1281 | -0.53 $ · 9 % (nec. 49 %) · t -6.0 · 121 |
| todo a +50 %, stop −30 % | -1.51 $ · 40 % (nec. 66 %) · t -23.5 · 2355 | -0.75 $ · 36 % (nec. 54 %) · t -8.5 · 648 | -0.99 $ · 44 % (nec. 63 %) · t -9.1 · 742 | -0.88 $ · 25 % (nec. 49 %) · t -28.8 · 3436 | -0.61 $ · 33 % (nec. 50 %) · t -5.7 · 288 | -1.54 $ · 35 % (nec. 65 %) · t -11.1 · 414 | -1.12 $ · 38 % (nec. 61 %) · t -14.0 · 1281 | -0.53 $ · 8 % (nec. 38 %) · t -5.5 · 121 |
| mitad a +30 %, resto a 2x o a 0 % | -1.54 $ · 35 % (nec. 68 %) · t -27.7 · 2355 | -0.84 $ · 44 % (nec. 70 %) · t -10.8 · 648 | -0.98 $ · 43 % (nec. 64 %) · t -10.0 · 742 | -0.87 $ · 35 % (nec. 67 %) · t -31.5 · 3436 | -0.75 $ · 38 % (nec. 64 %) · t -7.9 · 288 | -1.77 $ · 32 % (nec. 76 %) · t -15.2 · 414 | -1.12 $ · 37 % (nec. 62 %) · t -14.6 · 1281 | -0.53 $ · 9 % (nec. 43 %) · t -5.5 · 121 |
| salir a los 30 min (stop −30 %) | +128.02 $ · 12 % (nec. 0 %) · t +2.5 · 2355 | -1.38 $ · 16 % (nec. 43 %) · t -12.0 · 648 | +43.21 $ · 11 % (nec. 1 %) · t +0.9 · 742 | -0.84 $ · 15 % (nec. 32 %) · t -16.3 · 3436 | -0.63 $ · 21 % (nec. 46 %) · t -6.5 · 288 | -2.61 $ · 12 % (nec. 73 %) · t -21.5 · 414 | -2.78 $ · 10 % (nec. 59 %) · t -36.2 · 1281 | -0.54 $ · 3 % (nec. 66 %) · t -6.5 · 121 |
| mitad a 2x, resto trailing 40 % | +42.33 $ · 15 % (nec. 1 %) · t +2.6 · 2355 | -1.14 $ · 20 % (nec. 39 %) · t -10.8 · 648 | +11.66 $ · 17 % (nec. 3 %) · t +0.9 · 742 | -0.95 $ · 16 % (nec. 33 %) · t -22.9 · 3436 | -0.77 $ · 22 % (nec. 39 %) · t -6.0 · 288 | -2.61 $ · 12 % (nec. 57 %) · t -20.7 · 414 | +45.90 $ · 13 % (nec. 1 %) · t +1.4 · 1281 | -0.54 $ · 7 % (nec. 33 %) · t -5.4 · 121 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
