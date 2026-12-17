# Prueba en papel del radar

Actualizado: 2026-12-18 00:46 (hora de Madrid) · Periodo: 2026-12-16 → 2027-01-16 · Tamaño simulado: 5 $ por alerta

Plan simulado: stop −30 %, vender 50 % a 2x, resto cerrado a las 24 h (stop −30 % también para el resto).
Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.

Operaciones cerradas: **100** · abiertas: **27**

| Grupo | N | Ganadoras (pes.) | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) |
|---|---|---|---|---|---|---|
| Todas | 100 | 8.0 % | 9.0 % | -367.86 $ | -371.60 $ | -3.716 $ |
| Alertas de explosión | 72 | 6.9 % | 5.6 % | -279.52 $ | -281.77 $ | -3.914 $ |
| Momentum | 25 | 12.0 % | 20.0 % | -82.24 $ | -83.72 $ | -3.349 $ |
| Smart money | 3 | 0.0 % | 0.0 % | -6.10 $ | -6.10 $ | -2.034 $ |
| Filtro ENTRAR YA | 10 | 20.0 % | 20.0 % | -24.13 $ | -24.90 $ | -2.490 $ |
| Sin filtro ENTRAR YA | 90 | 6.7 % | 7.8 % | -343.73 $ | -346.70 $ | -3.852 $ |
| Anti-scam (todas) | 69 | 11.6 % | 13.0 % | -209.69 $ | -213.30 $ | -3.091 $ |
| **Anti-scam desde 17/12 17:00** | 54 | 13.0 % | 14.8 % | -173.14 $ | -175.89 $ | -3.257 $ |
| Rechazadas por anti-scam | 31 | 0.0 % | 0.0 % | -158.17 $ | -158.29 $ | -5.106 $ |
| **Anti-scam v2 desde 17/12 18:50** | 29 | 10.3 % | 10.3 % | -110.18 $ | -111.80 $ | -3.855 $ |
| Rechazadas por v2 (desde 17/12 18:50) | 21 | 9.5 % | 14.3 % | -83.55 $ | -84.07 $ | -4.003 $ |

Cierres: liquidez desaparecida (rug): 48, stop -30 %: 45, TP hecho; resto al stop: 4, cierre a las 24h: 3

**Mejores:** e/opt (+2.39 $, new_alerts), George (+2.26 $, new_alerts), Claude (+1.73 $, momentum), SLEEPCAT (+1.22 $, momentum), XMAS (+1.19 $, new_alerts)

**Peores:** TRUMP EPSTEIN (-5.23 $, new_alerts), Anthropug (-5.22 $, new_alerts), SPACEX GIFT (-5.21 $, new_alerts), SI-02 (-5.21 $, new_alerts), ANONYMOOS (-5.21 $, new_alerts)

Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de "desde 17/12 17:00". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50).

## Copia de traders de Fomo (desde 17/12/2026)

Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).

Abiertas: copia 3 · confluencia 60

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
| Confluencia anti-scam v2 · plan | 78 | 3.8 % | -220.19 $ | -225.61 $ | -2.892 $ |
| Confluencia (3+ top) · plan | 95 | 3.2 % | -272.93 $ | -279.58 $ | -2.943 $ |

Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un -3 % por encima del precio al que compró el trader (1 casos).

Traders vigilados: 16. Con backtest positivo (copia a 60 s, 7 días): Jeff___86 (+18 %), crypto1000x (+2 %)

Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero.
