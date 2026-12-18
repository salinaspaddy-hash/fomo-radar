#!/usr/bin/env python3
"""Laboratorio de salidas (desde 18/12/2026). Re-simula cada operacion en papel con velas de 1 minuto
(GeckoTerminal, gratis) y varias reglas de salida, con la MISMA entrada. No cambia la prueba principal.

Relleno realista:
  - stop: si la vela ABRE por debajo del stop (hueco), se sale al precio de apertura; si solo lo toca,
    al stop con un 3 % de deslizamiento. Si en la misma vela se tocan stop y objetivo, cuenta el stop.
  - objetivo: al nivel con un 2 % de deslizamiento.
  - pool vaciado (rug): las velas posteriores al cierre por liquidez no cuentan; lo que quede abierto vale 0.
Las reglas se eligieron el 18/12 mirando el primer dia; por eso el informe separa "diseno" (alertas
antes del 19/12) y "validacion" (desde el 19/12): solo la validacion dice si una salida funciona de verdad.
"""
import json, os, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "data", "velas")
VALIDACION_DESDE = 1797634800  # 19/12/2026 00:00 Madrid
SLIP_STOP, SLIP_TP = 0.03, 0.02
H24 = 24 * 3600

# nombre: (stop, [(subida, fraccion)], stop tras primer objetivo, salida por tiempo en s)
REGLAS = {
    "plan actual (−30 %, mitad a 2x)": (-0.30, [(1.00, 0.5)], -0.30, H24),
    "todo a +20 %, stop −30 %":        (-0.30, [(0.20, 1.0)], None, H24),
    "todo a +30 %, stop −20 %":        (-0.20, [(0.30, 1.0)], None, H24),
    "todo a +50 %, stop −30 %":        (-0.30, [(0.50, 1.0)], None, H24),
    "mitad a +30 %, resto a 2x o a 0 %": (-0.30, [(0.30, 0.5), (1.00, 0.5)], 0.0, H24),
    "salir a los 30 min (stop −30 %)":  (-0.30, [], None, 1800),
    # desde 18/12: salida de la guia aidesk.trade (mitad a 2x, resto con trailing del 40 % desde el maximo)
    "mitad a 2x, resto trailing 40 %":   (-0.30, [(1.00, 0.5)], None, H24, 0.40),
}
VERSION = 2   # 18/12: filtro de velas basura (corrige Kuminga)
RAPIDA = "todo a +20 %, stop −30 %"


def _get(url):
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "fomo-radar-paper/1.0"})
            return json.load(urllib.request.urlopen(req, timeout=25))
        except Exception as e:
            if "404" in str(e):
                return None
            time.sleep(15 if "429" in str(e) else 3)
    return None


def velas(pair, desde, hasta, mint=None):
    """Velas de 1 min [t, o, h, l, c, v] entre desde y hasta (cache en data/velas)."""
    os.makedirs(CACHE, exist_ok=True)
    f = os.path.join(CACHE, pair + "_" + (mint or "base")[:8] + ".json")
    if os.path.exists(f):
        return json.load(open(f))
    out, antes = {}, int(hasta) + 60
    for _ in range(3):
        j = _get("https://api.geckoterminal.com/api/v2/networks/solana/pools/%s/ohlcv/minute?aggregate=1&limit=1000&currency=usd&token=%s&before_timestamp=%d" % (pair, mint or "base", antes))
        lst = (((j or {}).get("data") or {}).get("attributes") or {}).get("ohlcv_list") or []
        for v in lst:
            out[int(v[0])] = v
        time.sleep(2.2)  # GeckoTerminal gratis: 30 llamadas/minuto
        if not lst or min(int(v[0]) for v in lst) <= desde:
            break
        antes = min(int(v[0]) for v in lst)
    res = [out[k] for k in sorted(out) if desde - 60 <= k <= hasta]
    json.dump(res, open(f, "w"))
    return res


