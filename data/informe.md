# Prueba en papel del radar

Actualizado: 2026-12-18 14:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **214** · abiertas: **22**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 214 | 10.3 % | 11.2 % | +520414.81 $ | +520408.04 $ | +2431.813 $ |
| Alertas de explosión | 147 | 10.2 % | 11.6 % | +520636.59 $ | +520632.40 $ | +3541.717 $ |
| Momentum | 61 | 8.2 % | 11.5 % | -214.41 $ | -216.99 $ | -3.557 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 23 | 13.0 % | 13.0 % | -65.73 $ | -67.53 $ | -2.936 $ |
| Sin filtro ENTRAR YA | 191 | 9.9 % | 11.0 % | +520480.54 $ | +520475.57 $ | +2725.003 $ |
| Anti-scam (todas) | 140 | 12.9 % | 12.9 % | -433.80 $ | -440.28 $ | -3.145 $ |
| **Anti-scam desde 17/12 17:00** | 122 | 11.5 % | 12.3 % | -411.48 $ | -417.09 $ | -3.419 $ |
| Rechazadas por anti-scam | 74 | 5.4 % | 8.1 % | +520848.60 $ | +520848.31 $ | +7038.491 $ |
| **Anti-scam v2 desde 17/12 18:50** | 69 | 13.0 % | 13.0 % | -231.07 $ | -234.78 $ | -3.403 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 90 | 6.7 % | 11.1 % | +520807.23 $ | +520805.89 $ | +5786.732 $ |

Cierres: liquidez desaparecida (rug): 118, stop -30 %: 80, TP hecho; resto al stop: 9, cierre a las 24h: 7

**Mejores:** GEN (+521180.24 $, new_alerts), CLANKER (+8.74 $, momentum), LAURA (+4.44 $, new_alerts), HALO (+2.57 $, new_alerts), e/opt (+2.39 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 6 · confluencia 101

| Estrategia | N | Ganadoras (pes.) | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|
| Copia top semanal · plan | 0 | – | – | – | – |
| Copia top semanal · espejo | 1 | 0.0 % | -0.61 $ | -0.61 $ | -0.611 $ |
| Copia backtest+ · plan | 0 | – | – | – | – |
| Copia backtest+ · espejo | 0 | – | – | – | – |
| Copia resto del top · espejo | 1 | 0.0 % | -0.61 $ | -0.61 $ | -0.611 $ |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – |
| Copia anti-scam v2 · plan | 0 | – | – | – | – |
| Copia anti-scam v2 · espejo | 1 | 0.0 % | -0.61 $ | -0.61 $ | -0.611 $ |
| Confluencia anti-scam v2 · plan | 197 | 3.6 % | -538.05 $ | -552.40 $ | -2.804 $ |
| Confluencia (3+ top) · plan | 234 | 3.4 % | -646.60 $ | -663.33 $ | -2.835 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.68 $ · 4 % · 116 | -3.23 $ · 6 % · 52 | -3.61 $ · 4 % · 25 | -5.13 $ · 0 % · 6 | – |
| todo a +20 %, stop −30 % | -1.47 $ · 61 % · 116 | -1.04 $ · 67 % · 52 | -1.16 $ · 64 % · 25 | -5.13 $ · 0 % · 6 | – |
| todo a +30 %, stop −20 % | -1.77 $ · 48 % · 116 | -1.24 $ · 54 % · 52 | -1.61 $ · 44 % · 25 | -5.13 $ · 0 % · 6 | – |
| todo a +50 %, stop −30 % | -2.41 $ · 34 % · 116 | -1.76 $ · 40 % · 52 | -2.54 $ · 32 % · 25 | -5.13 $ · 0 % · 6 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.32 $ · 28 % · 116 | -1.77 $ · 38 % · 52 | -2.22 $ · 28 % · 25 | -5.13 $ · 0 % · 6 | – |
| salir a los 30 min (stop −30 %) | -4.68 $ · 3 % · 116 | -4.27 $ · 6 % · 52 | -4.59 $ · 4 % · 25 | -5.13 $ · 0 % · 6 | – |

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
