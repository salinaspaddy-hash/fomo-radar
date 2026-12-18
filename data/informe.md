# Prueba en papel del radar

Actualizado: 2026-12-18 07:02 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **159** · abiertas: **26**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 159 | 10.1 % | 10.7 % | +520611.38 $ | +520605.51 $ | +3274.248 $ |
| Alertas de explosión | 111 | 9.0 % | 9.9 % | +520765.44 $ | +520761.77 $ | +4691.547 $ |
| Momentum | 42 | 9.5 % | 14.3 % | -146.69 $ | -148.89 $ | -3.545 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 22 | 13.6 % | 13.6 % | -63.97 $ | -65.77 $ | -2.990 $ |
| Sin filtro ENTRAR YA | 137 | 9.5 % | 10.2 % | +520675.35 $ | +520671.28 $ | +3800.520 $ |
| Anti-scam (todas) | 112 | 11.6 % | 11.6 % | -358.78 $ | -364.52 $ | -3.255 $ |
| **Anti-scam desde 17/12 17:00** | 96 | 11.5 % | 12.5 % | -323.28 $ | -328.15 $ | -3.418 $ |
| Rechazadas por anti-scam | 47 | 6.4 % | 8.5 % | +520970.15 $ | +520970.03 $ | +11084.469 $ |
| **Anti-scam v2 desde 17/12 18:50** | 55 | 10.9 % | 10.9 % | -192.10 $ | -195.36 $ | -3.552 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 52 | 9.6 % | 15.4 % | +520976.27 $ | +520975.27 $ | +10018.755 $ |

Cierres: liquidez desaparecida (rug): 79, stop -30 %: 68, TP hecho; resto al stop: 7, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts), Claude (+1.73 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 71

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
| Confluencia anti-scam v2 · plan | 145 | 4.1 % | -395.55 $ | -406.02 $ | -2.800 $ |
| Confluencia (3+ top) · plan | 176 | 4.0 % | -491.42 $ | -503.86 $ | -2.863 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.61 $ · 4 % · 74 | -3.51 $ · 3 % · 33 | -4.05 $ · 0 % · 12 | -5.12 $ · 0 % · 4 | – |
| todo a +20 %, stop −30 % | -1.55 $ · 59 % · 74 | -1.25 $ · 64 % · 33 | -1.97 $ · 50 % · 12 | -5.12 $ · 0 % · 4 | – |
| todo a +30 %, stop −20 % | -1.86 $ · 47 % · 74 | -1.32 $ · 52 % · 33 | -2.10 $ · 33 % · 12 | -5.12 $ · 0 % · 4 | – |
| todo a +50 %, stop −30 % | -2.47 $ · 34 % · 74 | -1.88 $ · 39 % · 33 | -2.45 $ · 33 % · 12 | -5.12 $ · 0 % · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.28 $ · 30 % · 74 | -2.08 $ · 33 % · 33 | -2.77 $ · 17 % · 12 | -5.12 $ · 0 % · 4 | – |
| salir a los 30 min (stop −30 %) | -4.78 $ · 0 % · 74 | -4.52 $ · 0 % · 33 | -4.84 $ · 0 % · 12 | -5.12 $ · 0 % · 4 | – |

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
