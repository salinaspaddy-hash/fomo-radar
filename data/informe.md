# Prueba en papel del radar

Actualizado: 2026-12-18 09:51 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **176** · abiertas: **27**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 176 | 9.1 % | 10.2 % | +520541.48 $ | +520535.40 $ | +2957.588 $ |
| Alertas de explosión | 122 | 8.2 % | 9.8 % | +520721.06 $ | +520717.28 $ | +4268.174 $ |
| Momentum | 48 | 8.3 % | 12.5 % | -172.20 $ | -174.51 $ | -3.636 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 23 | 13.0 % | 13.0 % | -65.73 $ | -67.53 $ | -2.936 $ |
| Sin filtro ENTRAR YA | 153 | 8.5 % | 9.8 % | +520607.21 $ | +520602.93 $ | +3402.634 $ |
| Anti-scam (todas) | 124 | 10.5 % | 10.5 % | -408.19 $ | -414.14 $ | -3.340 $ |
| **Anti-scam desde 17/12 17:00** | 108 | 10.2 % | 11.1 % | -372.69 $ | -377.78 $ | -3.498 $ |
| Rechazadas por anti-scam | 52 | 5.8 % | 9.6 % | +520949.67 $ | +520949.54 $ | +10018.260 $ |
| **Anti-scam v2 desde 17/12 18:50** | 62 | 9.7 % | 9.7 % | -221.12 $ | -224.48 $ | -3.621 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 61 | 8.2 % | 14.8 % | +520937.13 $ | +520936.13 $ | +8539.937 $ |

Cierres: liquidez desaparecida (rug): 91, stop -30 %: 73, TP hecho; resto al stop: 7, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts), Claude (+1.73 $, momentum)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 5 · confluencia 92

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
| Confluencia anti-scam v2 · plan | 172 | 3.5 % | -479.94 $ | -492.34 $ | -2.862 $ |
| Confluencia (3+ top) · plan | 204 | 3.4 % | -577.51 $ | -592.00 $ | -2.902 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.65 $ · 3 % · 86 | -3.55 $ · 2 % · 40 | -3.62 $ · 0 % · 15 | -5.12 $ · 0 % · 5 | – |
| todo a +20 %, stop −30 % | -1.58 $ · 59 % · 86 | -1.34 $ · 62 % · 40 | -1.44 $ · 60 % · 15 | -5.12 $ · 0 % · 5 | – |
| todo a +30 %, stop −20 % | -1.88 $ · 48 % · 86 | -1.52 $ · 50 % · 40 | -1.45 $ · 47 % · 15 | -5.12 $ · 0 % · 5 | – |
| todo a +50 %, stop −30 % | -2.34 $ · 36 % · 86 | -1.90 $ · 40 % · 40 | -1.54 $ · 47 % · 15 | -5.12 $ · 0 % · 5 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.26 $ · 30 % · 86 | -2.08 $ · 35 % · 40 | -1.82 $ · 33 % · 15 | -5.12 $ · 0 % · 5 | – |
| salir a los 30 min (stop −30 %) | -4.82 $ · 0 % · 86 | -4.62 $ · 0 % · 40 | -4.89 $ · 0 % · 15 | -5.12 $ · 0 % · 5 | – |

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
