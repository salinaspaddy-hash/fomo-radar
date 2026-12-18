# Prueba en papel del radar

Actualizado: 2026-12-18 12:47 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **199** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 199 | 9.5 % | 10.6 % | +520467.72 $ | +520461.09 $ | +2615.382 $ |
| Alertas de explosión | 137 | 8.8 % | 10.2 % | +520665.27 $ | +520661.15 $ | +3800.446 $ |
| Momentum | 56 | 8.9 % | 12.5 % | -190.19 $ | -192.69 $ | -3.441 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 23 | 13.0 % | 13.0 % | -65.73 $ | -67.53 $ | -2.936 $ |
| Sin filtro ENTRAR YA | 176 | 9.1 % | 10.2 % | +520533.44 $ | +520528.62 $ | +2957.549 $ |
| Anti-scam (todas) | 137 | 11.7 % | 11.7 % | -436.99 $ | -443.39 $ | -3.236 $ |
| **Anti-scam desde 17/12 17:00** | 120 | 10.8 % | 11.7 % | -410.23 $ | -415.76 $ | -3.465 $ |
| Rechazadas por anti-scam | 62 | 4.8 % | 8.1 % | +520904.70 $ | +520904.47 $ | +8401.685 $ |
| **Anti-scam v2 desde 17/12 18:50** | 68 | 11.8 % | 11.8 % | -233.64 $ | -237.35 $ | -3.490 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 77 | 6.5 % | 11.7 % | +520867.15 $ | +520865.95 $ | +6764.493 $ |

Cierres: liquidez desaparecida (rug): 106, stop -30 %: 79, TP hecho; resto al stop: 8, cierre a las 24h: 6

**Mejores:** GEN (+521180.24 $, new_alerts), CLANKER (+8.74 $, momentum), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 6 · confluencia 98

| Estrategia | N | Ganadoras (pes.) | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|
| Copia top semanal · plan | 0 | – | – | – | – |
| Copia top semanal · espejo | 0 | – | – | – | – |
| Copia backtest+ · plan | 0 | – | – | – | – |
| Copia backtest+ · espejo | 0 | – | – | – | – |
| Copia resto del top · espejo | 0 | – | – | – | – |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – |
| Copia anti-scam v2 · plan | 0 | – | – | – | – |
| Copia anti-scam v2 · espejo | 0 | – | – | – | – |
| Confluencia anti-scam v2 · plan | 187 | 3.7 % | -511.10 $ | -524.62 $ | -2.805 $ |
| Confluencia (3+ top) · plan | 223 | 3.6 % | -617.83 $ | -633.62 $ | -2.841 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.68 $ · 4 % · 102 | -3.44 $ · 4 % · 49 | -3.40 $ · 5 % · 20 | -5.13 $ · 0 % · 6 | – |
| todo a +20 %, stop −30 % | -1.40 $ · 63 % · 102 | -1.10 $ · 67 % · 49 | -0.92 $ · 70 % · 20 | -5.13 $ · 0 % · 6 | – |
| todo a +30 %, stop −20 % | -1.65 $ · 52 % · 102 | -1.29 $ · 55 % · 49 | -1.11 $ · 55 % · 20 | -5.13 $ · 0 % · 6 | – |
| todo a +50 %, stop −30 % | -2.25 $ · 37 % · 102 | -1.83 $ · 41 % · 49 | -2.07 $ · 40 % · 20 | -5.13 $ · 0 % · 6 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.21 $ · 29 % · 102 | -1.91 $ · 37 % · 49 | -1.67 $ · 35 % · 20 | -5.13 $ · 0 % · 6 | – |
| salir a los 30 min (stop −30 %) | -4.77 $ · 1 % · 102 | -4.52 $ · 2 % · 49 | -4.62 $ · 5 % · 20 | -5.13 $ · 0 % · 6 | – |

**Validación (alertas desde el 19/12)**

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | – | – | – | – | – |
| todo a +20 %, stop −30 % | – | – | – | – | – |
| todo a +30 %, stop −20 % | – | – | – | – | – |
| todo a +50 %, stop −30 % | – | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | – | – | – | – | – |
| salir a los 30 min (stop −30 %) | – | – | – | – | – |

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
