"""Estrategia "20 holders en el minuto 10" (guia aidesk.trade, dic 2026), en paralelo desde el 18/12/2026.

Cada ciclo:
  1. Apunta los lanzamientos nuevos de Solana que da Jupiter (tokens/v2/recent, ~30 por ciclo).
  2. Los apuntados en ciclos anteriores que ya tienen >= 10 min de vida se miran UNA vez:
     - holderCount >= 20  -> operacion en papel, categoria "holders20"
     - resto              -> 1 al azar por ciclo como grupo de control, categoria "lanzamiento_control"
Como el ciclo es cada ~15 min, la foto se hace entre el minuto ~10 y ~25 (se guarda la edad exacta).
Misma entrada (precio de DexScreener en este ciclo), mismas salidas y comisiones que el resto.
"""
import json
import os
import random
import time
import urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ESTADO = os.path.join(HERE, "data", "holders_state.json")
UA = {"User-Agent": "fomo-radar paper test (github.com/salinaspaddy-hash/fomo-radar)"}
MIN_HOLDERS = 20
EDAD_MIN, EDAD_MAX = 10 * 60, 45 * 60


def _get(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=15) as r:
                return json.loads(r.read())
        except Exception:
            time.sleep(2 * (i + 1))
    return None


def _ts(s):
    return datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc).timestamp()


def _cargar():
    try:
        return json.load(open(ESTADO))
    except Exception:
        return {"pendientes": {}, "vistos": 0, "pasan": 0}


def _trial(t, tok, categoria, fecha, TZ, edad):
    mint = tok["id"]
    return {"id": "%s-%s" % (datetime.fromtimestamp(t, TZ).strftime("%m%d%H%M"), mint[:6]), "ts_alerta": t, "fecha_alerta": fecha(t),
            "categoria": categoria, "categorias": [categoria], "symbol": tok.get("symbol"), "mint": mint, "pair": None,
            "mc_alerta": None, "liq_alerta": None, "score": None, "smart_money": None, "tx5m_alerta": None, "flags": [],
            "lp_locked_pct": None, "entrar_ya": None, "estado": "abierta", "precio_entrada": None, "ts_entrada": None,
            "precio_ultimo": None, "ts_ultimo": None, "max_precio": None, "min_precio": None, "fraccion_viva": 1.0,
            "ventas": [], "fallos": 0, "pct_1h": None, "pct_24h": None, "motivo_cierre": None,
            "resultado_opt_usd": None, "resultado_pes_usd": None,
            "holders": tok.get("holderCount"), "edad_min": round(edad / 60, 1), "launchpad": tok.get("launchpad"),
            "dev_mints": (tok.get("audit") or {}).get("devMints"), "jup_mc": tok.get("mcap"), "jup_liq": tok.get("liquidity")}


def registrar(trials, log, fecha, TZ):
    st = _cargar()
    t = time.time()
    pend = st["pendientes"]
    # 1. revisar los que ya tienen edad
    listos = [m for m, c in pend.items() if t - c >= EDAD_MIN]
    pasan, fallan = [], []
    for i in range(0, len(listos), 100):
        ch = listos[i:i + 100]
        for tok in _get("https://lite-api.jup.ag/tokens/v2/search?query=" + ",".join(ch)) or []:
            m = tok.get("id")
            if m not in pend:
                continue
            edad = t - pend[m]
            if edad > EDAD_MAX:
                continue
            if not tok.get("usdPrice"):
                fallan.append((tok, edad))   # sin precio = muerto: cuenta en el control
            elif (tok.get("holderCount") or 0) >= MIN_HOLDERS:
                pasan.append((tok, edad))
            else:
                fallan.append((tok, edad))
    for m in listos:
        pend.pop(m, None)
    for m in [m for m, c in pend.items() if t - c > EDAD_MAX]:
        pend.pop(m, None)
    ya = {x["mint"] for x in trials if x["categoria"] in ("holders20", "lanzamiento_control")}
    nuevos = 0
    for tok, edad in pasan:
        if tok["id"] not in ya:
            trials.append(_trial(t, tok, "holders20", fecha, TZ, edad)); nuevos += 1
    vivos = [(k, e) for k, e in fallan if k.get("usdPrice") and k["id"] not in ya]
    if vivos:
        tok, edad = random.choice(vivos)
        trials.append(_trial(t, tok, "lanzamiento_control", fecha, TZ, edad)); nuevos += 1
    st["vistos"] = st.get("vistos", 0) + len(pasan) + len(fallan)
    st["pasan"] = st.get("pasan", 0) + len(pasan)
    # 2. apuntar los lanzamientos nuevos
    for tok in _get("https://lite-api.jup.ag/tokens/v2/recent") or []:
        try:
            c = _ts((tok.get("firstPool") or {}).get("createdAt") or tok["createdAt"])
        except Exception:
            continue
        if tok.get("id") and tok["id"] not in pend and t - c < EDAD_MIN:
            pend[tok["id"]] = c
    os.makedirs(os.path.dirname(ESTADO), exist_ok=True)
    json.dump(st, open(ESTADO, "w"))
    log("holders: %d revisados, %d con >= %d holders, %d pendientes" % (len(pasan) + len(fallan), len(pasan), MIN_HOLDERS, len(pend)))
    return nuevos
