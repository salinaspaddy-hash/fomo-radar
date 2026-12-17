#!/usr/bin/env python3
"""Copia de traders en papel (desde 17/12/2026). Solo lee la API publica de copy.top (sin clave).

Dos estrategias nuevas, registradas como operaciones en papel en data/trials.json:
  - copia_top:    compras en Solana de los traders vigilados (ranking semanal de Fomo).
                  grupo "backtest+": su copia simulada por copy.top (7 dias, 60 s de retraso, 5 $)
                  fue positiva; grupo "top": el resto del top semanal por PnL realizado.
  - confluencia:  monedas que 3 o mas traders top compraron a la vez (alerta de copy.top).

Cada operacion se evalua igual que las del radar (plan: stop -30 %, mitad a 2x, cierre 24 h) y,
ademas, con salida ESPEJO: vender cuando el trader vende (o a las 24 h, o si vacian el pool).
El precio de entrada es el de DexScreener al detectar la compra: hasta ~15 min tarde, como
copiaria una persona que mira las alertas. copy.top da en su backtest la cifra con 60 s de retraso.
"""
import json, os, time, urllib.parse, urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "data", "copia_state.json")
API = "https://copy.top/v1"
UA = {"User-Agent": "fomo-radar-paper/1.0 (read-only paper test)", "Accept": "application/json"}
KEY = os.environ.get("COPYTOP_KEY", "").strip()   # secreto de GitHub; nunca en el repo
if KEY:
    UA["Authorization"] = "Bearer " + KEY
REFRESH_H = 12
WATCH_TOP = 20          # traders del ranking semanal que se evaluan
SEGUIDOS = 6            # perfiles leidos cada ciclo (sin clave: ~6 perfiles/minuto)
PAUSA_PERFIL = 2.2 if KEY else 10.5
MIN_POSICIONES = 10     # para fiarse del backtest
PAUSA = 1.2 if KEY else 3.3   # copy.top: 60 llamadas/min con clave, 20 sin clave
_ultima = [0.0]


def _get(path, pausa=PAUSA, **params):
    espera = pausa - (time.time() - _ultima[0])
    if espera > 0:
        time.sleep(espera)
    q = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    url = API + path + ("?" + q if q else "")
    for i in range(3):
        _ultima[0] = time.time()
        try:
            req = urllib.request.Request(url, headers=UA)
            return json.load(urllib.request.urlopen(req, timeout=40))
        except Exception as e:
            if i == 2:
                raise RuntimeError("copy.top %s: %s" % (path, str(e)[:80]))
            time.sleep(10 if "429" in str(e) else 3)


