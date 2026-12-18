# Prueba en papel del radar

Actualizado: 2026-12-18 07:32 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **164** · abiertas: **26**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 164 | 9.8 % | 10.4 % | +520585.87 $ | +520580.01 $ | +3174.268 $ |
| Alertas de explosión | 115 | 8.7 % | 9.6 % | +520745.04 $ | +520741.37 $ | +4528.186 $ |
| Momentum | 43 | 9.3 % | 14.0 % | -151.79 $ | -153.99 $ | -3.581 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 22 | 13.6 % | 13.6 % | -63.97 $ | -65.77 $ | -2.990 $ |
| Sin filtro ENTRAR YA | 142 | 9.2 % | 9.9 % | +520649.85 $ | +520645.78 $ | +3666.520 $ |
| Anti-scam (todas) | 114 | 11.4 % | 11.4 % | -368.98 $ | -374.72 $ | -3.287 $ |
| **Anti-scam desde 17/12 17:00** | 98 | 11.2 % | 12.2 % | -333.48 $ | -338.36 $ | -3.453 $ |
| Rechazadas por anti-scam | 50 | 6.0 % | 8.0 % | +520954.85 $ | +520954.73 $ | +10419.095 $ |
| **Anti-scam v2 desde 17/12 18:50** | 57 | 10.5 % | 10.5 % | -202.31 $ | -205.56 $ | -3.606 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 55 | 9.1 % | 14.5 % | +520960.97 $ | +520959.97 $ | +9471.999 $ |

Cierres: liquidez desaparecida (rug): 83, stop -30 %: 69, TP hecho; resto al stop: 7, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts), Claude (+1.73 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 4 · confluencia 73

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
| Confluencia anti-scam v2 · plan | 150 | 4.0 % | -411.05 $ | -421.77 $ | -2.812 $ |
| Confluencia (3+ top) · plan | 181 | 3.9 % | -506.91 $ | -519.61 $ | -2.871 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.68 $ · 4 % · 78 | -3.56 $ · 3 % · 34 | -4.05 $ · 0 % · 12 | -5.12 $ · 0 % · 5 | – |
| todo a +20 %, stop −30 % | -1.59 $ · 59 % · 78 | -1.36 $ · 62 % · 34 | -1.97 $ · 50 % · 12 | -5.12 $ · 0 % · 5 | – |
| todo a +30 %, stop −20 % | -1.86 $ · 47 % · 78 | -1.44 $ · 50 % · 34 | -2.10 $ · 33 % · 12 | -5.12 $ · 0 % · 5 | – |
| todo a +50 %, stop −30 % | -2.42 $ · 35 % · 78 | -1.97 $ · 38 % · 34 | -2.45 $ · 33 % · 12 | -5.12 $ · 0 % · 5 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.35 $ · 28 % · 78 | -2.17 $ · 32 % · 34 | -2.77 $ · 17 % · 12 | -5.12 $ · 0 % · 5 | – |
| salir a los 30 min (stop −30 %) | -4.79 $ · 0 % · 78 | -4.54 $ · 0 % · 34 | -4.84 $ · 0 % · 12 | -5.12 $ · 0 % · 5 | – |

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
