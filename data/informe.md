# Prueba en papel del radar

Actualizado: 2026-12-18 11:16 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **186** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 186 | 9.1 % | 10.2 % | +520502.53 $ | +520496.25 $ | +2798.367 $ |
| Alertas de explosión | 129 | 8.5 % | 10.1 % | +520697.41 $ | +520693.43 $ | +4036.383 $ |
| Momentum | 51 | 7.8 % | 11.8 % | -187.50 $ | -189.81 $ | -3.722 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 23 | 13.0 % | 13.0 % | -65.73 $ | -67.53 $ | -2.936 $ |
| Sin filtro ENTRAR YA | 163 | 8.6 % | 9.8 % | +520568.26 $ | +520563.78 $ | +3193.643 $ |
| Anti-scam (todas) | 130 | 10.8 % | 10.8 % | -429.70 $ | -435.76 $ | -3.352 $ |
| **Anti-scam desde 17/12 17:00** | 114 | 10.5 % | 11.4 % | -394.21 $ | -399.40 $ | -3.503 $ |
| Rechazadas por anti-scam | 56 | 5.4 % | 8.9 % | +520932.23 $ | +520932.01 $ | +9302.357 $ |
| **Anti-scam v2 desde 17/12 18:50** | 65 | 10.8 % | 10.8 % | -227.33 $ | -230.80 $ | -3.551 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 68 | 7.4 % | 13.2 % | +520904.40 $ | +520903.30 $ | +7660.343 $ |

Cierres: liquidez desaparecida (rug): 99, stop -30 %: 75, TP hecho; resto al stop: 7, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts), Claude (+1.73 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 6 · confluencia 95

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
| Confluencia anti-scam v2 · plan | 180 | 3.3 % | -497.02 $ | -510.02 $ | -2.833 $ |
| Confluencia (3+ top) · plan | 214 | 3.3 % | -598.33 $ | -613.52 $ | -2.867 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.72 $ · 3 % · 94 | -3.62 $ · 2 % · 45 | -3.86 $ · 0 % · 18 | -5.12 $ · 0 % · 5 | – |
| todo a +20 %, stop −30 % | -1.45 $ · 62 % · 94 | -1.12 $ · 67 % · 45 | -1.09 $ · 67 % · 18 | -5.12 $ · 0 % · 5 | – |
| todo a +30 %, stop −20 % | -1.75 $ · 50 % · 94 | -1.36 $ · 53 % · 45 | -1.36 $ · 50 % · 18 | -5.12 $ · 0 % · 5 | – |
| todo a +50 %, stop −30 % | -2.27 $ · 37 % · 94 | -1.94 $ · 40 % · 45 | -2.13 $ · 39 % · 18 | -5.12 $ · 0 % · 5 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.23 $ · 30 % · 94 | -1.98 $ · 36 % · 45 | -1.90 $ · 33 % · 18 | -5.12 $ · 0 % · 5 | – |
| salir a los 30 min (stop −30 %) | -4.84 $ · 0 % · 94 | -4.68 $ · 0 % · 45 | -4.92 $ · 0 % · 18 | -5.12 $ · 0 % · 5 | – |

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
