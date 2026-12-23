# Prueba en papel del radar

Actualizado: 2026-12-23 07:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1254** · abiertas: **24**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1254 | 11.0 % | 71 % | 13.0 % | -4514.84 $ | -4552.36 $ | -3.630 $ | -51.5 |
| Alertas de explosión | 822 | 9.0 % | 73 % | 11.8 % | -3183.85 $ | -3206.29 $ | -3.901 $ | -49.9 |
| Momentum | 420 | 14.5 % | 67 % | 15.7 % | -1314.75 $ | -1329.62 $ | -3.166 $ | -22.6 |
| Smart money | 12 | 25.0 % | 71 % | 0.0 % | -16.24 $ | -16.45 $ | -1.371 $ | -2.7 |
| Filtro ENTRAR YA | 80 | 18.8 % | 49 % | 20.0 % | -162.18 $ | -169.33 $ | -2.117 $ | -4.8 |
| Sin filtro ENTRAR YA | 1174 | 10.5 % | 74 % | 12.5 % | -4352.66 $ | -4383.04 $ | -3.733 $ | -54.7 |
| Anti-scam (todas) | 478 | 14.0 % | 60 % | 13.6 % | -1291.76 $ | -1322.43 $ | -2.767 $ | -21.6 |
| **Anti-scam desde 17/12 17:00** | 459 | 13.5 % | 61 % | 13.5 % | -1269.57 $ | -1299.37 $ | -2.831 $ | -21.9 |
| Rechazadas por anti-scam | 776 | 9.1 % | 79 % | 12.6 % | -3223.08 $ | -3229.93 $ | -4.162 $ | -54.7 |
| **Anti-scam v2 desde 17/12 18:50** | 321 | 13.7 % | 60 % | 13.1 % | -854.58 $ | -875.71 $ | -2.728 $ | -17.2 |
| Rechazadas por v2 (desde 17/12 18:50) | 873 | 9.9 % | 76 % | 13.3 % | -3496.59 $ | -3510.90 $ | -4.022 $ | -53.3 |

Cierres: liquidez desaparecida (rug): 870, stop -30 %: 286, TP hecho; resto al stop: 50, cierre a las 24h: 48

