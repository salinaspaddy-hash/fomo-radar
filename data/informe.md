# Prueba en papel del radar

Actualizado: 2026-12-18 01:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **109** · abiertas: **25**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 109 | 9.2 % | 10.1 % | +520784.44 $ | +520780.43 $ | +4777.802 $ |
| Alertas de explosión | 80 | 8.8 % | 7.5 % | +520877.88 $ | +520875.35 $ | +6510.942 $ |
| Momentum | 26 | 11.5 % | 19.2 % | -87.34 $ | -88.82 $ | -3.416 $ |
| Smart money | 3 | 0.0 % | 0.0 % | -6.10 $ | -6.10 $ | -2.034 $ |
| Filtro ENTRAR YA | 12 | 16.7 % | 16.7 % | -28.31 $ | -29.29 $ | -2.441 $ |
| Sin filtro ENTRAR YA | 97 | 8.2 % | 9.3 % | +520812.75 $ | +520809.71 $ | +5369.172 $ |
| Anti-scam (todas) | 74 | 12.2 % | 13.5 % | -222.33 $ | -226.22 $ | -3.057 $ |
| **Anti-scam desde 17/12 17:00** | 59 | 13.6 % | 15.3 % | -185.79 $ | -188.80 $ | -3.200 $ |
| Rechazadas por anti-scam | 35 | 2.9 % | 2.9 % | +521006.77 $ | +521006.64 $ | +14885.904 $ |
| **Anti-scam v2 desde 17/12 18:50** | 33 | 12.1 % | 12.1 % | -120.85 $ | -122.64 $ | -3.716 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 26 | 11.5 % | 15.4 % | +521079.42 $ | +521078.80 $ | +20041.492 $ |

Cierres: liquidez desaparecida (rug): 54, stop -30 %: 48, TP hecho; resto al stop: 4, cierre a las 24h: 3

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
| Confluencia anti-scam v2 · plan | 88 | 3.4 % | -250.76 $ | -257.00 $ | -2.920 $ |
| Confluencia (3+ top) · plan | 105 | 2.9 % | -303.51 $ | -310.96 $ | -2.962 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Jeff___86 (+18 %), crypto1000x (+2 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.05 $ · 7 % · 14 | -0.36 $ · 0 % · 2 | -0.42 $ · 0 % · 1 | – | – |
| todo a +20 %, stop −30 % | -1.17 $ · 64 % · 14 | +0.59 $ · 100 % · 2 | +0.53 $ · 100 % · 1 | – | – |
| todo a +30 %, stop −20 % | -1.72 $ · 50 % · 14 | +1.07 $ · 100 % · 2 | +1.00 $ · 100 % · 1 | – | – |
| todo a +50 %, stop −30 % | -1.79 $ · 43 % · 14 | +2.03 $ · 100 % · 2 | +1.95 $ · 100 % · 1 | – | – |
| mitad a +30 %, resto a 2x o a 0 % | -1.80 $ · 36 % · 14 | +1.47 $ · 100 % · 2 | +2.62 $ · 100 % · 1 | – | – |
| salir a los 30 min (stop −30 %) | -5.10 $ · 0 % · 14 | -5.13 $ · 0 % · 2 | -5.16 $ · 0 % · 1 | – | – |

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
