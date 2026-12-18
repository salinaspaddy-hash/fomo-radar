# Prueba en papel del radar

Actualizado: 2026-12-18 02:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **125** · abiertas: **28**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 125 | 8.8 % | 9.6 % | +520720.55 $ | +520715.88 $ | +4165.727 $ |
| Alertas de explosión | 90 | 8.9 % | 7.8 % | +520840.54 $ | +520837.66 $ | +5787.085 $ |
| Momentum | 32 | 9.4 % | 15.6 % | -113.90 $ | -115.68 $ | -3.615 $ |
| Smart money | 3 | 0.0 % | 0.0 % | -6.10 $ | -6.10 $ | -2.034 $ |
| Filtro ENTRAR YA | 16 | 12.5 % | 12.5 % | -46.74 $ | -47.99 $ | -2.999 $ |
| Sin filtro ENTRAR YA | 109 | 8.3 % | 9.2 % | +520767.29 $ | +520763.87 $ | +4777.650 $ |
| Anti-scam (todas) | 86 | 10.5 % | 11.6 % | -271.55 $ | -276.09 $ | -3.210 $ |
| **Anti-scam desde 17/12 17:00** | 71 | 11.3 % | 12.7 % | -235.00 $ | -238.68 $ | -3.362 $ |
| Rechazadas por anti-scam | 39 | 5.1 % | 5.1 % | +520992.10 $ | +520991.97 $ | +13358.769 $ |
| **Anti-scam v2 desde 17/12 18:50** | 40 | 10.0 % | 10.0 % | -145.60 $ | -147.90 $ | -3.698 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 35 | 11.4 % | 14.3 % | +521040.27 $ | +521039.52 $ | +14886.843 $ |

Cierres: liquidez desaparecida (rug): 62, stop -30 %: 56, TP hecho; resto al stop: 4, cierre a las 24h: 3

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), Claude (+1.73 $, momentum), edge (+1.64 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts), SPACEX GIFT (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 64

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
| Confluencia anti-scam v2 · plan | 100 | 3.0 % | -285.05 $ | -291.99 $ | -2.920 $ |
| Confluencia (3+ top) · plan | 125 | 3.2 % | -360.21 $ | -368.89 $ | -2.951 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Jeff___86 (+18 %), crypto1000x (+2 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.58 $ · 2 % · 43 | -3.17 $ · 0 % · 14 | -2.57 $ · 0 % · 5 | -5.12 $ · 0 % · 4 | – |
| todo a +20 %, stop −30 % | -1.60 $ · 58 % · 43 | -0.77 $ · 71 % · 14 | +0.11 $ · 80 % · 5 | -5.12 $ · 0 % · 4 | – |
| todo a +30 %, stop −20 % | -2.09 $ · 44 % · 43 | -1.01 $ · 57 % · 14 | -0.66 $ · 60 % · 5 | -5.12 $ · 0 % · 4 | – |
| todo a +50 %, stop −30 % | -2.44 $ · 35 % · 43 | -1.29 $ · 50 % · 14 | -0.18 $ · 60 % · 5 | -5.12 $ · 0 % · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.31 $ · 30 % · 43 | -1.60 $ · 43 % · 14 | -0.74 $ · 40 % · 5 | -5.12 $ · 0 % · 4 | – |
| salir a los 30 min (stop −30 %) | -5.03 $ · 0 % · 43 | -4.87 $ · 0 % · 14 | -4.47 $ · 0 % · 5 | -5.12 $ · 0 % · 4 | – |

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
