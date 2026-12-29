# Prueba en papel del radar

Actualizado: 2026-12-29 08:12 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2391** · abiertas: **14**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2391 | 13.7 % | 69 % | 16.0 % | -8100.10 $ | -8172.02 $ | -3.418 $ | -58.5 |
| Alertas de explosión | 1572 | 11.1 % | 70 % | 14.7 % | -5776.52 $ | -5821.86 $ | -3.703 $ | -54.6 |
| Momentum | 782 | 17.8 % | 66 % | 18.9 % | -2302.39 $ | -2328.51 $ | -2.978 $ | -26.9 |
| Smart money | 37 | 35.1 % | 58 % | 8.1 % | -21.19 $ | -21.66 $ | -0.585 $ | -2.0 |
| Filtro ENTRAR YA | 150 | 18.0 % | 52 % | 20.7 % | -311.97 $ | -325.22 $ | -2.168 $ | -7.8 |
| Sin filtro ENTRAR YA | 2241 | 13.4 % | 70 % | 15.7 % | -7788.13 $ | -7846.81 $ | -3.501 $ | -59.2 |
| Anti-scam (todas) | 814 | 16.8 % | 54 % | 16.6 % | -1874.05 $ | -1931.42 $ | -2.373 $ | -20.0 |
| **Anti-scam desde 17/12 17:00** | 795 | 16.6 % | 54 % | 16.6 % | -1851.86 $ | -1908.35 $ | -2.400 $ | -20.0 |
| Rechazadas por anti-scam | 1577 | 12.0 % | 79 % | 15.7 % | -6226.04 $ | -6240.61 $ | -3.957 $ | -66.2 |
| **Anti-scam v2 desde 17/12 18:50** | 559 | 16.1 % | 51 % | 15.2 % | -1241.94 $ | -1280.72 $ | -2.291 $ | -15.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 1772 | 12.9 % | 76 % | 16.5 % | -6694.48 $ | -6725.55 $ | -3.795 $ | -64.5 |

Cierres: liquidez desaparecida (rug): 1663, stop -30 %: 519, TP hecho; resto al stop: 108, cierre a las 24h: 101