def coherente(tr, vs):
    """La vela mas cercana a la entrada debe estar a menos de x1,5 de nuestro precio de entrada."""
    e, t0 = tr["precio_entrada"], tr["ts_entrada"]
    cerca = min(vs, key=lambda v: abs(v[0] - t0))
    if abs(cerca[0] - t0) > 20 * 60:
        return False
    r = cerca[4] / e if e else 0
    return 1 / 1.5 <= r <= 1.5


def simular(tr, vs, regla, comision, extra_pct, size):
    stop, objetivos, stop2, limite = regla[:4]
    trail = regla[4] if len(regla) > 4 else None
    pico = None
    e = tr["precio_entrada"]
    t0 = tr["ts_entrada"]
    viva, ventas, nivel_stop, pend = 1.0, [], e * (1 + stop), list(objetivos)
    fin = t0 + limite
    rug_ts = tr.get("ts_cierre") if (tr.get("motivo_cierre") or "").startswith("liquidez") else None
    ultimo = e
    ref, saltos = e, 0
    for i, (t, o, h, l, c, _v) in enumerate(vs):
        if t < t0 - 30:
            continue
        if rug_ts and t >= rug_ts - 15 * 60:
            break
        if t > fin:
            break
        # vela basura (p. ej. al vaciar el pool): salto > x20 de golpe que la vela siguiente no confirma
        if h > ref * 20:
            sig = vs[i + 1] if i + 1 < len(vs) else None
            if not sig or sig[4] < ref * 20:
                continue
        ref = c
        ultimo = c
        if pico is not None:
            nivel_stop = max(nivel_stop, pico * (1 - trail))
        if o <= nivel_stop:
            ventas.append((viva, o)); viva = 0; break
        if l <= nivel_stop:
            ventas.append((viva, nivel_stop * (1 - SLIP_STOP))); viva = 0; break
        while pend and h >= e * (1 + pend[0][0]) and viva > 0:
            sub, frac = pend.pop(0)
            q = min(frac, viva)
            ventas.append((q, e * (1 + sub) * (1 - SLIP_TP)))
            viva -= q
            if stop2 is not None:
                nivel_stop = max(nivel_stop, e * (1 + stop2))
        if trail is not None and pend != list(objetivos):
            # el maximo de esta vela solo sube el stop desde la siguiente (no sabemos si el minimo fue antes)
            pico = h if pico is None else max(pico, h)
        if viva <= 1e-9:
            break
    if viva > 1e-9:
        ventas.append((viva, 0.0 if rug_ts else ultimo))
    brutos = [size * q * p / e for q, p in ventas if p > 0]
    bruto = sum(brutos)
    com = comision(size) + sum(comision(b) for b in brutos)
    opt = bruto - size - com
    pes = opt - (bruto + size) * extra_pct
    return round(opt, 4), round(pes, 4)


def procesar(trials, comision, extra_pumpfun_pct, size, log, max_por_ciclo=20):
    """Re-simula las operaciones con ventana de 24 h completa (o cerradas por rug). Devuelve cuantas."""
    ahora = time.time()
    hechas = 0
    for tr in trials:
        if hechas >= max_por_ciclo:
            break
        falta = tr.get("salidas") and any(r not in tr["salidas"] for r in REGLAS)
        viejo = tr.get("salidas") and tr.get("salidas_v") != VERSION   # recalcular con el filtro de velas basura
        if (tr.get("salidas") is not None and not falta and not viejo) or not tr.get("precio_entrada") or not tr.get("pair") or not tr.get("ts_entrada"):
            continue
        es_rug = (tr.get("motivo_cierre") or "").startswith("liquidez")
        if not es_rug and ahora - tr["ts_entrada"] < H24 + 600:
            continue
        hasta = tr.get("ts_cierre") if es_rug else tr["ts_entrada"] + H24
        try:
            vs = velas(tr["pair"], tr["ts_entrada"], hasta, tr["mint"])
        except Exception as e:
            log("salidas: velas %s: %s" % (tr.get("symbol"), str(e)[:80]))
            continue
        if vs and not coherente(tr, vs):
            vs = []   # la vela de la entrada no cuadra con nuestro precio: mejor no contarla
            tr["salidas_motivo"] = "velas incoherentes con el precio de entrada"
        if not vs:
            tr["salidas"] = {}   # sin velas: no cuenta en el laboratorio
            hechas += 1
            continue
        extra = extra_pumpfun_pct / 100 if tr["mint"].endswith("pump") else 0
        nuevas = {n: simular(tr, vs, r, comision, extra, size) for n, r in REGLAS.items()}
        tr["salidas_v"] = VERSION
        if falta and not viejo:   # reglas antiguas ya calculadas: no tocarlas, solo anadir las nuevas
            nuevas.update(tr["salidas"])
        tr["salidas"] = nuevas
        tr["salidas_velas"] = len(vs)
        hechas += 1
    return hechas


