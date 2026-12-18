# Prueba en papel del radar

Actualizado: 2026-12-18 06:47 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **154** · abiertas: **29**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 154 | 10.4 % | 10.4 % | +520631.80 $ | +520625.93 $ | +3380.688 $ |
| Alertas de explosión | 108 | 9.3 % | 9.3 % | +520775.66 $ | +520771.99 $ | +4821.963 $ |
| Momentum | 40 | 10.0 % | 15.0 % | -136.49 $ | -138.69 $ | -3.467 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 22 | 13.6 % | 13.6 % | -63.97 $ | -65.77 $ | -2.990 $ |
| Sin filtro ENTRAR YA | 132 | 9.8 % | 9.8 % | +520695.77 $ | +520691.71 $ | +3944.634 $ |
| Anti-scam (todas) | 109 | 11.9 % | 11.9 % | -343.48 $ | -349.22 $ | -3.204 $ |
| **Anti-scam desde 17/12 17:00** | 93 | 11.8 % | 12.9 % | -307.98 $ | -312.85 $ | -3.364 $ |
| Rechazadas por anti-scam | 45 | 6.7 % | 6.7 % | +520975.27 $ | +520975.15 $ | +11577.226 $ |
| **Anti-scam v2 desde 17/12 18:50** | 55 | 10.9 % | 10.9 % | -192.10 $ | -195.36 $ | -3.552 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 47 | 10.6 % | 14.9 % | +520996.69 $ | +520995.69 $ | +11085.015 $ |

Cierres: liquidez desaparecida (rug): 74, stop -30 %: 68, TP hecho; resto al stop: 7, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts), Claude (+1.73 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 69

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
| Confluencia anti-scam v2 · plan | 143 | 4.2 % | -389.00 $ | -399.29 $ | -2.792 $ |
| Confluencia (3+ top) · plan | 174 | 4.0 % | -484.86 $ | -497.13 $ | -2.857 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.57 $ · 4 % · 69 | -3.36 $ · 3 % · 30 | -3.84 $ · 0 % · 10 | -5.12 $ · 0 % · 4 | – |
| todo a +20 %, stop −30 % | -1.54 $ · 59 % · 69 | -1.05 $ · 67 % · 30 | -1.34 $ · 60 % · 10 | -5.12 $ · 0 % · 4 | – |
| todo a +30 %, stop −20 % | -1.80 $ · 48 % · 69 | -0.95 $ · 57 % · 30 | -1.50 $ · 40 % · 10 | -5.12 $ · 0 % · 4 | – |
| todo a +50 %, stop −30 % | -2.39 $ · 35 % · 69 | -1.55 $ · 43 % · 30 | -1.92 $ · 40 % · 10 | -5.12 $ · 0 % · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.23 $ · 30 % · 69 | -1.78 $ · 37 % · 30 | -2.30 $ · 20 % · 10 | -5.12 $ · 0 % · 4 | – |
| salir a los 30 min (stop −30 %) | -4.75 $ · 0 % · 69 | -4.47 $ · 0 % · 30 | -4.78 $ · 0 % · 10 | -5.12 $ · 0 % · 4 | – |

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
