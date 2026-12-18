# Prueba en papel del radar

Actualizado: 2026-12-18 11:02 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **185** · abiertas: **23**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 185 | 8.6 % | 9.7 % | +520501.84 $ | +520495.56 $ | +2813.490 $ |
| Alertas de explosión | 128 | 7.8 % | 9.4 % | +520696.72 $ | +520692.74 $ | +4067.912 $ |
| Momentum | 51 | 7.8 % | 11.8 % | -187.50 $ | -189.81 $ | -3.722 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 23 | 13.0 % | 13.0 % | -65.73 $ | -67.53 $ | -2.936 $ |
| Sin filtro ENTRAR YA | 162 | 8.0 % | 9.3 % | +520567.57 $ | +520563.09 $ | +3213.352 $ |
| Anti-scam (todas) | 129 | 10.1 % | 10.1 % | -430.39 $ | -436.45 $ | -3.383 $ |
| **Anti-scam desde 17/12 17:00** | 113 | 9.7 % | 10.6 % | -394.89 $ | -400.08 $ | -3.541 $ |
| Rechazadas por anti-scam | 56 | 5.4 % | 8.9 % | +520932.23 $ | +520932.01 $ | +9302.357 $ |
| **Anti-scam v2 desde 17/12 18:50** | 64 | 9.4 % | 9.4 % | -228.02 $ | -231.49 $ | -3.617 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 68 | 7.4 % | 13.2 % | +520904.40 $ | +520903.30 $ | +7660.343 $ |

Cierres: liquidez desaparecida (rug): 98, stop -30 %: 75, TP hecho; resto al stop: 7, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts), Claude (+1.73 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 6 · confluencia 96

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
| plan actual (−30 %, mitad a 2x) | -3.76 $ · 3 % · 93 | -3.69 $ · 2 % · 44 | -3.86 $ · 0 % · 18 | -5.12 $ · 0 % · 5 | – |
| todo a +20 %, stop −30 % | -1.47 $ · 61 % · 93 | -1.16 $ · 66 % · 44 | -1.09 $ · 67 % · 18 | -5.12 $ · 0 % · 5 | – |
| todo a +30 %, stop −20 % | -1.78 $ · 49 % · 93 | -1.42 $ · 52 % · 44 | -1.36 $ · 50 % · 18 | -5.12 $ · 0 % · 5 | – |
| todo a +50 %, stop −30 % | -2.31 $ · 37 % · 93 | -2.03 $ · 39 % · 44 | -2.13 $ · 39 % · 18 | -5.12 $ · 0 % · 5 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.29 $ · 29 % · 93 | -2.09 $ · 34 % · 44 | -1.90 $ · 33 % · 18 | -5.12 $ · 0 % · 5 | – |
| salir a los 30 min (stop −30 %) | -4.84 $ · 0 % · 93 | -4.67 $ · 0 % · 44 | -4.92 $ · 0 % · 18 | -5.12 $ · 0 % · 5 | – |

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
