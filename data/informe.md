# Prueba en papel del radar

Actualizado: 2026-12-18 01:18 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **105** · abiertas: **27**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 105 | 9.5 % | 10.5 % | +520801.70 $ | +520797.80 $ | +4959.979 $ |
| Alertas de explosión | 77 | 9.1 % | 7.8 % | +520890.05 $ | +520887.62 $ | +6764.774 $ |
| Momentum | 25 | 12.0 % | 20.0 % | -82.24 $ | -83.72 $ | -3.349 $ |
| Smart money | 3 | 0.0 % | 0.0 % | -6.10 $ | -6.10 $ | -2.034 $ |
| Filtro ENTRAR YA | 11 | 18.2 % | 18.2 % | -26.35 $ | -27.22 $ | -2.474 $ |
| Sin filtro ENTRAR YA | 94 | 8.5 % | 9.6 % | +520828.05 $ | +520825.01 $ | +5540.692 $ |
| Anti-scam (todas) | 72 | 12.5 % | 13.9 % | -215.27 $ | -219.05 $ | -3.042 $ |
| **Anti-scam desde 17/12 17:00** | 57 | 14.0 % | 15.8 % | -178.72 $ | -181.63 $ | -3.187 $ |
| Rechazadas por anti-scam | 33 | 3.0 % | 3.0 % | +521016.97 $ | +521016.84 $ | +15788.389 $ |
| **Anti-scam v2 desde 17/12 18:50** | 32 | 12.5 % | 12.5 % | -115.75 $ | -117.54 $ | -3.673 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 23 | 13.0 % | 17.4 % | +521091.59 $ | +521091.07 $ | +22656.134 $ |

Cierres: liquidez desaparecida (rug): 51, stop -30 %: 47, TP hecho; resto al stop: 4, cierre a las 24h: 3

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), Claude (+1.73 $, momentum), edge (+1.64 $, new_alerts)

**Peores:** TRUMP EPSTEIN (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), SPACEX GIFT (-5.21 $, new_alerts), SI-02 (-5.21 $, new_alerts), ANONYMOOS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 58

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
| Confluencia anti-scam v2 · plan | 84 | 3.6 % | -240.55 $ | -246.48 $ | -2.934 $ |
| Confluencia (3+ top) · plan | 101 | 3.0 % | -293.30 $ | -300.45 $ | -2.975 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Jeff___86 (+18 %), crypto1000x (+2 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -2.69 $ · 12 % · 8 | – | – | – | – |
| todo a +20 %, stop −30 % | -1.81 $ · 50 % · 8 | – | – | – | – |
| todo a +30 %, stop −20 % | -1.51 $ · 50 % · 8 | – | – | – | – |
| todo a +50 %, stop −30 % | -1.99 $ · 38 % · 8 | – | – | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -1.35 $ · 38 % · 8 | – | – | – | – |
| salir a los 30 min (stop −30 %) | -5.10 $ · 0 % · 8 | – | – | – | – |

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
