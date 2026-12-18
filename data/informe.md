# Prueba en papel del radar

Actualizado: 2026-12-18 05:47 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **146** · abiertas: **28**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 146 | 10.3 % | 10.3 % | +520662.38 $ | +520656.81 $ | +3566.143 $ |
| Alertas de explosión | 102 | 8.8 % | 8.8 % | +520798.43 $ | +520795.05 $ | +5105.834 $ |
| Momentum | 38 | 10.5 % | 15.8 % | -128.67 $ | -130.87 $ | -3.444 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 19 | 10.5 % | 10.5 % | -56.51 $ | -58.02 $ | -3.054 $ |
| Sin filtro ENTRAR YA | 127 | 10.2 % | 10.2 % | +520718.89 $ | +520714.82 $ | +4100.117 $ |
| Anti-scam (todas) | 102 | 11.8 % | 11.8 % | -317.99 $ | -323.44 $ | -3.171 $ |
| **Anti-scam desde 17/12 17:00** | 86 | 11.6 % | 12.8 % | -282.50 $ | -287.08 $ | -3.338 $ |
| Rechazadas por anti-scam | 44 | 6.8 % | 6.8 % | +520980.37 $ | +520980.25 $ | +11840.460 $ |
| **Anti-scam v2 desde 17/12 18:50** | 50 | 10.0 % | 10.0 % | -176.82 $ | -179.78 $ | -3.596 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 44 | 11.4 % | 15.9 % | +521011.99 $ | +521010.99 $ | +11841.159 $ |

Cierres: liquidez desaparecida (rug): 70, stop -30 %: 65, TP hecho; resto al stop: 6, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), Claude (+1.73 $, momentum), edge (+1.64 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts), SPACEX GIFT (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 67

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
| Confluencia anti-scam v2 · plan | 134 | 4.5 % | -362.19 $ | -371.93 $ | -2.776 $ |
| Confluencia (3+ top) · plan | 164 | 4.3 % | -454.69 $ | -466.33 $ | -2.843 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.55 $ · 5 % · 65 | -3.34 $ · 4 % · 27 | -3.69 $ · 0 % · 9 | -5.12 $ · 0 % · 4 | – |
| todo a +20 %, stop −30 % | -1.50 $ · 60 % · 65 | -1.03 $ · 67 % · 27 | -0.92 $ · 67 % · 9 | -5.12 $ · 0 % · 4 | – |
| todo a +30 %, stop −20 % | -1.79 $ · 48 % · 65 | -0.95 $ · 56 % · 27 | -1.10 $ · 44 % · 9 | -5.12 $ · 0 % · 4 | – |
| todo a +50 %, stop −30 % | -2.44 $ · 34 % · 65 | -1.69 $ · 41 % · 27 | -1.57 $ · 44 % · 9 | -5.12 $ · 0 % · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.23 $ · 31 % · 65 | -1.82 $ · 37 % · 27 | -1.99 $ · 22 % · 9 | -5.12 $ · 0 % · 4 | – |
| salir a los 30 min (stop −30 %) | -4.73 $ · 0 % · 65 | -4.39 $ · 0 % · 27 | -4.75 $ · 0 % · 9 | -5.12 $ · 0 % · 4 | – |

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
