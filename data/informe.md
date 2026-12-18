# Prueba en papel del radar

Actualizado: 2026-12-18 05:33 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **144** · abiertas: **30**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 144 | 10.4 % | 10.4 % | +520669.83 $ | +520664.35 $ | +3615.725 $ |
| Alertas de explosión | 100 | 9.0 % | 9.0 % | +520805.87 $ | +520802.59 $ | +5208.026 $ |
| Momentum | 38 | 10.5 % | 15.8 % | -128.67 $ | -130.87 $ | -3.444 $ |
| Smart money | 6 | 33.3 % | 0.0 % | -7.37 $ | -7.37 $ | -1.229 $ |
| Filtro ENTRAR YA | 18 | 11.1 % | 11.1 % | -54.16 $ | -55.58 $ | -3.088 $ |
| Sin filtro ENTRAR YA | 126 | 10.3 % | 10.3 % | +520723.99 $ | +520719.92 $ | +4132.698 $ |
| Anti-scam (todas) | 100 | 12.0 % | 12.0 % | -310.55 $ | -315.90 $ | -3.159 $ |
| **Anti-scam desde 17/12 17:00** | 84 | 11.9 % | 13.1 % | -275.05 $ | -279.54 $ | -3.328 $ |
| Rechazadas por anti-scam | 44 | 6.8 % | 6.8 % | +520980.37 $ | +520980.25 $ | +11840.460 $ |
| **Anti-scam v2 desde 17/12 18:50** | 49 | 10.2 % | 10.2 % | -174.47 $ | -177.34 $ | -3.619 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 43 | 11.6 % | 16.3 % | +521017.09 $ | +521016.09 $ | +12116.653 $ |

Cierres: liquidez desaparecida (rug): 69, stop -30 %: 64, TP hecho; resto al stop: 6, cierre a las 24h: 5

**Mejores:** GEN (+521180.24 $, new_alerts), e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), Claude (+1.73 $, momentum), edge (+1.64 $, new_alerts)

**Peores:** ASSTRA (-5.25 $, momentum), TRUMP EPSTEIN (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), CHRISTMASS (-5.21 $, new_alerts), SPACEX GIFT (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 70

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
| Confluencia anti-scam v2 · plan | 131 | 4.6 % | -352.05 $ | -361.54 $ | -2.760 $ |
| Confluencia (3+ top) · plan | 161 | 4.3 % | -444.56 $ | -455.94 $ | -2.832 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Jeff___86 (+18 %), crypto1000x (+2 %)

## Laboratorio de salidas (velas de 1 minuto)

Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. Cada celda: resultado medio por operación de 5 $ · % ganadoras · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día.

Diseño (alertas antes del 19/12)

| Salida | Radar | Radar anti-scam | Momentum | Confluencia | Copia top |
|---|---|---|---|---|---|
| plan actual (−30 %, mitad a 2x) | -3.60 $ · 5 % · 64 | -3.46 $ · 4 % · 26 | -3.69 $ · 0 % · 9 | -5.12 $ · 0 % · 4 | – |
| todo a +20 %, stop −30 % | -1.54 $ · 59 % · 64 | -1.09 $ · 65 % · 26 | -0.92 $ · 67 % · 9 | -5.12 $ · 0 % · 4 | – |
| todo a +30 %, stop −20 % | -1.84 $ · 47 % · 64 | -1.03 $ · 54 % · 26 | -1.10 $ · 44 % · 9 | -5.12 $ · 0 % · 4 | – |
| todo a +50 %, stop −30 % | -2.51 $ · 33 % · 64 | -1.84 $ · 38 % · 26 | -1.57 $ · 44 % · 9 | -5.12 $ · 0 % · 4 | – |
| mitad a +30 %, resto a 2x o a 0 % | -2.30 $ · 30 % · 64 | -1.99 $ · 35 % · 26 | -1.99 $ · 22 % · 9 | -5.12 $ · 0 % · 4 | – |
| salir a los 30 min (stop −30 %) | -4.73 $ · 0 % · 64 | -4.37 $ · 0 % · 26 | -4.75 $ · 0 % · 9 | -5.12 $ · 0 % · 4 | – |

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
