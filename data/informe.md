# Prueba en papel del radar

Actualizado: 2026-12-18 08:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **170** · abiertas: **24**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 170 | 9.4 % | 10.6 % | +520565.38 $ | +520559.40 $ | +3062.114 $ |
| Alertas de explosión | 117 | 8.5 % | 10.3 % | +520739.85 $ | +520736.19 $ | +4450.737 $ |
| Momentum | 47 | 8.5 % | 12.8 % | -167.10 $ | -169.41 $ | -3.604 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 22 | 13.6 % | 13.6 % | -63.97 $ | -65.77 $ | -2.990 $ |
| Sin filtro ENTRAR YA | 148 | 8.8 % | 10.1 % | +520629.35 $ | +520625.18 $ | +3517.738 $ |
| Anti-scam (todas) | 118 | 11.0 % | 11.0 % | -384.29 $ | -390.14 $ | -3.306 $ |
| **Anti-scam desde 17/12 17:00** | 102 | 10.8 % | 11.8 % | -348.80 $ | -353.77 $ | -3.468 $ |
| Rechazadas por anti-scam | 52 | 5.8 % | 9.6 % | +520949.67 $ | +520949.54 $ | +10018.260 $ |
| **Anti-scam v2 desde 17/12 18:50** | 60 | 10.0 % | 10.0 % | -214.26 $ | -217.62 $ | -3.627 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 58 | 8.6 % | 15.5 % | +520952.43 $ | +520951.43 $ | +8981.921 $ |

Cierres: liquidez desaparecida (rug): 87, stop -30 %: 71, TP hecho; resto al stop: 7, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts), Claude (+1.73 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 5 · confluencia 85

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
| Confluencia anti-scam v2 · plan | 157 | 3.8 % | -436.86 $ | -448.15 $ | -2.854 $ |
| Confluencia (3+ top) · plan | 188 | 3.7 % | -532.73 $ | -545.99 $ | -2.904 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.58 $ · 4 % · 82 | -3.38 $ · 3 % · 36 | -3.51 $ · 0 % · 14 | -5.12 $ · 0 % · 5 | – |
| todo a +20 %, stop −30 % | -1.55 $ · 60 % · 82 | -1.25 $ · 64 % · 36 | -1.59 $ · 57 % · 14 | -5.12 $ · 0 % · 5 | – |
| todo a +30 %, stop −20 % | -1.79 $ · 49 % · 82 | -1.29 $ · 53 % · 36 | -1.63 $ · 43 % · 14 | -5.12 $ · 0 % · 5 | – |
| todo a +50 %, stop −30 % | -2.29 $ · 37 % · 82 | -1.74 $ · 42 % · 36 | -1.80 $ · 43 % · 14 | -5.12 $ · 0 % · 5 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.19 $ · 30 % · 82 | -1.89 $ · 36 % · 36 | -1.97 $ · 29 % · 14 | -5.12 $ · 0 % · 5 | – |
| salir a los 30 min (stop −30 %) | -4.81 $ · 0 % · 82 | -4.57 $ · 0 % · 36 | -4.87 $ · 0 % · 14 | -5.12 $ · 0 % · 5 | – |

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
