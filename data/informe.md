# Prueba en papel del radar

Actualizado: 2026-12-18 09:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **174** · abiertas: **24**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 174 | 9.2 % | 10.3 % | +520551.68 $ | +520545.60 $ | +2991.641 $ |
| Alertas de explosión | 121 | 8.3 % | 9.9 % | +520726.16 $ | +520722.38 $ | +4303.491 $ |
| Momentum | 47 | 8.5 % | 12.8 % | -167.10 $ | -169.41 $ | -3.604 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 23 | 13.0 % | 13.0 % | -65.73 $ | -67.53 $ | -2.936 $ |
| Sin filtro ENTRAR YA | 151 | 8.6 % | 9.9 % | +520617.41 $ | +520613.13 $ | +3447.769 $ |
| Anti-scam (todas) | 122 | 10.7 % | 10.7 % | -397.99 $ | -403.94 $ | -3.311 $ |
| **Anti-scam desde 17/12 17:00** | 106 | 10.4 % | 11.3 % | -362.49 $ | -367.58 $ | -3.468 $ |
| Rechazadas por anti-scam | 52 | 5.8 % | 9.6 % | +520949.67 $ | +520949.54 $ | +10018.260 $ |
| **Anti-scam v2 desde 17/12 18:50** | 61 | 9.8 % | 9.8 % | -216.02 $ | -219.38 $ | -3.596 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 60 | 8.3 % | 15.0 % | +520942.23 $ | +520941.23 $ | +8682.354 $ |

Cierres: liquidez desaparecida (rug): 89, stop -30 %: 73, TP hecho; resto al stop: 7, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts), Claude (+1.73 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 5 · confluencia 93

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
| Confluencia anti-scam v2 · plan | 161 | 3.7 % | -447.51 $ | -458.99 $ | -2.851 $ |
| Confluencia (3+ top) · plan | 192 | 3.6 % | -543.38 $ | -556.83 $ | -2.900 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.61 $ · 4 % · 84 | -3.47 $ · 3 % · 38 | -3.51 $ · 0 % · 14 | -5.12 $ · 0 % · 5 | – |
| todo a +20 %, stop −30 % | -1.56 $ · 60 % · 84 | -1.30 $ · 63 % · 38 | -1.59 $ · 57 % · 14 | -5.12 $ · 0 % · 5 | – |
| todo a +30 %, stop −20 % | -1.87 $ · 48 % · 84 | -1.49 $ · 50 % · 38 | -1.63 $ · 43 % · 14 | -5.12 $ · 0 % · 5 | – |
| todo a +50 %, stop −30 % | -2.36 $ · 36 % · 84 | -1.92 $ · 39 % · 38 | -1.80 $ · 43 % · 14 | -5.12 $ · 0 % · 5 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.26 $ · 30 % · 84 | -2.06 $ · 34 % · 38 | -1.97 $ · 29 % · 14 | -5.12 $ · 0 % · 5 | – |
| salir a los 30 min (stop −30 %) | -4.81 $ · 0 % · 84 | -4.60 $ · 0 % · 38 | -4.87 $ · 0 % · 14 | -5.12 $ · 0 % · 5 | – |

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
