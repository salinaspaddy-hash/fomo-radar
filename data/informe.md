# Prueba en papel del radar

Actualizado: 2026-12-18 01:48 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **111** · abiertas: **28**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 111 | 9.9 % | 10.8 % | +520783.28 $ | +520779.17 $ | +4691.704 $ |
| Alertas de explosión | 82 | 9.8 % | 8.5 % | +520876.72 $ | +520874.09 $ | +6352.123 $ |
| Momentum | 26 | 11.5 % | 19.2 % | -87.34 $ | -88.82 $ | -3.416 $ |
| Smart money | 3 | 0.0 % | 0.0 % | -6.10 $ | -6.10 $ | -2.034 $ |
| Filtro ENTRAR YA | 12 | 16.7 % | 16.7 % | -28.31 $ | -29.29 $ | -2.441 $ |
| Sin filtro ENTRAR YA | 99 | 9.1 % | 10.1 % | +520811.60 $ | +520808.46 $ | +5260.691 $ |
| Anti-scam (todas) | 75 | 12.0 % | 13.3 % | -224.12 $ | -228.11 $ | -3.041 $ |
| **Anti-scam desde 17/12 17:00** | 60 | 13.3 % | 15.0 % | -187.57 $ | -190.69 $ | -3.178 $ |
| Rechazadas por anti-scam | 36 | 5.6 % | 5.6 % | +521007.40 $ | +521007.27 $ | +14472.424 $ |
| **Anti-scam v2 desde 17/12 18:50** | 34 | 11.8 % | 11.8 % | -122.64 $ | -124.53 $ | -3.663 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 27 | 14.8 % | 18.5 % | +521080.05 $ | +521079.43 $ | +19299.238 $ |

Cierres: liquidez desaparecida (rug): 55, stop -30 %: 49, TP hecho; resto al stop: 4, cierre a las 24h: 3

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), Claude (+1.73 $, momentum), edge (+1.64 $, new_alerts)

**Peores:** TRUMP EPSTEIN (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), SPACEX GIFT (-5.21 $, new_alerts), SI-02 (-5.21 $, new_alerts), ANONYMOOS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 66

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
| Confluencia anti-scam v2 · plan | 90 | 3.3 % | -257.67 $ | -264.07 $ | -2.934 $ |
| Confluencia (3+ top) · plan | 110 | 2.7 % | -320.29 $ | -328.09 $ | -2.983 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Jeff___86 (+18 %), crypto1000x (+2 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.34 $ · 5 % · 21 | -2.55 $ · 0 % · 5 | -2.44 $ · 0 % · 3 | – | – |
| todo a +20 %, stop −30 % | -1.50 $ · 57 % · 21 | -1.01 $ · 60 % · 5 | -0.21 $ · 67 % · 3 | – | – |
| todo a +30 %, stop −20 % | -2.07 $ · 43 % · 21 | -1.88 $ · 40 % · 5 | -1.81 $ · 33 % · 3 | – | – |
| todo a +50 %, stop −30 % | -2.39 $ · 33 % · 21 | -1.59 $ · 40 % · 5 | -1.65 $ · 33 % · 3 | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.22 $ · 29 % · 21 | -1.81 $ · 40 % · 5 | -1.43 $ · 33 % · 3 | – | – |
| salir a los 30 min (stop −30 %) | -4.95 $ · 0 % · 21 | -4.45 $ · 0 % · 5 | -4.02 $ · 0 % · 3 | – | – |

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
