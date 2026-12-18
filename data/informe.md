# Prueba en papel del radar

Actualizado: 2026-12-18 14:03 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **207** · abiertas: **23**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 207 | 10.1 % | 11.1 % | +520441.55 $ | +520434.87 $ | +2514.178 $ |
| Alertas de explosión | 144 | 9.7 % | 11.1 % | +520644.21 $ | +520640.03 $ | +3615.556 $ |
| Momentum | 57 | 8.8 % | 12.3 % | -195.29 $ | -197.79 $ | -3.470 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 23 | 13.0 % | 13.0 % | -65.73 $ | -67.53 $ | -2.936 $ |
| Sin filtro ENTRAR YA | 184 | 9.8 % | 10.9 % | +520507.28 $ | +520502.40 $ | +2828.817 $ |
| Anti-scam (todas) | 138 | 12.3 % | 12.3 % | -432.55 $ | -438.95 $ | -3.181 $ |
| **Anti-scam desde 17/12 17:00** | 120 | 10.8 % | 11.7 % | -410.23 $ | -415.76 $ | -3.465 $ |
| Rechazadas por anti-scam | 69 | 5.8 % | 8.7 % | +520874.10 $ | +520873.81 $ | +7548.896 $ |
| **Anti-scam v2 desde 17/12 18:50** | 68 | 11.8 % | 11.8 % | -233.64 $ | -237.35 $ | -3.490 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 84 | 7.1 % | 11.9 % | +520836.56 $ | +520835.29 $ | +6200.420 $ |

Cierres: liquidez desaparecida (rug): 113, stop -30 %: 79, TP hecho; resto al stop: 8, cierre a las 24h: 7

**Mejores:** GEN (+521180.24 $, new_alerts), CLANKER (+8.74 $, momentum), LAURA (+4.44 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 6 · confluencia 101

| Estrategia | N | Ganadoras (pes.) | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|
| Copia top semanal · plan | 0 | – | – | – | – |
| Copia top semanal · espejo | 1 | 0.0 % | -0.61 $ | -0.61 $ | -0.611 $ |
| Copia backtest+ · plan | 0 | – | – | – | – |
| Copia backtest+ · espejo | 0 | – | – | – | – |
| Copia resto del top · espejo | 1 | 0.0 % | -0.61 $ | -0.61 $ | -0.611 $ |
| Copia con 2+ traders vigilados · plan | 0 | – | – | – | – |
| Copia anti-scam v2 · plan | 0 | – | – | – | – |
| Copia anti-scam v2 · espejo | 1 | 0.0 % | -0.61 $ | -0.61 $ | -0.611 $ |
| Confluencia anti-scam v2 · plan | 193 | 3.6 % | -528.30 $ | -542.37 $ | -2.810 $ |
| Confluencia (3+ top) · plan | 230 | 3.5 % | -636.85 $ | -653.30 $ | -2.840 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.61 $ · 5 % · 111 | -3.23 $ · 6 % · 52 | -3.41 $ · 5 % · 22 | -5.13 $ · 0 % · 6 | – |
| todo a +20 %, stop −30 % | -1.36 $ · 63 % · 111 | -1.04 $ · 67 % · 52 | -0.88 $ · 68 % · 22 | -5.13 $ · 0 % · 6 | – |
| todo a +30 %, stop −20 % | -1.66 $ · 50 % · 111 | -1.24 $ · 54 % · 52 | -1.30 $ · 50 % · 22 | -5.13 $ · 0 % · 6 | – |
| todo a +50 %, stop −30 % | -2.29 $ · 36 % · 111 | -1.76 $ · 40 % · 52 | -2.20 $ · 36 % · 22 | -5.13 $ · 0 % · 6 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.20 $ · 30 % · 111 | -1.77 $ · 38 % · 52 | -1.83 $ · 32 % · 22 | -5.13 $ · 0 % · 6 | – |
| salir a los 30 min (stop −30 %) | -4.67 $ · 3 % · 111 | -4.27 $ · 6 % · 52 | -4.52 $ · 5 % · 22 | -5.13 $ · 0 % · 6 | – |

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
