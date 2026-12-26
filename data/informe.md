# Prueba en papel del radar

Actualizado: 2026-12-26 03:34 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **1861** · abiertas: **21**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 1861 | 12.3 % | 71 % | 14.0 % | -6587.42 $ | -6644.08 $ | -3.570 $ | -60.2 |
| Alertas de explosión | 1220 | 9.8 % | 72 % | 12.7 % | -4640.72 $ | -4676.44 $ | -3.833 $ | -57.2 |
| Momentum | 618 | 15.9 % | 68 % | 16.7 % | -1931.84 $ | -1952.45 $ | -3.159 $ | -27.5 |
| Smart money | 23 | 43.5 % | 64 % | 8.7 % | -14.85 $ | -15.20 $ | -0.661 $ | -1.5 |
| Filtro ENTRAR YA | 124 | 18.5 % | 53 % | 21.8 % | -255.56 $ | -266.42 $ | -2.149 $ | -6.8 |
| Sin filtro ENTRAR YA | 1737 | 11.8 % | 73 % | 13.4 % | -6331.86 $ | -6377.66 $ | -3.672 $ | -62.5 |
| Anti-scam (todas) | 679 | 15.5 % | 60 % | 15.3 % | -1750.70 $ | -1796.22 $ | -2.645 $ | -24.3 |
| **Anti-scam desde 17/12 17:00** | 660 | 15.2 % | 60 % | 15.3 % | -1728.51 $ | -1773.15 $ | -2.687 $ | -24.6 |
| Rechazadas por anti-scam | 1182 | 10.4 % | 79 % | 13.2 % | -4836.71 $ | -4847.87 $ | -4.101 $ | -63.6 |
| **Anti-scam v2 desde 17/12 18:50** | 466 | 14.8 % | 60 % | 14.4 % | -1195.02 $ | -1225.97 $ | -2.631 $ | -20.2 |
| Rechazadas por v2 (desde 17/12 18:50) | 1335 | 11.3 % | 75 % | 14.1 % | -5228.71 $ | -5252.36 $ | -3.934 $ | -61.0 |

Cierres: liquidez desaparecida (rug): 1293, stop -30 %: 420, TP hecho; resto al stop: 77, cierre a las 24h: 71

