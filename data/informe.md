# Prueba en papel del radar

Actualizado: 2026-12-27 04:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **2057** · abiertas: **17**

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|---|
| Todas | 2057 | 12.6 % | 70 % | 14.5 % | -7199.14 $ | -7261.15 $ | -3.530 $ | -60.5 |
| Alertas de explosión | 1363 | 10.0 % | 73 % | 13.1 % | -5175.36 $ | -5214.41 $ | -3.826 $ | -60.6 |
| Momentum | 666 | 17.0 % | 66 % | 17.7 % | -2007.97 $ | -2030.46 $ | -3.049 $ | -25.4 |
| Smart money | 28 | 39.3 % | 60 % | 7.1 % | -15.81 $ | -16.28 $ | -0.581 $ | -1.6 |
| Filtro ENTRAR YA | 132 | 18.9 % | 53 % | 22.0 % | -267.94 $ | -279.67 $ | -2.119 $ | -7.1 |
| Sin filtro ENTRAR YA | 1925 | 12.2 % | 72 % | 14.0 % | -6931.20 $ | -6981.48 $ | -3.627 $ | -62.2 |
| Anti-scam (todas) | 728 | 16.1 % | 59 % | 15.8 % | -1813.23 $ | -1863.30 $ | -2.559 $ | -23.4 |
| **Anti-scam desde 17/12 17:00** | 709 | 15.8 % | 59 % | 15.8 % | -1791.03 $ | -1840.23 $ | -2.596 $ | -23.6 |
| Rechazadas por anti-scam | 1329 | 10.8 % | 78 % | 13.8 % | -5385.91 $ | -5397.85 $ | -4.062 $ | -64.4 |
| **Anti-scam v2 desde 17/12 18:50** | 495 | 14.9 % | 57 % | 14.3 % | -1228.60 $ | -1262.11 $ | -2.550 $ | -19.0 |
| Rechazadas por v2 (desde 17/12 18:50) | 1502 | 11.9 % | 75 % | 14.8 % | -5806.86 $ | -5833.29 $ | -3.884 $ | -62.0 |

Cierres: liquidez desaparecida (rug): 1433, stop -30 %: 456, TP hecho; resto al stop: 87, cierre a las 24h: 81

