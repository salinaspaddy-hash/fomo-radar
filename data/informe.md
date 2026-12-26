# Prueba en papel del radar

Actualizado: 2026-12-26 01:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1841** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1841 | 12.3 % | 71 % | 14.0 % | -6519.23 $ | -6575.34 $ | -3.572 $ | -59.8 |
| Alertas de explosión | 1205 | 9.9 % | 72 % | 12.8 % | -4583.58 $ | -4619.00 $ | -3.833 $ | -56.8 |
| Momentum | 613 | 15.8 % | 68 % | 16.5 % | -1920.80 $ | -1941.15 $ | -3.167 $ | -27.5 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 123 | 17.9 % | 52 % | 21.1 % | -257.02 $ | -267.74 $ | -2.177 $ | -6.9 |
| Sin filtro ENTRAR YA | 1718 | 11.9 % | 73 % | 13.4 % | -6262.21 $ | -6307.60 $ | -3.671 $ | -62.1 |
| Anti-scam (todas) | 672 | 15.5 % | 60 % | 15.2 % | -1734.36 $ | -1779.41 $ | -2.648 $ | -24.1 |
| **Anti-scam desde 17/12 17:00** | 653 | 15.2 % | 60 % | 15.2 % | -1712.16 $ | -1756.34 $ | -2.690 $ | -24.4 |
| Rechazadas por anti-scam | 1169 | 10.4 % | 79 % | 13.3 % | -4784.87 $ | -4795.93 $ | -4.103 $ | -63.2 |
| **Anti-scam v2 desde 17/12 18:50** | 462 | 14.9 % | 60 % | 14.3 % | -1187.28 $ | -1218.03 $ | -2.636 $ | -20.1 |
| Rechazadas por v2 (desde 17/12 18:50) | 1319 | 11.3 % | 75 % | 14.1 % | -5168.28 $ | -5191.56 $ | -3.936 $ | -60.6 |

