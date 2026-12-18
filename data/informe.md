# Prueba en papel del radar

Actualizado: 2026-12-18 08:02 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **167** · abiertas: **27**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 167 | 9.6 % | 10.2 % | +520573.92 $ | +520567.94 $ | +3117.173 $ |
| Alertas de explosión | 116 | 8.6 % | 9.5 % | +520739.94 $ | +520736.27 $ | +4489.106 $ |
| Momentum | 45 | 8.9 % | 13.3 % | -158.65 $ | -160.95 $ | -3.577 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 22 | 13.6 % | 13.6 % | -63.97 $ | -65.77 $ | -2.990 $ |
| Sin filtro ENTRAR YA | 145 | 9.0 % | 9.7 % | +520637.89 $ | +520633.72 $ | +3590.577 $ |
| Anti-scam (todas) | 116 | 11.2 % | 11.2 % | -375.84 $ | -381.68 $ | -3.290 $ |
| **Anti-scam desde 17/12 17:00** | 100 | 11.0 % | 12.0 % | -340.34 $ | -345.32 $ | -3.453 $ |
| Rechazadas por anti-scam | 51 | 5.9 % | 7.8 % | +520949.75 $ | +520949.63 $ | +10214.699 $ |
| **Anti-scam v2 desde 17/12 18:50** | 59 | 10.2 % | 10.2 % | -209.16 $ | -212.52 $ | -3.602 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 56 | 8.9 % | 14.3 % | +520955.87 $ | +520954.87 $ | +9302.766 $ |

Cierres: liquidez desaparecida (rug): 85, stop -30 %: 70, TP hecho; resto al stop: 7, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts), Claude (+1.73 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 5 · confluencia 87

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
| Confluencia anti-scam v2 · plan | 152 | 3.9 % | -419.41 $ | -430.28 $ | -2.831 $ |
| Confluencia (3+ top) · plan | 183 | 3.8 % | -515.27 $ | -528.12 $ | -2.886 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.66 $ · 4 % · 80 | -3.47 $ · 3 % · 35 | -3.76 $ · 0 % · 13 | -5.12 $ · 0 % · 5 | – |
| todo a +20 %, stop −30 % | -1.60 $ · 59 % · 80 | -1.30 $ · 63 % · 35 | -1.76 $ · 54 % · 13 | -5.12 $ · 0 % · 5 | – |
| todo a +30 %, stop −20 % | -1.87 $ · 48 % · 80 | -1.36 $ · 51 % · 35 | -1.85 $ · 38 % · 13 | -5.12 $ · 0 % · 5 | – |
| todo a +50 %, stop −30 % | -2.40 $ · 35 % · 80 | -1.85 $ · 40 % · 35 | -2.10 $ · 38 % · 13 | -5.12 $ · 0 % · 5 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.32 $ · 29 % · 80 | -2.03 $ · 34 % · 35 | -2.34 $ · 23 % · 13 | -5.12 $ · 0 % · 5 | – |
| salir a los 30 min (stop −30 %) | -4.80 $ · 0 % · 80 | -4.56 $ · 0 % · 35 | -4.86 $ · 0 % · 13 | -5.12 $ · 0 % · 5 | – |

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
