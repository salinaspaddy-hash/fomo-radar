# Prueba en papel del radar

Actualizado: 2026-12-18 04:02 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **135** · abiertas: **27**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 135 | 10.4 % | 9.6 % | +520696.98 $ | +520691.83 $ | +3856.977 $ |
| Alertas de explosión | 95 | 9.5 % | 8.4 % | +520824.22 $ | +520821.03 $ | +5482.327 $ |
| Momentum | 35 | 8.6 % | 14.3 % | -122.48 $ | -124.43 $ | -3.555 $ |
| Smart money | 5 | 40.0 % | 0.0 % | -4.77 $ | -4.77 $ | -0.954 $ |
| Filtro ENTRAR YA | 18 | 11.1 % | 11.1 % | -54.16 $ | -55.58 $ | -3.088 $ |
| Sin filtro ENTRAR YA | 117 | 10.3 % | 9.4 % | +520751.14 $ | +520747.41 $ | +4450.833 $ |
| Anti-scam (todas) | 94 | 11.7 % | 11.7 % | -293.67 $ | -298.69 $ | -3.178 $ |
| **Anti-scam desde 17/12 17:00** | 78 | 11.5 % | 12.8 % | -258.18 $ | -262.33 $ | -3.363 $ |
| Rechazadas por anti-scam | 41 | 7.3 % | 4.9 % | +520990.65 $ | +520990.52 $ | +12707.086 $ |
| **Anti-scam v2 desde 17/12 18:50** | 45 | 11.1 % | 11.1 % | -161.91 $ | -164.59 $ | -3.658 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 38 | 10.5 % | 13.2 % | +521031.69 $ | +521030.82 $ | +13711.337 $ |

Cierres: liquidez desaparecida (rug): 64, stop -30 %: 61, cierre a las 24h: 5, TP hecho; resto al stop: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), Claude (+1.73 $, momentum), edge (+1.64 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts), SPACEX GIFT (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 60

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
| Confluencia anti-scam v2 · plan | 117 | 4.3 % | -320.32 $ | -328.73 $ | -2.810 $ |
| Confluencia (3+ top) · plan | 144 | 4.2 % | -405.29 $ | -415.51 $ | -2.885 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Jeff___86 (+18 %), crypto1000x (+2 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.55 $ · 5 % · 59 | -3.32 $ · 4 % · 24 | -3.52 $ · 0 % · 8 | -5.12 $ · 0 % · 4 | – |
| todo a +20 %, stop −30 % | -1.63 $ · 58 % · 59 | -1.00 $ · 67 % · 24 | -1.12 $ · 62 % · 8 | -5.12 $ · 0 % · 4 | – |
| todo a +30 %, stop −20 % | -1.99 $ · 44 % · 59 | -0.95 $ · 54 % · 24 | -1.38 $ · 38 % · 8 | -5.12 $ · 0 % · 4 | – |
| todo a +50 %, stop −30 % | -2.54 $ · 32 % · 59 | -1.87 $ · 38 % · 24 | -2.03 $ · 38 % · 8 | -5.12 $ · 0 % · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.36 $ · 31 % · 59 | -1.86 $ · 38 % · 24 | -1.99 $ · 25 % · 8 | -5.12 $ · 0 % · 4 | – |
| salir a los 30 min (stop −30 %) | -4.69 $ · 0 % · 59 | -4.31 $ · 0 % · 24 | -4.70 $ · 0 % · 8 | -5.12 $ · 0 % · 4 | – |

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