def _iso(ts):
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def _ts(iso):
    return datetime.strptime(iso[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc).timestamp()


def cargar_estado():
    if os.path.exists(STATE):
        return json.load(open(STATE))
    return {"watch": {}, "watch_ts": 0, "cursor_trades": None, "cursor_alerts": None}


def guardar_estado(st):
    tmp = STATE + ".tmp"
    json.dump(st, open(tmp, "w"), ensure_ascii=False, indent=1)
    os.replace(tmp, STATE)


def refrescar_watchlist(st, log):
    lb = _get("/traders", window="7d", sort="realized", platform="fomo", chain="solana",
              fair_play="clean", limit=WATCH_TOP).get("traders") or []
    watch = {}
    for t in lb:
        h = t["handle"]
        info = {"handle": h, "nombre": t.get("name"), "pnl_7d": t.get("pnl"), "realizado_7d": t.get("realized"),
                "roi_7d": t.get("roi"), "winrate": t.get("winRate"), "hold_min": t.get("holdMin")}
        try:
            bt = _get("/traders/%s/backtest" % urllib.parse.quote(h), window="7d", size_usd=5, delay_s=60)
            info.update({"bt_posiciones": bt.get("positions"), "bt_pnl": bt.get("pnl_usd"), "bt_roi": bt.get("roi"),
                         "bt_winrate": bt.get("win_rate"), "bt_coste_retraso": bt.get("delay_cost_usd")})
        except Exception as e:
            log("copia: backtest %s fallo: %s" % (h, e))
        ok = (info.get("bt_posiciones") or 0) >= MIN_POSICIONES and (info.get("bt_roi") or 0) > 0
        info["grupo"] = "backtest+" if ok else "top"
        watch[h] = info
    st["watch"] = watch
    st["watch_ts"] = time.time()
    st.setdefault("historial_watch", []).append({"ts": time.time(), "backtest+": sorted(h for h, i in watch.items() if i["grupo"] == "backtest+"),
                                                 "top": sorted(h for h, i in watch.items() if i["grupo"] == "top")})
    st["historial_watch"] = st["historial_watch"][-60:]
    log("copia: watchlist %d traders (%d con backtest positivo)" % (len(watch), sum(1 for i in watch.values() if i["grupo"] == "backtest+")))


def _nuevo_trial(t, mint, symbol, categoria, extra, ts_alerta, fecha):
    tr = {
        "id": "%s-%s" % (datetime.fromtimestamp(t).strftime("%m%d%H%M"), mint[:6]),
        "ts_alerta": ts_alerta, "fecha_alerta": fecha(ts_alerta), "ts_detectada": t,
        "categoria": categoria, "categorias": [categoria], "symbol": symbol, "mint": mint, "pair": None,
        "mc_alerta": None, "liq_alerta": None, "score": None, "smart_money": None, "tx5m_alerta": None,
        "flags": [], "lp_locked_pct": None, "entrar_ya": None,
        "estado": "abierta", "precio_entrada": None, "ts_entrada": None,
        "precio_ultimo": None, "ts_ultimo": None, "max_precio": None, "min_precio": None,
        "fraccion_viva": 1.0, "ventas": [], "fallos": 0, "pct_1h": None, "pct_24h": None, "motivo_cierre": None,
        "resultado_opt_usd": None, "resultado_pes_usd": None,
        "espejo_abierta": True, "espejo_vender": False, "espejo_salida": None, "espejo_motivo": None,
        "espejo_opt_usd": None, "espejo_pes_usd": None,
    }
    tr.update(extra)
    return tr


def _procesar(tr, h, watch, recientes, trials, t, fecha):
    """Una operacion del trader h: compra -> nueva copia en papel; venta -> salida espejo. Devuelve 1 si crea copia."""
    if tr.get("chain") != "solana" or h not in watch:
        return 0
    mint = tr["token"]
    previo = recientes.get(("copia_top", mint))
    if tr["side"] == "buy":
        if previo:
            if h not in previo["copiados"]:
                previo["copiados"].append(h)
            return 0
        if (tr.get("usd") or 0) < 20:   # compras simbolicas no cuentan
            return 0
        nt = _nuevo_trial(t, mint, tr.get("symbol"), "copia_top",
                          {"copiados": [h], "trader": h, "grupo_copia": watch[h]["grupo"],
                           "usd_trader": tr.get("usd"), "mc_trader": tr.get("mcap")}, _ts(tr["at"]), fecha)
        trials.append(nt)
        recientes[("copia_top", mint)] = nt
        return 1
    if tr["side"] == "sell" and previo and previo.get("trader") == h and previo.get("espejo_abierta"):
        previo["espejo_vender"] = True
    return 0


def registrar_copias(trials, st, log, fecha):
    """Lee el tape y las alertas de confluencia y crea operaciones en papel. Devuelve n nuevas."""
    t = time.time()
    if not st["watch"] or t - st["watch_ts"] > REFRESH_H * 3600:
        try:
            refrescar_watchlist(st, log)
        except Exception as e:
            log("copia: no se pudo refrescar la watchlist: %s" % e)
    nuevos = 0
    recientes = {(x["categoria"], x["mint"]): x for x in trials if t - x["ts_alerta"] < 24 * 3600}
    watch = st["watch"]
    # 1) compras y ventas de los traders vigilados
    if KEY and watch:
        since = st.get("cursor_trades") or _iso(t - 20 * 60)
        try:
            j = _get("/trades", traders=",".join(list(watch)[:25]), since=since, limit=200)
            st["cursor_trades"] = j.get("cursor") or since
            st["seguidos"] = list(watch)[:25]
            for tr in sorted(j.get("trades") or [], key=lambda x: x["at"]):
                nuevos += _procesar(tr, tr["handle"], watch, recientes, trials, t, fecha)
        except Exception as e:
            log("copia: trades (con clave): %s" % e)
        watch = {}   # ya cubierto: no leer perfiles uno a uno
    # (sin clave) perfil de cada trader: ultimas operaciones con hora y MC
    bt = sorted((i for i in watch.values() if i["grupo"] == "backtest+"), key=lambda i: -(i.get("bt_pnl") or 0))
    resto = sorted((i for i in watch.values() if i["grupo"] == "top"), key=lambda i: -(i.get("realizado_7d") or 0))
    seguidos = [i["handle"] for i in (bt + resto)][:SEGUIDOS]
    if seguidos:
        st["seguidos"] = seguidos
    vistos = st.setdefault("ultimo_visto", {})
    for h in seguidos:
        try:
            j = _get("/traders/%s" % urllib.parse.quote(h), pausa=PAUSA_PERFIL, compact="true")
        except Exception as e:
            log("copia: perfil %s: %s" % (h, e))
            continue
        lt = j.get("latest_trades") or {}
        cols = lt.get("cols") or []
        filas = [dict(zip(cols, r)) for r in lt.get("rows") or []]
        desde = vistos.get(h) or _iso(t - 20 * 60)
        for tr in sorted(filas, key=lambda x: x["at"]):
            if tr["at"] <= desde:
                continue
            nuevos += _procesar(tr, h, watch, recientes, trials, t, fecha)
        if filas:
            vistos[h] = max([desde] + [x["at"] for x in filas])
    # 2) confluencia: >= 3 traders top en la misma moneda
    since = st.get("cursor_alerts") or _iso(t - 15 * 60)
    try:
        j = _get("/alerts", kinds="confluence", min_top_traders=3, since=since, limit=50)
        st["cursor_alerts"] = j.get("cursor") or since
        for ev in j.get("events") or []:
            if ev.get("chain") != "solana" or ev.get("kind") != "confluence":
                continue
            mint = ev["token"]
            if ("confluencia", mint) in recientes:
                continue
            nt = _nuevo_trial(t, mint, ev.get("symbol"), "confluencia",
                              {"copiados": ev.get("buyers") or [], "trader": None, "grupo_copia": None,
                               "top_traders": ev.get("topTraders"), "mc_alerta": ev.get("mcap"),
                               "liq_alerta": ev.get("liquidityUsd"), "espejo_abierta": False}, _ts(ev["at"]), fecha)
            trials.append(nt)
            recientes[("confluencia", mint)] = nt
            nuevos += 1
    except Exception as e:
        log("copia: alerts: %s" % e)
    return nuevos