**Mejores:** LAMPORT (+23.93 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum), DI (+8.23 $, new_alerts), INUTILITY (+8.04 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 231 | 13.0 % | 72 % | -739.95 $ | -756.85 $ | -3.276 $ | -20.1 |
| Azar + anti-scam v1 · plan | 210 | 14.3 % | 71 % | -642.84 $ | -658.99 $ | -3.138 $ | -18.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 852 | 18.7 % | 65 % | -2315.64 $ | -2343.25 $ | -2.750 $ | -24.9 |
| 20 holders + anti-scam v2 · plan | 357 | 16.0 % | 51 % | -759.32 $ | -780.68 $ | -2.187 $ | -12.6 |
| Control sin filtro · plan | 583 | 0.7 % | 37 % | -2381.92 $ | -2413.27 $ | -4.139 $ | -44.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 21 · confluencia 74

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 146 | 23.3 % | 38 % | -108.48 $ | -120.10 $ | -0.823 $ | -3.2 |
| Copia top semanal · espejo | 147 | 21.8 % | 38 % | -116.71 $ | -127.82 $ | -0.870 $ | -3.2 |
| Copia backtest+ · plan | 9 | 11.1 % | 47 % | -10.92 $ | -11.68 $ | -1.298 $ | -2.5 |
| Copia backtest+ · espejo | 8 | 12.5 % | 38 % | -7.03 $ | -7.69 $ | -0.961 $ | -1.4 |
| Copia resto del top · espejo | 139 | 22.3 % | 38 % | -109.69 $ | -120.13 $ | -0.864 $ | -3.0 |
| Copia con 2+ traders vigilados · plan | 3 | 66.7 % | 28 % | +7.68 $ | +7.53 $ | +2.512 $ | +0.9 |
| Copia anti-scam v2 · plan | 128 | 21.9 % | 40 % | -110.81 $ | -120.43 $ | -0.941 $ | -3.9 |
| Copia anti-scam v2 · espejo | 129 | 20.9 % | 42 % | -118.27 $ | -127.44 $ | -0.988 $ | -4.0 |
| Confluencia anti-scam v2 · plan | 2309 | 15.5 % | 32 % | -3042.58 $ | -3219.92 $ | -1.395 $ | -16.1 |
| Confluencia (3+ top) · plan | 2747 | 15.3 % | 12 % | +2049.30 $ | +1766.48 $ | +0.643 $ | +0.3 |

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
| plan actual (−30 %, mitad a 2x) | -3.22 $ · 8 % (nec. 67 %) · t -47.3 · 1248 | -1.73 $ · 18 % (nec. 58 %) · t -14.1 · 377 | -2.58 $ · 9 % (nec. 57 %) · t -19.6 · 409 | -1.00 $ · 17 % (nec. 36 %) · t -14.9 · 1628 | -1.01 $ · 21 % (nec. 48 %) · t -6.0 · 118 | -2.97 $ · 12 % (nec. 72 %) · t -16.9 · 184 | -2.52 $ · 9 % (nec. 63 %) · t -25.9 · 671 | -0.47 $ · 9 % (nec. 33 %) · t -3.1 · 55 |
| todo a +20 %, stop −30 % | -1.19 $ · 61 % (nec. 87 %) · t -17.1 · 1248 | -0.80 $ · 56 % (nec. 82 %) · t -8.7 · 377 | -0.92 $ · 63 % (nec. 85 %) · t -8.3 · 409 | -0.80 $ · 45 % (nec. 77 %) · t -22.5 · 1628 | -0.80 $ · 43 % (nec. 77 %) · t -6.9 · 118 | -0.96 $ · 66 % (nec. 88 %) · t -5.7 · 184 | -1.54 $ · 45 % (nec. 84 %) · t -16.4 · 671 | -0.48 $ · 13 % (nec. 56 %) · t -3.6 · 55 |
| todo a +30 %, stop −20 % | -1.44 $ · 46 % (nec. 77 %) · t -18.7 · 1248 | -0.84 $ · 40 % (nec. 67 %) · t -8.6 · 377 | -1.00 $ · 50 % (nec. 74 %) · t -8.1 · 409 | -0.78 $ · 29 % (nec. 59 %) · t -22.9 · 1628 | -0.70 $ · 29 % (nec. 58 %) · t -6.6 · 118 | -1.09 $ · 52 % (nec. 77 %) · t -5.9 · 184 | -1.51 $ · 38 % (nec. 75 %) · t -15.2 · 671 | -0.49 $ · 11 % (nec. 47 %) · t -3.5 · 55 |
| todo a +50 %, stop −30 % | -1.95 $ · 35 % (nec. 67 %) · t -21.6 · 1248 | -0.90 $ · 37 % (nec. 57 %) · t -7.1 · 377 | -1.28 $ · 42 % (nec. 64 %) · t -8.4 · 409 | -0.87 $ · 27 % (nec. 49 %) · t -19.0 · 1628 | -0.73 $ · 31 % (nec. 51 %) · t -4.6 · 118 | -1.43 $ · 41 % (nec. 68 %) · t -6.5 · 184 | -1.69 $ · 33 % (nec. 65 %) · t -14.7 · 671 | -0.43 $ · 11 % (nec. 32 %) · t -2.7 · 55 |
| mitad a +30 %, resto a 2x o a 0 % | -1.97 $ · 30 % (nec. 69 %) · t -25.4 · 1248 | -1.02 $ · 42 % (nec. 71 %) · t -9.1 · 377 | -1.30 $ · 39 % (nec. 65 %) · t -9.5 · 409 | -0.85 $ · 36 % (nec. 66 %) · t -20.3 · 1628 | -0.77 $ · 37 % (nec. 65 %) · t -5.3 · 118 | -1.83 $ · 32 % (nec. 75 %) · t -10.3 · 184 | -1.59 $ · 31 % (nec. 62 %) · t -14.2 · 671 | -0.42 $ · 11 % (nec. 32 %) · t -2.6 · 55 |
| salir a los 30 min (stop −30 %) | -3.70 $ · 6 % (nec. 55 %) · t -50.0 · 1248 | -1.66 $ · 14 % (nec. 42 %) · t -10.0 · 377 | -3.33 $ · 7 % (nec. 51 %) · t -22.3 · 409 | -0.76 $ · 17 % (nec. 31 %) · t -9.0 · 1628 | -0.37 $ · 28 % (nec. 39 %) · t -1.9 · 118 | -3.16 $ · 10 % (nec. 82 %) · t -18.0 · 184 | -3.36 $ · 7 % (nec. 71 %) · t -36.9 · 671 | -0.54 $ · 0 % · t -4.3 · 55 |
| mitad a 2x, resto trailing 40 % | -2.95 $ · 10 % (nec. 50 %) · t -35.0 · 1248 | -1.32 $ · 19 % (nec. 40 %) · t -8.7 · 377 | -2.27 $ · 13 % (nec. 45 %) · t -14.8 · 409 | -0.91 $ · 17 % (nec. 32 %) · t -13.8 · 1628 | -0.81 $ · 22 % (nec. 40 %) · t -4.1 · 118 | -2.91 $ · 12 % (nec. 66 %) · t -15.9 · 184 | -2.37 $ · 10 % (nec. 51 %) · t -21.6 · 671 | -0.41 $ · 9 % (nec. 25 %) · t -2.3 · 55 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
