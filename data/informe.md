# Prueba en papel del radar

Actualizado: 2026-12-19 20:02 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **515** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 515 | 7.8 % | 72 % | 8.2 % | -1950.26 $ | -1965.80 $ | -3.817 $ | -39.6 |
| Alertas de explosión | 339 | 7.1 % | 74 % | 8.3 % | -1365.23 $ | -1373.59 $ | -4.052 $ | -36.1 |
| Momentum | 167 | 8.4 % | 68 % | 8.4 % | -573.07 $ | -580.04 $ | -3.473 $ | -19.1 |
| Smart money | 9 | 22.2 % | 74 % | 0.0 % | -11.96 $ | -12.16 $ | -1.352 $ | -3.2 |
| Filtro ENTRAR YA | 35 | 8.6 % | 73 % | 8.6 % | -105.92 $ | -108.55 $ | -3.102 $ | -9.2 |
| Sin filtro ENTRAR YA | 480 | 7.7 % | 72 % | 8.1 % | -1844.34 $ | -1857.25 $ | -3.869 $ | -38.6 |
| Anti-scam (todas) | 237 | 11.0 % | 66 % | 10.1 % | -708.78 $ | -722.12 $ | -3.047 $ | -19.4 |
| **Anti-scam desde 17/12 17:00** | 218 | 9.6 % | 69 % | 9.6 % | -686.58 $ | -699.06 $ | -3.207 $ | -21.1 |
| Rechazadas por anti-scam | 278 | 5.0 % | 81 % | 6.5 % | -1241.48 $ | -1243.68 $ | -4.474 $ | -43.3 |
| **Anti-scam v2 desde 17/12 18:50** | 138 | 9.4 % | 73 % | 8.0 % | -448.98 $ | -457.15 $ | -3.313 $ | -18.4 |
| Rechazadas por v2 (desde 17/12 18:50) | 317 | 6.0 % | 75 % | 8.2 % | -1337.60 $ | -1342.90 $ | -4.236 $ | -38.2 |

Cierres: liquidez desaparecida (rug): 331, stop -30 %: 147, cierre a las 24h: 23, TP hecho; resto al stop: 14

