# fomo-radar · prueba en papel (16/12/2026 → 16/01/2027)

Radar de memecoins de Solana que **solo lee datos públicos**. Nunca opera, no usa claves ni API keys.

Durante 30 días, GitHub Actions lo ejecuta cada ~15 minutos. Cada alerta se apunta como si hubieras metido 5 $ y se simula el plan de lotería: stop −30 %, vender la mitad a 2x y cerrar el resto a las 24 h. Las comisiones se aplican en dos escenarios, optimista y pesimista.

## Dónde mirar
- **`data/informe.md`**: el resumen (ganadoras, % que llega a 2x y resultado total por tipo de alerta).
- `data/trials.csv`: todas las operaciones en papel, una por fila.
- `data/log.txt`: lo que pasó en cada ciclo.

## Copia de traders (desde 17/12/2026)
`copia.py` lee la API pública de copy.top (sin clave) y registra dos estrategias más en papel:
- **copia_top**: compras de los traders del top semanal de Fomo (Solana, juego limpio). Se siguen hasta 6 perfiles por ciclo, primero los que tienen el backtest de copy.top positivo (copiar con 60 s de retraso durante 7 días). Se evalúan con el plan y con salida **espejo** (vender cuando el trader vende).
- **confluencia**: monedas que 3 o más traders top han comprado a la vez.
Salen en una tabla aparte del informe, sin mezclarse con las alertas del radar.

## Ficheros
- `radar.py`: el radar de Fomo Desk. Ahora guarda su estado en `data/state.json` y usa la hora de Madrid.
- `ciclo.py`: lanza el radar, registra las alertas, simula las operaciones y escribe el informe.
- `config.json`: tamaño, plan y comisiones de la simulación. **No se toca durante la prueba.**
- `copia.py`: lectura de copy.top (ranking semanal, perfiles, confluencias).
- `riesgo.py` + `limites.json`: el muro de riesgo para cuando haya dinero real. Responde SÍ o NO antes de cada entrada.
- `wallets.json`: las wallets de smart money que sigue el radar.

## Cómo se decide el 16/01
Solo se pasa a dinero real si el escenario **pesimista** sale positivo con al menos 50 operaciones cerradas. Si no, se apaga.

## Limitaciones
- Los precios se miran cada ~15 min, así que un stop real puede salir peor que en la simulación.
- GitHub puede retrasar los cron unos minutos cuando hay mucha carga.
- No comprueba en X si la cuenta oficial publica el CA; el filtro "ENTRAR YA" es la versión automática de loop_entrar.py.

No es consejo financiero.
