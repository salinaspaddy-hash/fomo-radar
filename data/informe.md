# Prueba en papel del radar

Actualizado: 2026-12-18 04:17 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **138** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 138 | 10.1 % | 10.1 % | +520689.19 $ | +520684.05 $ | +3773.073 $ |
| Alertas de explosión | 97 | 9.3 % | 9.3 % | +520819.04 $ | +520815.86 $ | +5369.236 $ |
| Momentum | 35 | 8.6 % | 14.3 % | -122.48 $ | -124.43 $ | -3.555 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 18 | 11.1 % | 11.1 % | -54.16 $ | -55.58 $ | -3.088 $ |
| Sin filtro ENTRAR YA | 120 | 10.0 % | 10.0 % | +520743.36 $ | +520739.63 $ | +4339.497 $ |
| Anti-scam (todas) | 95 | 11.6 % | 11.6 % | -296.28 $ | -301.30 $ | -3.172 $ |
| **Anti-scam desde 17/12 17:00** | 79 | 11.4 % | 12.7 % | -260.78 $ | -264.93 $ | -3.354 $ |
| Rechazadas por anti-scam | 43 | 7.0 % | 7.0 % | +520985.47 $ | +520985.35 $ | +12115.938 $ |
| **Anti-scam v2 desde 17/12 18:50** | 46 | 10.9 % | 10.9 % | -164.52 $ | -167.19 $ | -3.635 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 40 | 10.0 % | 15.0 % | +521026.51 $ | +521025.65 $ | +13025.641 $ |

Cierres: liquidez desaparecida (rug): 66, stop -30 %: 62, cierre a las 24h: 5, TP hecho; resto al stop: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), Claude (+1.73 $, momentum), edge (+1.64 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts), SPACEX GIFT (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 62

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
| Confluencia anti-scam v2 · plan | 118 | 4.2 % | -323.69 $ | -332.18 $ | -2.815 $ |
| Confluencia (3+ top) · plan | 145 | 4.1 % | -408.66 $ | -418.96 $ | -2.889 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Jeff___86 (+18 %), crypto1000x (+2 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.52 $ · 5 % · 61 | -3.32 $ · 4 % · 24 | -3.52 $ · 0 % · 8 | -5.12 $ · 0 % · 4 | – |
| todo a +20 %, stop −30 % | -1.55 $ · 59 % · 61 | -1.00 $ · 67 % · 24 | -1.12 $ · 62 % · 8 | -5.12 $ · 0 % · 4 | – |
| todo a +30 %, stop −20 % | -1.88 $ · 46 % · 61 | -0.95 $ · 54 % · 24 | -1.38 $ · 38 % · 8 | -5.12 $ · 0 % · 4 | – |
| todo a +50 %, stop −30 % | -2.51 $ · 33 % · 61 | -1.87 $ · 38 % · 24 | -2.03 $ · 38 % · 8 | -5.12 $ · 0 % · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.27 $ · 31 % · 61 | -1.86 $ · 38 % · 24 | -1.99 $ · 25 % · 8 | -5.12 $ · 0 % · 4 | – |
| salir a los 30 min (stop −30 %) | -4.71 $ · 0 % · 61 | -4.31 $ · 0 % · 24 | -4.70 $ · 0 % · 8 | -5.12 $ · 0 % · 4 | – |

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