**Mejores:** 2027 (+42.84 $, new_alerts), LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 325 | 12.0 % | 70 % | -1056.75 $ | -1080.57 $ | -3.325 $ | -24.4 |
| Azar + anti-scam v1 · plan | 299 | 13.0 % | 69 % | -934.14 $ | -957.09 $ | -3.201 $ | -22.2 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 1079 | 19.6 % | 62 % | -2716.52 $ | -2754.69 $ | -2.553 $ | -24.2 |
| 20 holders + anti-scam v2 · plan | 458 | 16.2 % | 46 % | -907.37 $ | -936.50 $ | -2.045 $ | -12.4 |
| Control sin filtro · plan | 879 | 0.6 % | 33 % | -3647.21 $ | -3692.82 $ | -4.201 $ | -57.0 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 18 · confluencia 92

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 244 | 22.5 % | 39 % | -211.86 $ | -228.78 $ | -0.938 $ | -4.7 |
| Copia top semanal · espejo | 238 | 23.5 % | 40 % | -196.08 $ | -212.61 $ | -0.893 $ | -3.9 |
| Copia backtest+ · plan | 26 | 23.1 % | 25 % | -1.83 $ | -3.87 $ | -0.149 $ | -0.2 |
| Copia backtest+ · espejo | 26 | 19.2 % | 18 % | +6.72 $ | +4.50 $ | +0.173 $ | +0.1 |
| Copia resto del top · espejo | 212 | 24.1 % | 45 % | -202.79 $ | -217.11 $ | -1.024 $ | -4.8 |
| Copia con 2+ traders vigilados · plan | 13 | 30.8 % | 39 % | -5.31 $ | -5.85 $ | -0.450 $ | -0.5 |
| Copia anti-scam v2 · plan | 216 | 22.7 % | 39 % | -182.64 $ | -197.13 $ | -0.913 $ | -4.6 |
| Copia anti-scam v2 · espejo | 210 | 24.3 % | 40 % | -161.72 $ | -175.93 $ | -0.838 $ | -3.6 |
| Confluencia anti-scam v2 · plan | 3053 | 15.1 % | 33 % | -4142.19 $ | -4378.24 $ | -1.434 $ | -19.7 |
| Confluencia (3+ top) · plan | 3646 | 14.9 % | 34 % | -5215.15 $ | -5493.54 $ | -1.507 $ | -23.1 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 14. Con backtest positivo (copia a 60 s, 7 días): nftimm (+11 %)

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
| plan actual (−30 %, mitad a 2x) | -2.95 $ · 10 % (nec. 61 %) · t -44.7 · 1784 | -1.45 $ · 19 % (nec. 48 %) · t -10.4 · 511 | -2.36 $ · 10 % (nec. 52 %) · t -19.9 · 555 | -1.05 $ · 16 % (nec. 37 %) · t -19.6 · 2313 | -0.91 $ · 23 % (nec. 45 %) · t -6.1 · 204 | -2.95 $ · 11 % (nec. 71 %) · t -21.3 · 275 | -2.28 $ · 10 % (nec. 56 %) · t -25.7 · 906 | -0.49 $ · 7 % (nec. 33 %) · t -4.1 · 72 |
| todo a +20 %, stop −30 % | -0.99 $ · 64 % (nec. 86 %) · t -17.9 · 1784 | -0.67 $ · 59 % (nec. 81 %) · t -9.0 · 511 | -0.80 $ · 65 % (nec. 85 %) · t -8.7 · 555 | -0.79 $ · 45 % (nec. 77 %) · t -26.9 · 2313 | -0.71 $ · 48 % (nec. 77 %) · t -7.6 · 204 | -1.14 $ · 60 % (nec. 87 %) · t -8.2 · 275 | -1.32 $ · 48 % (nec. 84 %) · t -16.8 · 906 | -0.51 $ · 10 % (nec. 55 %) · t -4.8 · 72 |
| todo a +30 %, stop −20 % | -1.23 $ · 49 % (nec. 76 %) · t -19.7 · 1784 | -0.70 $ · 41 % (nec. 65 %) · t -8.9 · 511 | -0.84 $ · 52 % (nec. 73 %) · t -8.3 · 555 | -0.75 $ · 30 % (nec. 59 %) · t -26.5 · 2313 | -0.72 $ · 28 % (nec. 58 %) · t -8.8 · 204 | -1.30 $ · 45 % (nec. 76 %) · t -8.6 · 275 | -1.29 $ · 41 % (nec. 74 %) · t -15.5 · 906 | -0.50 $ · 8 % (nec. 46 %) · t -4.6 · 72 |
| todo a +50 %, stop −30 % | -1.73 $ · 38 % (nec. 67 %) · t -23.1 · 1784 | -0.75 $ · 38 % (nec. 55 %) · t -7.1 · 511 | -1.14 $ · 43 % (nec. 63 %) · t -8.8 · 555 | -0.85 $ · 27 % (nec. 49 %) · t -22.3 · 2313 | -0.66 $ · 33 % (nec. 51 %) · t -5.2 · 204 | -1.62 $ · 36 % (nec. 66 %) · t -9.2 · 275 | -1.40 $ · 36 % (nec. 63 %) · t -14.3 · 906 | -0.46 $ · 8 % (nec. 32 %) · t -3.8 · 72 |
| mitad a +30 %, resto a 2x o a 0 % | -1.74 $ · 33 % (nec. 68 %) · t -26.8 · 1784 | -0.85 $ · 45 % (nec. 70 %) · t -9.3 · 511 | -1.10 $ · 41 % (nec. 64 %) · t -9.4 · 555 | -0.85 $ · 36 % (nec. 67 %) · t -24.7 · 2313 | -0.78 $ · 38 % (nec. 66 %) · t -6.9 · 204 | -1.93 $ · 29 % (nec. 75 %) · t -13.3 · 275 | -1.35 $ · 34 % (nec. 62 %) · t -14.3 · 906 | -0.46 $ · 8 % (nec. 31 %) · t -3.6 · 72 |
| salir a los 30 min (stop −30 %) | +16.86 $ · 9 % (nec. 2 %) · t +0.9 · 1784 | -1.47 $ · 16 % (nec. 42 %) · t -10.6 · 511 | +57.78 $ · 8 % (nec. 1 %) · t +0.9 · 555 | -0.82 $ · 16 % (nec. 32 %) · t -12.5 · 2313 | -0.57 $ · 25 % (nec. 45 %) · t -4.5 · 204 | -2.96 $ · 11 % (nec. 78 %) · t -20.1 · 275 | -3.08 $ · 8 % (nec. 62 %) · t -34.6 · 906 | -0.49 $ · 1 % (nec. 74 %) · t -5.1 · 72 |
| mitad a 2x, resto trailing 40 % | +3.63 $ · 13 % (nec. 6 %) · t +0.7 · 1784 | -1.20 $ · 20 % (nec. 39 %) · t -9.6 · 511 | +15.67 $ · 15 % (nec. 2 %) · t +0.9 · 555 | -0.93 $ · 16 % (nec. 33 %) · t -17.6 · 2313 | -0.81 $ · 23 % (nec. 41 %) · t -5.5 · 204 | -2.86 $ · 11 % (nec. 61 %) · t -19.0 · 275 | -2.05 $ · 12 % (nec. 43 %) · t -18.7 · 906 | -0.45 $ · 7 % (nec. 25 %) · t -3.3 · 72 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
