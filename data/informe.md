# Prueba en papel del radar

Actualizado: 2026-12-18 06:32 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **150** · abiertas: **28**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 150 | 10.7 % | 10.7 % | +520649.82 $ | +520643.95 $ | +3470.960 $ |
| Alertas de explosión | 106 | 9.4 % | 9.4 % | +520785.86 $ | +520782.19 $ | +4913.040 $ |
| Momentum | 38 | 10.5 % | 15.8 % | -128.67 $ | -130.87 $ | -3.444 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 22 | 13.6 % | 13.6 % | -63.97 $ | -65.77 $ | -2.990 $ |
| Sin filtro ENTRAR YA | 128 | 10.2 % | 10.2 % | +520713.79 $ | +520709.72 $ | +4068.045 $ |
| Anti-scam (todas) | 105 | 12.4 % | 12.4 % | -325.46 $ | -331.20 $ | -3.154 $ |
| **Anti-scam desde 17/12 17:00** | 89 | 12.4 % | 13.5 % | -289.96 $ | -294.83 $ | -3.313 $ |
| Rechazadas por anti-scam | 45 | 6.7 % | 6.7 % | +520975.27 $ | +520975.15 $ | +11577.226 $ |
| **Anti-scam v2 desde 17/12 18:50** | 53 | 11.3 % | 11.3 % | -184.28 $ | -187.54 $ | -3.538 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 45 | 11.1 % | 15.6 % | +521006.89 $ | +521005.89 $ | +11577.909 $ |

Cierres: liquidez desaparecida (rug): 71, stop -30 %: 67, TP hecho; resto al stop: 7, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts), Claude (+1.73 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 68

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
| Confluencia anti-scam v2 · plan | 142 | 4.2 % | -386.23 $ | -396.44 $ | -2.792 $ |
| Confluencia (3+ top) · plan | 173 | 4.0 % | -482.10 $ | -494.28 $ | -2.857 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.57 $ · 5 % · 66 | -3.34 $ · 4 % · 27 | -3.69 $ · 0 % · 9 | -5.12 $ · 0 % · 4 | – |
| todo a +20 %, stop −30 % | -1.56 $ · 59 % · 66 | -1.03 $ · 67 % · 27 | -0.92 $ · 67 % · 9 | -5.12 $ · 0 % · 4 | – |
| todo a +30 %, stop −20 % | -1.84 $ · 47 % · 66 | -0.95 $ · 56 % · 27 | -1.10 $ · 44 % · 9 | -5.12 $ · 0 % · 4 | – |
| todo a +50 %, stop −30 % | -2.48 $ · 33 % · 66 | -1.69 $ · 41 % · 27 | -1.57 $ · 44 % · 9 | -5.12 $ · 0 % · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.27 $ · 30 % · 66 | -1.82 $ · 37 % · 27 | -1.99 $ · 22 % · 9 | -5.12 $ · 0 % · 4 | – |
| salir a los 30 min (stop −30 %) | -4.74 $ · 0 % · 66 | -4.39 $ · 0 % · 27 | -4.75 $ · 0 % · 9 | -5.12 $ · 0 % · 4 | – |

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