**Mejores:** LAMPORT (+23.93 $, momentum), CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), PUMPC (+7.30 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 146 | 15.1 % | 69 % | -443.70 $ | -454.52 $ | -3.113 $ | -14.1 |
| Azar + anti-scam v1 · plan | 129 | 17.1 % | 68 % | -362.04 $ | -372.36 $ | -2.886 $ | -12.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 568 | 18.1 % | 66 % | -1626.54 $ | -1643.62 $ | -2.894 $ | -21.0 |
| 20 holders + anti-scam v2 · plan | 226 | 15.9 % | 54 % | -522.35 $ | -535.23 $ | -2.368 $ | -10.9 |
| Control sin filtro · plan | 323 | 0.3 % | 97 % | -1326.41 $ | -1344.51 $ | -4.163 $ | -39.2 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 105

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 101 | 23.8 % | 36 % | -64.14 $ | -72.22 $ | -0.715 $ | -2.1 |
| Copia top semanal · espejo | 102 | 21.6 % | 37 % | -77.02 $ | -85.18 $ | -0.835 $ | -2.5 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 100 | 22.0 % | 38 % | -75.97 $ | -83.90 $ | -0.839 $ | -2.5 |
| Copia con 2+ traders vigilados · plan | 2 | 100.0 % | – | +9.47 $ | +9.32 $ | +4.662 $ | – |
| Copia anti-scam v2 · plan | 89 | 22.5 % | 37 % | -67.60 $ | -74.22 $ | -0.834 $ | -2.7 |
| Copia anti-scam v2 · espejo | 91 | 19.8 % | 39 % | -81.47 $ | -88.30 $ | -0.970 $ | -3.2 |
| Confluencia anti-scam v2 · plan | 1503 | 15.6 % | 33 % | -2044.28 $ | -2160.13 $ | -1.437 $ | -13.1 |
| Confluencia (3+ top) · plan | 1761 | 14.9 % | 33 % | -2549.86 $ | -2684.06 $ | -1.524 $ | -15.2 |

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
| plan actual (−30 %, mitad a 2x) | -3.41 $ · 6 % (nec. 66 %) · t -38.1 · 727 | -1.83 $ · 18 % (nec. 57 %) · t -9.6 · 200 | -2.74 $ · 8 % (nec. 56 %) · t -15.6 · 250 | -1.00 $ · 17 % (nec. 36 %) · t -9.8 · 788 | -1.06 $ · 19 % (nec. 47 %) · t -4.9 · 77 | -3.07 $ · 10 % (nec. 70 %) · t -13.4 · 109 | -2.73 $ · 8 % (nec. 66 %) · t -22.9 · 431 | -0.54 $ · 6 % (nec. 38 %) · t -3.1 · 33 |
| todo a +20 %, stop −30 % | -1.36 $ · 58 % (nec. 87 %) · t -14.4 · 727 | -0.91 $ · 54 % (nec. 83 %) · t -6.9 · 200 | -0.97 $ · 62 % (nec. 85 %) · t -6.7 · 250 | -0.79 $ · 48 % (nec. 78 %) · t -14.8 · 788 | -0.75 $ · 45 % (nec. 77 %) · t -5.1 · 77 | -1.02 $ · 64 % (nec. 88 %) · t -4.6 · 109 | -1.68 $ · 44 % (nec. 85 %) · t -14.0 · 431 | -0.52 $ · 9 % (nec. 60 %) · t -3.2 · 33 |
| todo a +30 %, stop −20 % | -1.62 $ · 45 % (nec. 78 %) · t -15.6 · 727 | -0.94 $ · 40 % (nec. 68 %) · t -6.6 · 200 | -1.02 $ · 50 % (nec. 74 %) · t -6.5 · 250 | -0.81 $ · 29 % (nec. 60 %) · t -15.8 · 788 | -0.71 $ · 29 % (nec. 58 %) · t -5.2 · 77 | -1.15 $ · 52 % (nec. 78 %) · t -4.6 · 109 | -1.66 $ · 37 % (nec. 76 %) · t -13.1 · 431 | -0.55 $ · 6 % (nec. 51 %) · t -3.4 · 33 |
| todo a +50 %, stop −30 % | -2.10 $ · 34 % (nec. 67 %) · t -17.6 · 727 | -1.05 $ · 35 % (nec. 58 %) · t -5.9 · 200 | -1.31 $ · 42 % (nec. 64 %) · t -6.6 · 250 | -0.89 $ · 28 % (nec. 50 %) · t -13.0 · 788 | -0.78 $ · 30 % (nec. 52 %) · t -4.0 · 77 | -1.58 $ · 40 % (nec. 69 %) · t -5.4 · 109 | -1.85 $ · 32 % (nec. 66 %) · t -12.8 · 431 | -0.54 $ · 6 % (nec. 38 %) · t -3.1 · 33 |
| mitad a +30 %, resto a 2x o a 0 % | -2.18 $ · 28 % (nec. 70 %) · t -21.3 · 727 | -1.20 $ · 40 % (nec. 73 %) · t -7.7 · 200 | -1.42 $ · 36 % (nec. 65 %) · t -8.2 · 250 | -0.86 $ · 38 % (nec. 67 %) · t -13.7 · 788 | -0.81 $ · 39 % (nec. 70 %) · t -4.7 · 77 | -1.88 $ · 30 % (nec. 72 %) · t -7.8 · 109 | -1.77 $ · 29 % (nec. 63 %) · t -12.7 · 431 | -0.52 $ · 6 % (nec. 31 %) · t -2.8 · 33 |
| salir a los 30 min (stop −30 %) | -3.87 $ · 5 % (nec. 53 %) · t -39.5 · 727 | -1.65 $ · 14 % (nec. 40 %) · t -6.4 · 200 | -3.36 $ · 6 % (nec. 44 %) · t -15.7 · 250 | -0.75 $ · 17 % (nec. 31 %) · t -5.3 · 788 | -0.60 $ · 27 % (nec. 54 %) · t -3.6 · 77 | -3.47 $ · 6 % (nec. 81 %) · t -16.0 · 109 | -3.55 $ · 6 % (nec. 78 %) · t -34.0 · 431 | -0.50 $ · 0 % · t -3.3 · 33 |
| mitad a 2x, resto trailing 40 % | -3.17 $ · 9 % (nec. 48 %) · t -28.7 · 727 | -1.45 $ · 18 % (nec. 40 %) · t -6.6 · 200 | -2.48 $ · 11 % (nec. 44 %) · t -12.6 · 250 | -0.91 $ · 17 % (nec. 32 %) · t -8.9 · 788 | -1.04 $ · 19 % (nec. 46 %) · t -5.2 · 77 | -3.10 $ · 10 % (nec. 73 %) · t -13.9 · 109 | -2.59 $ · 9 % (nec. 52 %) · t -19.2 · 431 | -0.53 $ · 6 % (nec. 33 %) · t -2.9 · 33 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
