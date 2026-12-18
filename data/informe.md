# Prueba en papel del radar

Actualizado: 2026-12-18 07:17 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **161** · abiertas: **26**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 161 | 9.9 % | 10.6 % | +520601.17 $ | +520595.31 $ | +3233.511 $ |
| Alertas de explosión | 112 | 8.9 % | 9.8 % | +520760.34 $ | +520756.67 $ | +4649.613 $ |
| Momentum | 43 | 9.3 % | 14.0 % | -151.79 $ | -153.99 $ | -3.581 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 22 | 13.6 % | 13.6 % | -63.97 $ | -65.77 $ | -2.990 $ |
| Sin filtro ENTRAR YA | 139 | 9.4 % | 10.1 % | +520665.15 $ | +520661.08 $ | +3745.763 $ |
| Anti-scam (todas) | 113 | 11.5 % | 11.5 % | -363.88 $ | -369.62 $ | -3.271 $ |
| **Anti-scam desde 17/12 17:00** | 97 | 11.3 % | 12.4 % | -328.38 $ | -333.26 $ | -3.436 $ |
| Rechazadas por anti-scam | 48 | 6.2 % | 8.3 % | +520965.05 $ | +520964.93 $ | +10853.436 $ |
| **Anti-scam v2 desde 17/12 18:50** | 56 | 10.7 % | 10.7 % | -197.20 $ | -200.46 $ | -3.580 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 53 | 9.4 % | 15.1 % | +520971.17 $ | +520970.17 $ | +9829.626 $ |

Cierres: liquidez desaparecida (rug): 80, stop -30 %: 69, TP hecho; resto al stop: 7, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts), Claude (+1.73 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 74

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
| Confluencia anti-scam v2 · plan | 146 | 4.1 % | -398.27 $ | -408.74 $ | -2.800 $ |
| Confluencia (3+ top) · plan | 177 | 4.0 % | -494.13 $ | -506.58 $ | -2.862 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.63 $ · 4 % · 75 | -3.51 $ · 3 % · 33 | -4.05 $ · 0 % · 12 | -5.12 $ · 0 % · 4 | – |
| todo a +20 %, stop −30 % | -1.60 $ · 59 % · 75 | -1.25 $ · 64 % · 33 | -1.97 $ · 50 % · 12 | -5.12 $ · 0 % · 4 | – |
| todo a +30 %, stop −20 % | -1.90 $ · 47 % · 75 | -1.32 $ · 52 % · 33 | -2.10 $ · 33 % · 12 | -5.12 $ · 0 % · 4 | – |
| todo a +50 %, stop −30 % | -2.51 $ · 33 % · 75 | -1.88 $ · 39 % · 33 | -2.45 $ · 33 % · 12 | -5.12 $ · 0 % · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.32 $ · 29 % · 75 | -2.08 $ · 33 % · 33 | -2.77 $ · 17 % · 12 | -5.12 $ · 0 % · 4 | – |
| salir a los 30 min (stop −30 %) | -4.78 $ · 0 % · 75 | -4.52 $ · 0 % · 33 | -4.84 $ · 0 % · 12 | -5.12 $ · 0 % · 4 | – |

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