**Mejores:** CLANKER (+8.74 $, momentum), INUTILITY (+8.04 $, new_alerts), SAKURA  (+7.87 $, momentum), LAURA (+4.44 $, new_alerts), SI (+3.76 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 36 | 22.2 % | 66 % | -86.65 $ | -89.92 $ | -2.498 $ | -5.2 |
| Azar + anti-scam v1 · plan | 31 | 25.8 % | 64 % | -61.15 $ | -64.24 $ | -2.072 $ | -4.0 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 126 | 20.6 % | 66 % | -371.44 $ | -374.25 $ | -2.970 $ | -8.2 |
| 20 holders + anti-scam v2 · plan | 43 | 14.0 % | 56 % | -124.23 $ | -126.62 $ | -2.945 $ | -5.5 |
| Control sin filtro · plan | 7 | 0.0 % | – | -20.97 $ | -21.41 $ | -3.059 $ | -3.1 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 11 · confluencia 103

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 16 | 6.2 % | 85 % | -27.31 $ | -28.33 $ | -1.771 $ | -4.6 |
| Copia top semanal · espejo | 14 | 28.6 % | 64 % | -13.44 $ | -14.18 $ | -1.013 $ | -1.8 |
| Copia backtest+ · plan | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia backtest+ · espejo | 2 | 0.0 % | – | -1.05 $ | -1.29 $ | -0.644 $ | – |
| Copia resto del top · espejo | 12 | 33.3 % | 68 % | -12.40 $ | -12.89 $ | -1.074 $ | -1.7 |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – | – | – |
| Copia anti-scam v2 · plan | 14 | 7.1 % | 86 % | -26.46 $ | -27.37 $ | -1.955 $ | -4.8 |
| Copia anti-scam v2 · espejo | 12 | 33.3 % | 68 % | -12.60 $ | -13.22 $ | -1.101 $ | -1.7 |
| Confluencia anti-scam v2 · plan | 512 | 11.3 % | 34 % | -905.90 $ | -945.33 $ | -1.846 $ | -11.8 |
| Confluencia (3+ top) · plan | 599 | 11.4 % | 33 % | -1057.56 $ | -1103.33 $ | -1.842 $ | -11.6 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 9. Con backtest positivo (copia a 60 s, 7 días): ninguno

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.14 $ · 9 % (nec. 70 %) · t -22.8 · 279 | -2.12 $ · 14 % (nec. 62 %) · t -11.6 · 153 | -2.60 $ · 10 % (nec. 57 %) · t -9.0 · 73 | -1.15 $ · 14 % (nec. 37 %) · t -9.1 · 330 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 33 % (nec. 54 %) · t -1.5 · 18 | -1.52 $ · 12 % (nec. 34 %) · t -2.0 · 24 | -0.31 $ · 0 % · t – · 1 |
| todo a +20 %, stop −30 % | -1.18 $ · 59 % (nec. 86 %) · t -8.2 · 279 | -0.56 $ · 65 % (nec. 82 %) · t -3.9 · 153 | -0.90 $ · 59 % (nec. 84 %) · t -3.7 · 73 | -0.84 $ · 43 % (nec. 77 %) · t -10.8 · 330 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.38 $ · 78 % (nec. 87 %) · t -0.8 · 18 | -1.42 $ · 54 % (nec. 87 %) · t -2.7 · 24 | -0.31 $ · 0 % · t – · 1 |
| todo a +30 %, stop −20 % | -1.51 $ · 42 % (nec. 76 %) · t -9.6 · 279 | -0.69 $ · 46 % (nec. 68 %) · t -4.3 · 153 | -1.13 $ · 40 % (nec. 71 %) · t -4.3 · 73 | -0.74 $ · 30 % (nec. 59 %) · t -9.9 · 330 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.23 $ · 67 % (nec. 73 %) · t -0.5 · 18 | -1.53 $ · 38 % (nec. 75 %) · t -2.9 · 24 | -0.31 $ · 0 % · t – · 1 |
| todo a +50 %, stop −30 % | -2.08 $ · 29 % (nec. 66 %) · t -11.7 · 279 | -1.15 $ · 34 % (nec. 58 %) · t -5.6 · 153 | -1.83 $ · 26 % (nec. 63 %) · t -5.9 · 73 | -0.85 $ · 27 % (nec. 49 %) · t -8.4 · 330 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.22 $ · 56 % (nec. 60 %) · t -0.4 · 18 | -0.85 $ · 50 % (nec. 65 %) · t -1.3 · 24 | -0.31 $ · 0 % · t – · 1 |
| mitad a +30 %, resto a 2x o a 0 % | -2.03 $ · 31 % (nec. 77 %) · t -13.3 · 279 | -0.97 $ · 47 % (nec. 74 %) · t -5.4 · 153 | -1.70 $ · 32 % (nec. 77 %) · t -6.4 · 73 | -0.92 $ · 35 % (nec. 69 %) · t -10.4 · 330 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -0.38 $ · 56 % (nec. 64 %) · t -0.6 · 18 | -0.74 $ · 46 % (nec. 58 %) · t -1.1 · 24 | -0.31 $ · 0 % · t – · 1 |
| salir a los 30 min (stop −30 %) | -3.29 $ · 9 % (nec. 70 %) · t -22.7 · 279 | -2.20 $ · 14 % (nec. 61 %) · t -10.7 · 153 | -2.59 $ · 8 % (nec. 54 %) · t -8.5 · 73 | -0.60 $ · 15 % (nec. 23 %) · t -1.7 · 330 | -0.10 $ · 0 % · t – · 2 | -2.01 $ · 11 % (nec. 92 %) · t -3.6 · 18 | -2.82 $ · 12 % (nec. 39 %) · t -2.8 · 24 | -0.31 $ · 0 % · t – · 1 |
| mitad a 2x, resto trailing 40 % | -2.91 $ · 11 % (nec. 54 %) · t -17.5 · 279 | -1.77 $ · 17 % (nec. 46 %) · t -7.7 · 153 | -2.51 $ · 11 % (nec. 53 %) · t -8.3 · 73 | -1.08 $ · 14 % (nec. 33 %) · t -8.8 · 330 | -0.02 $ · 50 % (nec. 52 %) · t – · 2 | -1.05 $ · 33 % (nec. 54 %) · t -1.5 · 18 | -1.77 $ · 12 % (nec. 47 %) · t -3.1 · 24 | -0.31 $ · 0 % · t – · 1 |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top | Azar (base) | 20 holders | Lanzam. sin filtro |
|---|---|---|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -4.34 $ · 1 % (nec. 79 %) · t -27.8 · 117 | -3.38 $ · 0 % · t -5.6 · 10 | -3.90 $ · 0 % · t -12.8 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -5.15 $ · 0 % · t -560.4 · 9 | -3.46 $ · 1 % (nec. 73 %) · t -12.2 · 68 | – |
| todo a +20 %, stop −30 % | -1.58 $ · 59 % (nec. 88 %) · t -6.2 · 117 | -1.90 $ · 40 % (nec. 87 %) · t -2.4 · 10 | -1.48 $ · 58 % (nec. 87 %) · t -3.5 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -1.35 $ · 67 % (nec. 90 %) · t -1.4 · 9 | -2.31 $ · 49 % (nec. 89 %) · t -6.6 · 68 | – |
| todo a +30 %, stop −20 % | -2.07 $ · 44 % (nec. 80 %) · t -7.5 · 117 | -2.67 $ · 10 % (nec. 75 %) · t -3.8 · 10 | -1.74 $ · 45 % (nec. 78 %) · t -3.8 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -1.72 $ · 56 % (nec. 83 %) · t -1.6 · 9 | -2.30 $ · 44 % (nec. 81 %) · t -6.1 · 68 | – |
| todo a +50 %, stop −30 % | -2.82 $ · 29 % (nec. 70 %) · t -9.4 · 117 | -2.43 $ · 20 % (nec. 64 %) · t -2.8 · 10 | -2.01 $ · 38 % (nec. 68 %) · t -3.8 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -3.57 $ · 22 % (nec. 73 %) · t -3.4 · 9 | -2.25 $ · 40 % (nec. 71 %) · t -5.2 · 68 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.90 $ · 18 % (nec. 71 %) · t -12.2 · 117 | -2.78 $ · 20 % (nec. 95 %) · t -4.0 · 10 | -2.42 $ · 22 % (nec. 65 %) · t -5.4 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -3.45 $ · 0 % · t -6.4 · 9 | -2.13 $ · 37 % (nec. 67 %) · t -4.9 · 68 | – |
| salir a los 30 min (stop −30 %) | -4.91 $ · 0 % · t -68.4 · 117 | -4.17 $ · 0 % · t -8.4 · 10 | -4.70 $ · 0 % · t -27.2 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -5.15 $ · 0 % · t -560.4 · 9 | -5.06 $ · 0 % · t -104.0 · 68 | – |
| mitad a 2x, resto trailing 40 % | -4.17 $ · 5 % (nec. 59 %) · t -20.6 · 117 | -3.04 $ · 10 % (nec. 56 %) · t -3.6 · 10 | -3.61 $ · 8 % (nec. 54 %) · t -8.7 · 40 | -5.13 $ · 0 % · t -284.4 · 4 | – | -5.15 $ · 0 % · t -560.4 · 9 | -3.31 $ · 4 % (nec. 49 %) · t -10.2 · 68 | – |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
