# Prueba en papel del radar

Actualizado: 2026-12-18 03:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **131** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 131 | 10.7 % | 9.9 % | +520711.21 $ | +520706.33 $ | +3974.857 $ |
| Alertas de explosión | 93 | 9.7 % | 8.6 % | +520831.60 $ | +520828.52 $ | +5600.307 $ |
| Momentum | 33 | 9.1 % | 15.2 % | -115.63 $ | -117.42 $ | -3.558 $ |
| Smart money | 5 | 40.0 % | 0.0 % | -4.77 $ | -4.77 $ | -0.954 $ |
| Filtro ENTRAR YA | 17 | 11.8 % | 11.8 % | -51.88 $ | -53.19 $ | -3.129 $ |
| Sin filtro ENTRAR YA | 114 | 10.5 % | 9.6 % | +520763.09 $ | +520759.52 $ | +4568.066 $ |
| Anti-scam (todas) | 90 | 12.2 % | 12.2 % | -279.44 $ | -284.19 $ | -3.158 $ |
| **Anti-scam desde 17/12 17:00** | 74 | 12.2 % | 13.5 % | -243.94 $ | -247.83 $ | -3.349 $ |
| Rechazadas por anti-scam | 41 | 7.3 % | 4.9 % | +520990.65 $ | +520990.52 $ | +12707.086 $ |
| **Anti-scam v2 desde 17/12 18:50** | 43 | 11.6 % | 11.6 % | -154.54 $ | -157.05 $ | -3.652 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 36 | 11.1 % | 13.9 % | +521038.54 $ | +521037.79 $ | +14473.272 $ |

Cierres: liquidez desaparecida (rug): 63, stop -30 %: 58, cierre a las 24h: 5, TP hecho; resto al stop: 5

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
| Confluencia anti-scam v2 · plan | 106 | 3.8 % | -294.12 $ | -301.72 $ | -2.846 $ |
| Confluencia (3+ top) · plan | 133 | 3.8 % | -379.09 $ | -388.50 $ | -2.921 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Jeff___86 (+18 %), crypto1000x (+2 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.51 $ · 4 % · 54 | -2.96 $ · 5 % · 20 | -2.99 $ · 0 % · 6 | -5.12 $ · 0 % · 4 | – |
| todo a +20 %, stop −30 % | -1.62 $ · 57 % · 54 | -0.76 $ · 70 % · 20 | -0.75 $ · 67 % · 6 | -5.12 $ · 0 % · 4 | – |
| todo a +30 %, stop −20 % | -2.05 $ · 44 % · 54 | -0.81 $ · 60 % · 20 | -1.40 $ · 50 % · 6 | -5.12 $ · 0 % · 4 | – |
| todo a +50 %, stop −30 % | -2.40 $ · 33 % · 54 | -1.22 $ · 45 % · 20 | -1.00 $ · 50 % · 6 | -5.12 $ · 0 % · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.32 $ · 31 % · 54 | -1.52 $ · 45 % · 20 | -1.46 $ · 33 % · 6 | -5.12 $ · 0 % · 4 | – |
| salir a los 30 min (stop −30 %) | -4.75 $ · 0 % · 54 | -4.15 $ · 0 % · 20 | -4.57 $ · 0 % · 6 | -5.12 $ · 0 % · 4 | – |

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
