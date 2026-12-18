# Prueba en papel del radar

Actualizado: 2026-12-18 12:19 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **195** · abiertas: **20**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 195 | 9.7 % | 10.8 % | +520482.20 $ | +520475.77 $ | +2669.107 $ |
| Alertas de explosión | 135 | 8.9 % | 10.4 % | +520675.47 $ | +520671.35 $ | +3856.825 $ |
| Momentum | 54 | 9.3 % | 13.0 % | -185.90 $ | -188.21 $ | -3.485 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 23 | 13.0 % | 13.0 % | -65.73 $ | -67.53 $ | -2.936 $ |
| Sin filtro ENTRAR YA | 172 | 9.3 % | 10.5 % | +520547.93 $ | +520543.31 $ | +3026.415 $ |
| Anti-scam (todas) | 134 | 11.9 % | 11.9 % | -427.60 $ | -433.80 $ | -3.237 $ |
| **Anti-scam desde 17/12 17:00** | 117 | 11.1 % | 12.0 % | -400.84 $ | -406.17 $ | -3.472 $ |
| Rechazadas por anti-scam | 61 | 4.9 % | 8.2 % | +520909.80 $ | +520909.57 $ | +8539.501 $ |
| **Anti-scam v2 desde 17/12 18:50** | 67 | 11.9 % | 11.9 % | -231.42 $ | -235.03 $ | -3.508 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 74 | 6.8 % | 12.2 % | +520879.42 $ | +520878.32 $ | +7038.896 $ |

Cierres: liquidez desaparecida (rug): 104, stop -30 %: 77, TP hecho; resto al stop: 8, cierre a las 24h: 6

**Mejores:** GEN (+521180.24 $, new_alerts), CLANKER (+8.74 $, momentum), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), AgenX (+1.75 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), DOOMSDAY (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 6 · confluencia 97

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
| Confluencia anti-scam v2 · plan | 184 | 3.3 % | -505.39 $ | -518.69 $ | -2.819 $ |
| Confluencia (3+ top) · plan | 220 | 3.2 % | -612.12 $ | -627.70 $ | -2.853 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 12. Con backtest positivo (copia a 60 s, 7 días): cookervika (+12 %), crypto1000x (+9 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.65 $ · 4 % · 100 | -3.40 $ · 4 % · 48 | -3.40 $ · 5 % · 20 | -5.12 $ · 0 % · 5 | – |
| todo a +20 %, stop −30 % | -1.44 $ · 62 % · 100 | -1.13 $ · 67 % · 48 | -0.92 $ · 70 % · 20 | -5.12 $ · 0 % · 5 | – |
| todo a +30 %, stop −20 % | -1.70 $ · 51 % · 100 | -1.34 $ · 54 % · 48 | -1.11 $ · 55 % · 20 | -5.12 $ · 0 % · 5 | – |
| todo a +50 %, stop −30 % | -2.26 $ · 37 % · 100 | -1.92 $ · 40 % · 48 | -2.07 $ · 40 % · 20 | -5.12 $ · 0 % · 5 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.21 $ · 30 % · 100 | -1.90 $ · 38 % · 48 | -1.67 $ · 35 % · 20 | -5.12 $ · 0 % · 5 | – |
| salir a los 30 min (stop −30 %) | -4.76 $ · 1 % · 100 | -4.50 $ · 2 % · 48 | -4.62 $ · 5 % · 20 | -5.12 $ · 0 % · 5 | – |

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