Cierres: liquidez desaparecida (rug): 1282, stop -30 %: 414, TP hecho; resto al stop: 76, cierre a las 24h: 69

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 229 | 13.1 % | 72 % | -729.75 $ | -746.52 $ | -3.260 $ | -19.8 |
| Azar + anti-scam v1 · plan | 208 | 14.4 % | 71 % | -632.64 $ | -648.66 $ | -3.119 $ | -17.8 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 847 | 18.7 % | 65 % | -2305.90 $ | -2333.51 $ | -2.755 $ | -24.8 |
| 20 holders + anti-scam v2 · plan | 357 | 16.0 % | 51 % | -759.32 $ | -780.68 $ | -2.187 $ | -12.6 |
| Control sin filtro · plan | 579 | 0.7 % | 37 % | -2361.52 $ | -2392.69 $ | -4.132 $ | -43.8 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 17 · confluencia 73

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 146 | 23.3 % | 38 % | -108.48 $ | -120.10 $ | -0.823 $ | -3.2 |
| Copia top semanal · espejo | 146 | 21.9 % | 38 % | -115.67 $ | -126.78 $ | -0.868 $ | -3.1 |
| Copia backtest+ · plan | 9 | 11.1 % | 47 % | -10.92 $ | -11.68 $ | -1.298 $ | -2.5 |
| Copia backtest+ · espejo | 8 | 12.5 % | 38 % | -7.03 $ | -7.69 $ | -0.961 $ | -1.4 |
| Copia resto del top · espejo | 138 | 22.5 % | 38 % | -108.65 $ | -119.09 $ | -0.863 $ | -3.0 |
| Copia con 2+ traders vigilados · plan | 3 | 66.7 % | 28 % | +7.68 $ | +7.53 $ | +2.512 $ | +0.9 |
| Copia anti-scam v2 · plan | 128 | 21.9 % | 40 % | -110.81 $ | -120.43 $ | -0.941 $ | -3.9 |
| Copia anti-scam v2 · espejo | 128 | 21.1 % | 42 % | -117.23 $ | -126.40 $ | -0.988 $ | -3.9 |
| Confluencia anti-scam v2 · plan | 2295 | 15.5 % | 32 % | -3013.11 $ | -3189.38 $ | -1.390 $ | -15.9 |
| Confluencia (3+ top) · plan | 2727 | 15.3 % | 12 % | +2092.92 $ | +1811.57 $ | +0.664 $ | +0.3 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 19. Con backtest positivo (copia a 60 s, 7 días): MINHxDYNASTY (+6 %)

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
| plan actual (−30 %, mitad a 2x) | -3.23 $ · 7 % (nec. 67 %) · t -47.0 · 1230 | -1.75 $ · 18 % (nec. 58 %) · t -14.0 · 370 | -2.60 $ · 9 % (nec. 56 %) · t -19.6 · 404 | -0.99 $ · 17 % (nec. 36 %) · t -14.7 · 1614 | -1.00 $ · 21 % (nec. 48 %) · t -5.9 · 117 | -2.95 $ · 12 % (nec. 72 %) · t -16.6 · 181 | -2.52 $ · 9 % (nec. 63 %) · t -25.8 · 665 | -0.47 $ · 9 % (nec. 33 %) · t -3.1 · 55 |
| todo a +20 %, stop −30 % | -1.20 $ · 60 % (nec. 87 %) · t -17.1 · 1230 | -0.82 $ · 56 % (nec. 82 %) · t -8.8 · 370 | -0.94 $ · 62 % (nec. 85 %) · t -8.4 · 404 | -0.79 $ · 45 % (nec. 77 %) · t -22.3 · 1614 | -0.79 $ · 44 % (nec. 77 %) · t -6.8 · 117 | -0.95 $ · 66 % (nec. 88 %) · t -5.6 · 181 | -1.55 $ · 45 % (nec. 85 %) · t -16.3 · 665 | -0.48 $ · 13 % (nec. 56 %) · t -3.6 · 55 |
| todo a +30 %, stop −20 % | -1.45 $ · 46 % (nec. 77 %) · t -18.6 · 1230 | -0.86 $ · 39 % (nec. 67 %) · t -8.7 · 370 | -1.01 $ · 50 % (nec. 74 %) · t -8.2 · 404 | -0.77 $ · 29 % (nec. 59 %) · t -22.6 · 1614 | -0.70 $ · 29 % (nec. 58 %) · t -6.5 · 117 | -1.07 $ · 52 % (nec. 77 %) · t -5.8 · 181 | -1.52 $ · 38 % (nec. 75 %) · t -15.2 · 665 | -0.49 $ · 11 % (nec. 47 %) · t -3.5 · 55 |
| todo a +50 %, stop −30 % | -1.95 $ · 35 % (nec. 67 %) · t -21.5 · 1230 | -0.94 $ · 36 % (nec. 57 %) · t -7.4 · 370 | -1.31 $ · 41 % (nec. 64 %) · t -8.5 · 404 | -0.86 $ · 27 % (nec. 49 %) · t -18.8 · 1614 | -0.72 $ · 31 % (nec. 51 %) · t -4.5 · 117 | -1.43 $ · 41 % (nec. 68 %) · t -6.4 · 181 | -1.69 $ · 33 % (nec. 65 %) · t -14.7 · 665 | -0.43 $ · 11 % (nec. 32 %) · t -2.7 · 55 |
| mitad a +30 %, resto a 2x o a 0 % | -1.98 $ · 30 % (nec. 69 %) · t -25.3 · 1230 | -1.05 $ · 42 % (nec. 71 %) · t -9.3 · 370 | -1.34 $ · 38 % (nec. 65 %) · t -9.7 · 404 | -0.84 $ · 36 % (nec. 66 %) · t -20.0 · 1614 | -0.76 $ · 38 % (nec. 65 %) · t -5.2 · 117 | -1.81 $ · 32 % (nec. 75 %) · t -10.0 · 181 | -1.59 $ · 31 % (nec. 62 %) · t -14.2 · 665 | -0.42 $ · 11 % (nec. 32 %) · t -2.6 · 55 |
| salir a los 30 min (stop −30 %) | -3.71 $ · 6 % (nec. 55 %) · t -49.7 · 1230 | -1.67 $ · 14 % (nec. 42 %) · t -9.8 · 370 | -3.34 $ · 7 % (nec. 51 %) · t -22.2 · 404 | -0.76 $ · 17 % (nec. 30 %) · t -8.9 · 1614 | -0.37 $ · 28 % (nec. 39 %) · t -1.9 · 117 | -3.14 $ · 10 % (nec. 82 %) · t -17.7 · 181 | -3.36 $ · 7 % (nec. 71 %) · t -36.7 · 665 | -0.54 $ · 0 % · t -4.3 · 55 |
| mitad a 2x, resto trailing 40 % | -2.96 $ · 10 % (nec. 50 %) · t -34.8 · 1230 | -1.34 $ · 19 % (nec. 40 %) · t -8.7 · 370 | -2.29 $ · 13 % (nec. 45 %) · t -14.9 · 404 | -0.90 $ · 17 % (nec. 32 %) · t -13.5 · 1614 | -0.80 $ · 22 % (nec. 40 %) · t -4.1 · 117 | -2.89 $ · 12 % (nec. 66 %) · t -15.6 · 181 | -2.37 $ · 10 % (nec. 51 %) · t -21.5 · 665 | -0.41 $ · 9 % (nec. 25 %) · t -2.3 · 55 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
