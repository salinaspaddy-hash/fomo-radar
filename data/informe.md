# Prueba en papel del radar

Actualizado: 2026-12-18 03:04 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **128** · abiertas: **28**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 128 | 9.4 % | 10.2 % | +520714.98 $ | +520710.10 $ | +4068.048 $ |
| Alertas de explosión | 92 | 9.8 % | 8.7 % | +520836.71 $ | +520833.62 $ | +5661.235 $ |
| Momentum | 33 | 9.1 % | 15.2 % | -115.63 $ | -117.42 $ | -3.558 $ |
| Smart money | 3 | 0.0 % | 0.0 % | -6.10 $ | -6.10 $ | -2.034 $ |
| Filtro ENTRAR YA | 17 | 11.8 % | 11.8 % | -51.88 $ | -53.19 $ | -3.129 $ |
| Sin filtro ENTRAR YA | 111 | 9.0 % | 9.9 % | +520766.85 $ | +520763.29 $ | +4691.561 $ |
| Anti-scam (todas) | 88 | 11.4 % | 12.5 % | -275.39 $ | -280.14 $ | -3.183 $ |
| **Anti-scam desde 17/12 17:00** | 73 | 12.3 % | 13.7 % | -238.84 $ | -242.73 $ | -3.325 $ |
| Rechazadas por anti-scam | 40 | 5.0 % | 5.0 % | +520990.37 $ | +520990.24 $ | +13024.756 $ |
| **Anti-scam v2 desde 17/12 18:50** | 42 | 11.9 % | 11.9 % | -149.44 $ | -151.95 $ | -3.618 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 36 | 11.1 % | 13.9 % | +521038.54 $ | +521037.79 $ | +14473.272 $ |

Cierres: liquidez desaparecida (rug): 62, stop -30 %: 58, TP hecho; resto al stop: 5, cierre a las 24h: 3

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), Claude (+1.73 $, momentum), edge (+1.64 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts), SPACEX GIFT (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 63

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
| Confluencia anti-scam v2 · plan | 103 | 2.9 % | -292.92 $ | -300.15 $ | -2.914 $ |
| Confluencia (3+ top) · plan | 130 | 3.1 % | -377.89 $ | -386.93 $ | -2.976 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Jeff___86 (+18 %), crypto1000x (+2 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.69 $ · 2 % · 50 | -3.41 $ · 0 % · 16 | -2.99 $ · 0 % · 6 | -5.12 $ · 0 % · 4 | – |
| todo a +20 %, stop −30 % | -1.75 $ · 56 % · 50 | -0.95 $ · 69 % · 16 | -0.75 $ · 67 % · 6 | -5.12 $ · 0 % · 4 | – |
| todo a +30 %, stop −20 % | -2.26 $ · 42 % · 50 | -1.13 $ · 56 % · 16 | -1.40 $ · 50 % · 6 | -5.12 $ · 0 % · 4 | – |
| todo a +50 %, stop −30 % | -2.53 $ · 34 % · 50 | -1.31 $ · 50 % · 16 | -1.00 $ · 50 % · 6 | -5.12 $ · 0 % · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.48 $ · 28 % · 50 | -1.84 $ · 38 % · 16 | -1.46 $ · 33 % · 6 | -5.12 $ · 0 % · 4 | – |
| salir a los 30 min (stop −30 %) | -5.04 $ · 0 % · 50 | -4.90 $ · 0 % · 16 | -4.57 $ · 0 % · 6 | -5.12 $ · 0 % · 4 | – |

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