**Mejores:** LAMPORT (+23.93 $, momentum), TAPP (+20.76 $, momentum), HELP (+17.44 $, momentum), APEWIRE (+12.32 $, new_alerts), CLANKER (+8.74 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), Anthropic (-5.24 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Jesus (-5.23 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Base tonta: tokens al azar (desde 18/12/2026)

2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Azar · plan | 263 | 12.5 % | 71 % | -844.26 $ | -863.43 $ | -3.283 $ | -21.7 |
| Azar + anti-scam v1 · plan | 240 | 13.8 % | 71 % | -736.95 $ | -755.37 $ | -3.147 $ | -19.6 |

## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)

Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.

| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| 20 holders · plan | 930 | 18.6 % | 66 % | -2518.56 $ | -2548.93 $ | -2.741 $ | -26.2 |
| 20 holders + anti-scam v2 · plan | 388 | 15.5 % | 51 % | -838.95 $ | -862.13 $ | -2.222 $ | -13.7 |
| Control sin filtro · plan | 682 | 0.7 % | 33 % | -2800.86 $ | -2837.32 $ | -4.160 $ | -47.4 |

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 36 · confluencia 111

| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |
|---|---|---|---|---|---|---|---|
| Copia top semanal · plan | 189 | 22.2 % | 39 % | -162.29 $ | -175.73 $ | -0.930 $ | -4.2 |
| Copia top semanal · espejo | 184 | 22.8 % | 40 % | -151.43 $ | -164.53 $ | -0.894 $ | -3.8 |
| Copia backtest+ · plan | 17 | 11.8 % | 30 % | -21.24 $ | -22.59 $ | -1.329 $ | -1.9 |
| Copia backtest+ · espejo | 17 | 11.8 % | 25 % | -13.87 $ | -15.24 $ | -0.897 $ | -1.3 |
| Copia resto del top · espejo | 167 | 24.0 % | 42 % | -137.56 $ | -149.29 $ | -0.894 $ | -3.6 |
| Copia con 2+ traders vigilados · plan | 8 | 37.5 % | 41 % | -1.48 $ | -1.87 $ | -0.233 $ | -0.2 |
| Copia anti-scam v2 · plan | 165 | 21.8 % | 40 % | -150.18 $ | -161.34 $ | -0.978 $ | -4.6 |
| Copia anti-scam v2 · espejo | 163 | 22.7 % | 43 % | -146.27 $ | -157.27 $ | -0.965 $ | -4.4 |
| Confluencia anti-scam v2 · plan | 2551 | 15.2 % | 33 % | -3448.62 $ | -3643.94 $ | -1.428 $ | -17.6 |
| Confluencia (3+ top) · plan | 3050 | 15.0 % | 34 % | -4348.70 $ | -4580.59 $ | -1.502 $ | -20.7 |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 18. Con backtest positivo (copia a 60 s, 7 días): CryptoHood55 (+13 %), TermiApes (+24 %), Manmemes (+5 %)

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
| plan actual (−30 %, mitad a 2x) | -3.20 $ · 8 % (nec. 65 %) · t -48.8 · 1407 | -1.64 $ · 18 % (nec. 56 %) · t -13.5 · 417 | -2.46 $ · 10 % (nec. 52 %) · t -18.3 · 443 | -1.03 $ · 16 % (nec. 36 %) · t -16.6 · 1838 | -0.85 $ · 24 % (nec. 46 %) · t -5.0 · 142 | -2.96 $ · 11 % (nec. 72 %) · t -18.3 · 210 | -2.49 $ · 9 % (nec. 64 %) · t -26.8 · 732 | -0.49 $ · 8 % (nec. 34 %) · t -3.6 · 63 |
| todo a +20 %, stop −30 % | -1.14 $ · 61 % (nec. 86 %) · t -17.7 · 1407 | -0.79 $ · 56 % (nec. 82 %) · t -9.2 · 417 | -0.88 $ · 63 % (nec. 85 %) · t -8.4 · 443 | -0.80 $ · 45 % (nec. 77 %) · t -24.0 · 1838 | -0.76 $ · 44 % (nec. 76 %) · t -7.0 · 142 | -0.92 $ · 65 % (nec. 87 %) · t -6.0 · 210 | -1.50 $ · 45 % (nec. 84 %) · t -16.7 · 732 | -0.51 $ · 11 % (nec. 56 %) · t -4.2 · 63 |
| todo a +30 %, stop −20 % | -1.40 $ · 47 % (nec. 77 %) · t -19.4 · 1407 | -0.82 $ · 39 % (nec. 66 %) · t -9.1 · 417 | -0.93 $ · 50 % (nec. 73 %) · t -8.1 · 443 | -0.77 $ · 29 % (nec. 59 %) · t -24.0 · 1838 | -0.71 $ · 29 % (nec. 59 %) · t -7.1 · 142 | -1.11 $ · 50 % (nec. 77 %) · t -6.4 · 210 | -1.47 $ · 39 % (nec. 75 %) · t -15.4 · 732 | -0.50 $ · 10 % (nec. 47 %) · t -4.1 · 63 |
| todo a +50 %, stop −30 % | -1.94 $ · 35 % (nec. 67 %) · t -22.9 · 1407 | -0.87 $ · 37 % (nec. 56 %) · t -7.3 · 417 | -1.24 $ · 42 % (nec. 64 %) · t -8.5 · 443 | -0.87 $ · 27 % (nec. 49 %) · t -20.1 · 1838 | -0.67 $ · 32 % (nec. 51 %) · t -4.5 · 142 | -1.44 $ · 40 % (nec. 67 %) · t -7.1 · 210 | -1.63 $ · 34 % (nec. 65 %) · t -14.8 · 732 | -0.46 $ · 10 % (nec. 32 %) · t -3.3 · 63 |
| mitad a +30 %, resto a 2x o a 0 % | -1.94 $ · 29 % (nec. 69 %) · t -26.8 · 1407 | -0.97 $ · 42 % (nec. 70 %) · t -9.2 · 417 | -1.22 $ · 40 % (nec. 65 %) · t -9.3 · 443 | -0.85 $ · 36 % (nec. 66 %) · t -21.6 · 1838 | -0.74 $ · 39 % (nec. 65 %) · t -5.5 · 142 | -1.85 $ · 30 % (nec. 74 %) · t -11.2 · 210 | -1.55 $ · 31 % (nec. 62 %) · t -14.5 · 732 | -0.45 $ · 10 % (nec. 32 %) · t -3.1 · 63 |
| salir a los 30 min (stop −30 %) | -3.67 $ · 6 % (nec. 54 %) · t -51.3 · 1407 | -1.58 $ · 15 % (nec. 42 %) · t -10.2 · 417 | -3.23 $ · 7 % (nec. 47 %) · t -20.9 · 443 | -0.80 $ · 16 % (nec. 31 %) · t -10.4 · 1838 | -0.38 $ · 30 % (nec. 43 %) · t -2.3 · 142 | -3.12 $ · 10 % (nec. 81 %) · t -19.1 · 210 | -3.33 $ · 7 % (nec. 72 %) · t -38.2 · 732 | -0.51 $ · 2 % (nec. 75 %) · t -4.6 · 63 |
| mitad a 2x, resto trailing 40 % | -2.94 $ · 11 % (nec. 50 %) · t -36.8 · 1407 | -1.26 $ · 20 % (nec. 40 %) · t -8.8 · 417 | -2.16 $ · 14 % (nec. 44 %) · t -14.4 · 443 | -0.92 $ · 16 % (nec. 32 %) · t -15.0 · 1838 | -0.69 $ · 25 % (nec. 40 %) · t -3.7 · 142 | -2.90 $ · 11 % (nec. 65 %) · t -17.0 · 210 | -2.33 $ · 11 % (nec. 51 %) · t -22.2 · 732 | -0.44 $ · 8 % (nec. 25 %) · t -2.8 · 63 |

Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2.

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