GRUPOS = [("Radar", lambda x: x["categoria"] in ("new_alerts", "momentum", "smart_money_alerts")),
          ("Radar anti-scam", None),
          ("Momentum", lambda x: x["categoria"] == "momentum"),
          ("Confluencia", lambda x: x["categoria"] == "confluencia"),
          ("Copia top", lambda x: x["categoria"] == "copia_top"),
          ("Azar (base)", lambda x: x["categoria"] == "azar"),
          ("20 holders", lambda x: x["categoria"] == "holders20"),
          ("Lanzam. sin filtro", lambda x: x["categoria"] == "lanzamiento_control")]


def informe(trials, antiscam):
    hechas = [x for x in trials if x.get("salidas")]
    if not hechas:
        return ["", "## Laboratorio de salidas (velas de 1 minuto)", "", "Aún sin operaciones con 24 h de velas completas."]
    grupos = [(n, f if f else (lambda x: x["categoria"] in ("new_alerts", "momentum", "smart_money_alerts") and antiscam(x))) for n, f in GRUPOS]
    L = ["", "## Laboratorio de salidas (velas de 1 minuto)", "",
         "Misma entrada, distintas salidas, simuladas minuto a minuto con deslizamiento (stop −3 %, objetivo −2 %) y comisiones de Fomo, escenario pesimista. "
         "Cada celda: resultado medio por operación de 5 $ · % ganadoras (acierto necesario) · t · N. **Solo cuenta la tabla de validación**: las reglas se eligieron mirando el primer día."]
    for titulo, cond in (("Diseño (alertas antes del 19/12)", lambda x: x["ts_alerta"] < VALIDACION_DESDE),
                         ("**Validación (alertas desde el 19/12)**", lambda x: x["ts_alerta"] >= VALIDACION_DESDE)):
        sub = [x for x in hechas if cond(x)]
        L += ["", titulo, "", "| Salida | " + " | ".join(n for n, _ in grupos) + " |", "|---|" + "---|" * len(grupos)]
        for regla in REGLAS:
            celdas = []
            for _, f in grupos:
                g = [x["salidas"][regla][1] for x in sub if f(x) and regla in x["salidas"]]
                if g:
                    n = len(g)
                    m = sum(g) / n
                    sd = (sum((v - m) ** 2 for v in g) / (n - 1)) ** 0.5 if n > 2 else 0
                    t = ("t %+.1f" % (m / (sd / n ** 0.5))) if sd > 0 else "t –"
                    gan = [v for v in g if v > 0]
                    per = [-v for v in g if v <= 0]
                    nec = (" (nec. %d %%)" % round(100 * (sum(per) / len(per)) / (sum(gan) / len(gan) + sum(per) / len(per)))) if gan and per else ""
                    celdas.append("%+.2f $ · %d %%%s · %s · %d" % (m, round(100 * len(gan) / n), nec, t, n))
                else:
                    celdas.append("–")
            L.append("| %s | %s |" % (regla, " | ".join(celdas)))
    return L
