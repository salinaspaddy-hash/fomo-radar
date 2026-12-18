# Prueba en papel del radar

Actualizado: 2026-12-18 05:02 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **140** · abiertas: **33**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 140 | 10.0 % | 10.0 % | +520678.99 $ | +520673.85 $ | +3719.099 $ |
| Alertas de explosión | 99 | 9.1 % | 9.1 % | +520808.84 $ | +520805.66 $ | +5260.663 $ |
| Momentum | 35 | 8.6 % | 14.3 % | -122.48 $ | -124.43 $ | -3.555 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 18 | 11.1 % | 11.1 % | -54.16 $ | -55.58 $ | -3.088 $ |
| Sin filtro ENTRAR YA | 122 | 9.8 % | 9.8 % | +520733.16 $ | +520729.43 $ | +4268.274 $ |
| Anti-scam (todas) | 96 | 11.5 % | 11.5 % | -301.38 $ | -306.40 $ | -3.192 $ |
| **Anti-scam desde 17/12 17:00** | 80 | 11.2 % | 12.5 % | -265.88 $ | -270.03 $ | -3.375 $ |
| Rechazadas por anti-scam | 44 | 6.8 % | 6.8 % | +520980.37 $ | +520980.25 $ | +11840.460 $ |
| **Anti-scam v2 desde 17/12 18:50** | 46 | 10.9 % | 10.9 % | -164.52 $ | -167.19 $ | -3.635 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 42 | 9.5 % | 14.3 % | +521016.31 $ | +521015.45 $ | +12405.130 $ |

Cierres: liquidez desaparecida (rug): 68, stop -30 %: 62, cierre a las 24h: 5, TP hecho; resto al stop: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), Claude (+1.73 $, momentum), edge (+1.64 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts), SPACEX GIFT (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 70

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
| Confluencia anti-scam v2 · plan | 123 | 4.9 % | -332.87 $ | -341.78 $ | -2.779 $ |
| Confluencia (3+ top) · plan | 152 | 4.6 % | -423.65 $ | -434.45 $ | -2.858 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Jeff___86 (+18 %), crypto1000x (+2 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.57 $ · 5 % · 63 | -3.39 $ · 4 % · 25 | -3.52 $ · 0 % · 8 | -5.12 $ · 0 % · 4 | – |
| todo a +20 %, stop −30 % | -1.57 $ · 59 % · 63 | -1.16 $ · 64 % · 25 | -1.12 $ · 62 % · 8 | -5.12 $ · 0 % · 4 | – |
| todo a +30 %, stop −20 % | -1.89 $ · 46 % · 63 | -1.11 $ · 52 % · 25 | -1.38 $ · 38 % · 8 | -5.12 $ · 0 % · 4 | – |
| todo a +50 %, stop −30 % | -2.59 $ · 32 % · 63 | -2.00 $ · 36 % · 25 | -2.03 $ · 38 % · 8 | -5.12 $ · 0 % · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.31 $ · 30 % · 63 | -1.99 $ · 36 % · 25 | -1.99 $ · 25 % · 8 | -5.12 $ · 0 % · 4 | – |
| salir a los 30 min (stop −30 %) | -4.72 $ · 0 % · 63 | -4.34 $ · 0 % · 25 | -4.70 $ · 0 % · 8 | -5.12 $ · 0 % · 4 | – |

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
