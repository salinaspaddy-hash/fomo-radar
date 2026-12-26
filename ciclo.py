#!/usr/bin/env python3
"""Prueba en papel del radar (16/12/2026 - 16/01/2027). NUNCA opera ni usa claves.

Cada ejecucion (GitHub Actions, cada 15 min):
  1. Lanza radar.py y lee sus alertas (new_alerts, momentum, smart_money_alerts).
  2. Registra cada token alertado como una "operacion en papel" (una por token cada 24 h).
  3. Consulta el precio de todas las operaciones abiertas en DexScreener y simula el plan
     loteria: ~5 $, stop -30 %, vender 50 % a 2x, cierre del resto a las 24 h.
  4. Calcula el resultado con comisiones en dos escenarios (optimista / pesimista).
  5. Escribe data/trials.csv y data/informe.md.

Uso:
  python3 ciclo.py              # ciclo completo
  python3 ciclo.py --sin-radar  # solo evaluar e informe (sin nuevas alertas)
"""
import argparse, csv, json, os, subprocess, sys, time
from datetime import datetime, timezone

try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("Europe/Madrid")
except Exception:
    TZ = None

import urllib.request
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
TRIALS_JSON = os.path.join(DATA, "trials.json")
TRIALS_CSV = os.path.join(DATA, "trials.csv")
INFORME = os.path.join(DATA, "informe.md")
LOG = os.path.join(DATA, "log.txt")
CFG = json.load(open(os.path.join(HERE, "config.json")))
UA = {"User-Agent": "Mozilla/5.0 (fomo-radar paper test; read-only)", "Accept": "application/json"}


def ahora():
    return time.time()


def fecha(ts):
    return datetime.fromtimestamp(ts, TZ).strftime("%Y-%m-%d %H:%M")


def log(msg):
    os.makedirs(DATA, exist_ok=True)
    line = "%s %s" % (fecha(ahora()), msg)
    print(line)
    lines = open(LOG).read().splitlines() if os.path.exists(LOG) else []
    lines.append(line)
    open(LOG, "w").write("\n".join(lines[-500:]) + "\n")


def get_json(url, timeout=12):
    for i in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            return json.load(urllib.request.urlopen(req, timeout=timeout))
        except Exception as e:
            if i == 3:
                log("error GET %s: %s" % (url[:90], str(e)[:80]))
                return None
            time.sleep((8 if "429" in str(e) else 2) * (i + 1))


def fnum(x, d=0.0):
    try:
        return float(x)
    except Exception:
        return d


def cargar():
    if os.path.exists(TRIALS_JSON):
        return json.load(open(TRIALS_JSON))
    return []


def guardar(trials):
    tmp = TRIALS_JSON + ".tmp"
    json.dump(trials, open(tmp, "w"), ensure_ascii=False, indent=1)
    os.replace(tmp, TRIALS_JSON)


# ---------------- 1. radar ----------------
def lanzar_radar():
    try:
        r = subprocess.run([sys.executable, "radar.py"], cwd=HERE, capture_output=True, text=True, timeout=170)
        lines = [l for l in r.stdout.strip().splitlines() if l.strip().startswith("{")]
        if not lines:
            log("radar sin salida JSON: %s" % (r.stderr.strip()[-200:]))
            return None
        out = json.loads(lines[-1])
        if out.get("errors"):
            log("radar avisos: " + " | ".join(out["errors"])[:400])
        return out
    except Exception as e:
        log("radar fallo: %s" % str(e)[:200])
        return None


# ---------------- 2. registrar ----------------
def registrar(trials, out):
    if not out:
        return 0
    t = ahora()
    recientes = {x["mint"] for x in trials if t - x["ts_alerta"] < 24 * 3600}
    nuevos = 0
    for categoria in ("new_alerts", "momentum", "smart_money_alerts"):
        for a in out.get(categoria) or []:
            mint = a.get("mint")
            if not mint:
                continue
            if mint in recientes:
                for x in trials:
                    if x["mint"] == mint and t - x["ts_alerta"] < 24 * 3600 and categoria not in x["categorias"]:
                        x["categorias"].append(categoria)
                continue
            if categoria == "smart_money_alerts" and a.get("level") not in ("HIGH", "LOW"):
                continue
            recientes.add(mint)
            nuevos += 1
            flags = a.get("flags") or []
            trials.append({
                "id": "%s-%s" % (datetime.fromtimestamp(t, TZ).strftime("%m%d%H%M"), mint[:6]),
                "ts_alerta": t, "fecha_alerta": fecha(t),
                "categoria": categoria, "categorias": [categoria],
                "symbol": a.get("symbol"), "mint": mint, "pair": a.get("pair"),
                "mc_alerta": a.get("mc"), "liq_alerta": a.get("liq"),
                "score": a.get("score"), "smart_money": (a.get("smart_money") or {}).get("level") if isinstance(a.get("smart_money"), dict) else a.get("level"),
                "tx5m_alerta": a.get("tx5m") or (a.get("buys_sells") or {}).get("m5"),
                "flags": flags, "lp_locked_pct": ((a.get("rug") or {}).get("info") or {}).get("lp_locked_pct"),
                "entrar_ya": None,
                "estado": "abierta", "precio_entrada": fnum(a.get("price")) or None, "ts_entrada": t if fnum(a.get("price")) else None,
                "precio_ultimo": None, "ts_ultimo": None, "max_precio": None, "min_precio": None,
                "fraccion_viva": 1.0, "ventas": [], "fallos": 0,
                "pct_1h": None, "pct_24h": None, "motivo_cierre": None,
                "resultado_opt_usd": None, "resultado_pes_usd": None,
            })
    return nuevos


def registrar_azar(trials, n=2):
    """Base tonta (desde 18/12/2026): 2 tokens al azar por ciclo entre los pools de Solana mas activos
    (liquidez >= 10 K$, creados hace <= 48 h). Si el radar no les gana, el radar no aporta nada."""
    import random
    t = ahora()
    j = get_json("https://api.geckoterminal.com/api/v2/networks/solana/pools?page=%d&sort=h24_tx_count_desc" % random.randint(1, 3))
    vistos = {x["mint"] for x in trials if x["categoria"] == "azar" and t - x["ts_alerta"] < 24 * 3600}
    cands = []
    for p in (j or {}).get("data") or []:
        a = p.get("attributes") or {}
        mint = ((((p.get("relationships") or {}).get("base_token") or {}).get("data") or {}).get("id") or "").replace("solana_", "")
        if not mint or mint in vistos or mint.startswith("So1111") or mint.startswith("EPjFW"):
            continue
        try:
            creado = datetime.strptime(a["pool_created_at"][:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc).timestamp()
        except Exception:
            continue
        if fnum(a.get("reserve_in_usd")) < 10_000 or t - creado > 48 * 3600:
            continue
        cands.append((mint, a.get("address"), (a.get("name") or "").split(" / ")[0], fnum(a.get("fdv_usd")), fnum(a.get("reserve_in_usd"))))
    nuevos = 0
    for mint, pair, sym, mc, liq in random.sample(cands, min(n, len(cands))):
        trials.append({"id": "%s-%s" % (datetime.fromtimestamp(t, TZ).strftime("%m%d%H%M"), mint[:6]), "ts_alerta": t, "fecha_alerta": fecha(t),
                       "categoria": "azar", "categorias": ["azar"], "symbol": sym, "mint": mint, "pair": pair,
                       "mc_alerta": mc, "liq_alerta": liq, "score": None, "smart_money": None, "tx5m_alerta": None, "flags": [],
                       "lp_locked_pct": None, "entrar_ya": None, "estado": "abierta", "precio_entrada": None, "ts_entrada": None,
                       "precio_ultimo": None, "ts_ultimo": None, "max_precio": None, "min_precio": None, "fraccion_viva": 1.0,
                       "ventas": [], "fallos": 0, "pct_1h": None, "pct_24h": None, "motivo_cierre": None,
                       "resultado_opt_usd": None, "resultado_pes_usd": None})
        nuevos += 1
    return nuevos


# ---------------- 3. evaluar ----------------
def entrar_ya(trial, pair):
    """Mismos filtros que loop_entrar.py (sin la comprobacion manual en X)."""
    w = " ".join(trial.get("flags") or [])
    if "LP desbloqueada" in w or "historial de rugs" in w:
        return False
    lp = trial.get("lp_locked_pct")
    if lp is not None and lp < 90:
        return False
    liq = fnum((pair.get("liquidity") or {}).get("usd"))
    mc = fnum(pair.get("marketCap") or pair.get("fdv"))
    if liq > mc or liq < 10_000:
        return False
    tx = pair.get("txns") or {}
    m5, h1 = tx.get("m5") or {}, tx.get("h1") or {}
    b5, s5 = m5.get("buys", 0), m5.get("sells", 0)
    if b5 + s5 < 40 or b5 / max(1, b5 + s5) < 0.62:
        return False
    if h1.get("buys", 0) / max(1, h1.get("buys", 0) + h1.get("sells", 0)) < 0.58:
        return False
    if fnum((pair.get("priceChange") or {}).get("h24")) < 0:
        return False
    info = pair.get("info") or {}
    soc = [s.get("url") for s in info.get("socials") or []] + [x.get("url") for x in info.get("websites") or []]
    soc = [u for u in soc if u and "/status/" not in u]
    return bool(soc)


def precios(pairs_addrs):
    res = {}
    lst = list(dict.fromkeys(p for p in pairs_addrs if p))
    for i in range(0, len(lst), 30):
        ch = lst[i:i + 30]
        j = get_json("https://api.dexscreener.com/latest/dex/pairs/solana/" + ",".join(ch))
        for p in (j or {}).get("pairs") or []:
            res[p.get("pairAddress")] = p
        time.sleep(0.3)
    return res


def buscar_pair(mint):
    j = get_json("https://api.dexscreener.com/latest/dex/tokens/" + mint)
    ps = [p for p in (j or {}).get("pairs") or [] if p.get("chainId") == "solana"
          and (p.get("baseToken") or {}).get("address") == mint]
    if not ps:
        return None
    return max(ps, key=lambda p: fnum((p.get("liquidity") or {}).get("usd"))).get("pairAddress")


def vender(tr, fraccion, precio, t, motivo):
    tr["ventas"].append({"fraccion": fraccion, "precio": precio, "ts": t, "motivo": motivo})
    tr["fraccion_viva"] = round(tr["fraccion_viva"] - fraccion, 6)


def cerrar(tr, t, motivo):
    tr["estado"] = "cerrada"
    tr["motivo_cierre"] = motivo
    tr["ts_cierre"] = t
    tr["fecha_cierre"] = fecha(t)
    calcular_resultado(tr)


def comision(valor):
    for tope, tipo, x in CFG["comisiones"]["tramos"]:
        if valor < tope or (tope == 47.5 and valor <= tope):
            return x if tipo == "fijo" else valor * x / 100
    return 0.0


def calcular_resultado(tr):
    """Optimista: tramos de Fomo en compra y en cada venta. Pesimista: lo mismo + 1,25 % en tokens de pump.fun."""
    size = CFG["prueba"]["tamano_usd"]
    e = tr["precio_entrada"]
    ventas = [size * v["fraccion"] * (v["precio"] / e) for v in tr["ventas"] if v["precio"] > 0] if e else []
    bruto = sum(ventas)
    com = comision(size) + sum(comision(v) for v in ventas)
    extra = CFG["comisiones"]["pesimista_extra_pumpfun_pct"] / 100 if tr["mint"].endswith("pump") else 0
    opt = bruto - size - com
    pes = opt - (bruto + size) * extra
    tr["bruto_usd"] = round(bruto, 4)
    tr["comisiones_usd"] = round(com, 4)
    tr["resultado_opt_usd"] = round(opt, 4)
    tr["resultado_pes_usd"] = round(pes, 4)


def cerrar_espejo(tr, precio, t, motivo):
    size = CFG["prueba"]["tamano_usd"]
    e = tr["precio_entrada"]
    bruto = size * precio / e if e else 0.0
    com = comision(size) + (comision(bruto) if bruto > 0 else 0)
    extra = CFG["comisiones"]["pesimista_extra_pumpfun_pct"] / 100 if tr["mint"].endswith("pump") else 0
    opt = bruto - size - com
    tr["espejo_abierta"] = False
    tr["espejo_salida"] = precio
    tr["espejo_motivo"] = motivo
    tr["espejo_ts"] = t
    tr["espejo_opt_usd"] = round(opt, 4)
    tr["espejo_pes_usd"] = round(opt - (bruto + size) * extra, 4)


def evaluar(trials):
    plan = CFG["plan_loteria"]
    dcfg = CFG["datos"]
    t = ahora()
    abiertas = [x for x in trials if x["estado"] == "abierta" or x.get("espejo_abierta")]
    for tr in abiertas:
        if not tr.get("pair"):
            tr["pair"] = buscar_pair(tr["mint"])
    ps = precios([x["pair"] for x in abiertas])
    for tr in abiertas:
        p = ps.get(tr.get("pair"))
        edad_h = (t - tr["ts_alerta"]) / 3600
        if not p or fnum(p.get("priceUsd")) <= 0:
            tr["fallos"] += 1
            if tr["fallos"] >= dcfg["fallos_maximos"]:
                if tr.get("espejo_abierta") and tr["precio_entrada"]:
                    cerrar_espejo(tr, 0.0, t, "sin datos (perdida total)")
                if tr["estado"] != "abierta":
                    continue
                if tr["precio_entrada"]:
                    if tr["fraccion_viva"] > 0:
                        vender(tr, tr["fraccion_viva"], 0.0, t, "sin_datos")
                    cerrar(tr, t, "sin_datos (se cuenta como perdida total)")
                else:
                    tr["estado"] = "descartada"
                    tr["espejo_abierta"] = False
                    tr["motivo_cierre"] = "nunca hubo precio"
            continue
        tr["fallos"] = 0
        px = fnum(p.get("priceUsd"))
        # pump.fun en bonding curve no tiene pool: DexScreener no da liquidez y NO es un rug
        liq_d = p.get("liquidity")
        liq = fnum(liq_d.get("usd")) if isinstance(liq_d, dict) and liq_d.get("usd") is not None else float("inf")
        # pool vaciado con precio basura: los dolares de "liquidez" salen del precio absurdo; mirar el SOL/USDC real
        qsym = ((p.get("quoteToken") or {}).get("symbol") or "").upper()
        if isinstance(liq_d, dict) and liq_d.get("quote") is not None:
            q = fnum(liq_d.get("quote"))
            if (qsym in ("SOL", "WSOL") and q < 3) or (qsym in ("USDC", "USDT") and q < 500):
                liq = 0.0
        # precio de entrada incoherente (sacado de un pool muerto): x20 arriba o abajo en la primera media hora -> anular
        if tr.get("precio_entrada") and tr.get("ts_entrada") and t - tr["ts_entrada"] < 2400 and not tr.get("ventas") \
                and (px > tr["precio_entrada"] * 20 or px < tr["precio_entrada"] / 20):
            tr["estado"] = "anulada"
            tr["espejo_abierta"] = False
            tr["motivo_cierre"] = "precio de entrada incoherente (x20 en la primera media hora)"
            continue
        # salto imposible (> x20 en un ciclo): no actuar hasta que el siguiente ciclo lo confirme
        prev = tr.get("precio_ultimo") or tr.get("precio_entrada")
        if prev and px > prev * 20 and liq >= dcfg["liquidez_minima_usd"]:
            tr["saltos"] = tr.get("saltos", 0) + 1
            if tr["saltos"] < 2:
                continue
        else:
            tr["saltos"] = 0
        if tr["entrar_ya"] is None:
            tr["entrar_ya"] = entrar_ya(tr, p)
        if tr["precio_entrada"] is None:
            if tr.get("mc_alerta") is None:
                tr["mc_alerta"] = fnum(p.get("marketCap") or p.get("fdv"))
            if tr.get("mc_trader"):
                tr["retraso_pct"] = round((fnum(p.get("marketCap") or p.get("fdv")) / tr["mc_trader"] - 1) * 100, 1)
            if tr.get("liq_alerta") is None and liq != float("inf"):
                tr["liq_alerta"] = liq
            tr["precio_entrada"] = px
            tr["ts_entrada"] = t
            tr["max_precio"] = tr["min_precio"] = px
            tr["precio_ultimo"], tr["ts_ultimo"] = px, t
            continue
        e = tr["precio_entrada"]
        # salida espejo (solo copias): vender cuando el trader vende, a las 24 h o si vacian el pool
        if tr.get("espejo_abierta"):
            if liq < dcfg["liquidez_minima_usd"]:
                cerrar_espejo(tr, 0.0, t, "pool vaciado (rug)")
            elif tr.get("espejo_vender"):
                cerrar_espejo(tr, px, t, "el trader vendio")
            elif edad_h >= plan["cierre_horas"]:
                cerrar_espejo(tr, px, t, "24 h sin que venda")
        if tr["estado"] != "abierta":
            continue
        tr["precio_ultimo"], tr["ts_ultimo"] = px, t
        tr["max_precio"] = max(tr["max_precio"] or px, px)
        tr["min_precio"] = min(tr["min_precio"] or px, px)
        if liq < dcfg["liquidez_minima_usd"]:
            # pool vaciado: el precio que da DexScreener ya no significa nada
            if tr["pct_1h"] is None:
                tr["pct_1h"] = -100.0
            vender(tr, tr["fraccion_viva"], 0.0, t, "liquidez_desaparecida")
            tr["pct_24h"] = tr["pct_24h"] if tr["pct_24h"] is not None else -100.0
            cerrar(tr, t, "liquidez desaparecida (rug): perdida total")
            continue
        if tr["pct_1h"] is None and edad_h >= 1:
            tr["pct_1h"] = round((px / e - 1) * 100, 2)
        if tr["fraccion_viva"] >= 0.999:
            if px <= e * (1 - plan["stop_pct"] / 100):
                vender(tr, 1.0, px, t, "stop")
                cerrar(tr, t, "stop -%d %%" % plan["stop_pct"])
                continue
            if px >= e * plan["tp_multiplicador"]:
                vender(tr, plan["tp_fraccion_venta"], px, t, "tp")
        elif px <= e * (1 - plan["stop_resto_pct"] / 100):
            vender(tr, tr["fraccion_viva"], px, t, "stop_resto")
            cerrar(tr, t, "TP hecho; resto al stop")
            continue
        if edad_h >= plan["cierre_horas"]:
            tr["pct_24h"] = round((px / e - 1) * 100, 2)
            if tr["fraccion_viva"] > 0:
                vender(tr, tr["fraccion_viva"], px, t, "24h")
            cerrar(tr, t, "cierre a las %dh" % plan["cierre_horas"])
    return len(abiertas)


ANTISCAM_DESDE = 1797523200  # 17/12/2026 17:00 Madrid: a partir de aqui el filtro se prueba "a ciegas"


def antiscam(tr):
    """Filtro anti-scam (17/12/2026). Rechaza si: LP sin bloquear (<90 %), liquidez > MC,
    un holder con >= 50 %, o insiders >= 50 %. Tokens en bonding curve (sin LP) se aceptan."""
    import re
    w = " ".join(tr.get("flags") or [])
    lp = tr.get("lp_locked_pct")
    if "LP desbloqueada" in w or (lp is not None and lp < 90):
        return False
    if (tr.get("liq_alerta") or 0) > (tr.get("mc_alerta") or 0) > 0:
        return False
    m = re.search(r"top holder (\d+)", w)
    if m and int(m.group(1)) >= 50:
        return False
    m = re.search(r"insiders (\d+)", w)
    if m and int(m.group(1)) >= 50:
        return False
    return True


ANTISCAM2_DESDE = 1797529800  # 17/12/2026 18:50 Madrid


def enriquecer(trials):
    """Datos extra para anti-scam v2 (17/12/2026), una vez por operacion nueva:
    % del suministro en manos del creador y sus lanzamientos previos (RugCheck), y si hay
    otro token con el mismo ticker creado en las ultimas 48 h (DexScreener)."""
    t = ahora()
    pend = [x for x in trials if x["estado"] == "abierta" and "creador_pct" not in x][:20]
    for tr in pend:
        rep = get_json("https://api.rugcheck.xyz/v1/tokens/%s/report" % tr["mint"], timeout=15)
        if rep:
            sup = fnum((rep.get("token") or {}).get("supply"))
            bal = fnum(rep.get("creatorBalance"))
            tr["creador_pct"] = round(bal / sup * 100, 2) if sup > 0 else None
            tr["creador_tokens"] = len(rep.get("creatorTokens") or [])
        else:
            tr["creador_pct"] = None
            tr["creador_tokens"] = None
        sym = (tr.get("symbol") or "").strip()
        tr["clones_48h"] = None
        if sym:
            j = get_json("https://api.dexscreener.com/latest/dex/search?q=" + urllib.parse.quote(sym))
            if j is not None:
                same = [p for p in j.get("pairs") or [] if p.get("chainId") == "solana"
                        and ((p.get("baseToken") or {}).get("symbol") or "").lower() == sym.lower()]
                mios = [fnum(p.get("pairCreatedAt")) for p in same if p["baseToken"]["address"] == tr["mint"] and p.get("pairCreatedAt")]
                nacido = min(mios) if mios else t * 1000
                # clon = somos la copia: hay otro token con el mismo ticker, creado ANTES (hasta 48 h) y con liquidez real
                previos = {p["baseToken"]["address"] for p in same if p["baseToken"]["address"] != tr["mint"]
                           and 0 < nacido - fnum(p.get("pairCreatedAt")) < 48 * 3600 * 1000
                           and fnum((p.get("liquidity") or {}).get("usd")) >= 5000}
                tr["clones_48h"] = len(previos)
        time.sleep(0.5)


def antiscam2(tr):
    """v2 = v1 + creador con < 10 % del suministro + creador con < 3 tokens previos + sin clones del ticker en 48 h."""
    if not antiscam(tr):
        return False
    if (tr.get("creador_pct") or 0) >= 10:
        return False
    if (tr.get("creador_tokens") or 0) >= 3:
        return False
    if (tr.get("clones_48h") or 0) >= 1:
        return False
    return True


# ---------------- 4. informe ----------------
COLS = ["id", "fecha_alerta", "categoria", "categorias", "symbol", "mint", "pair", "mc_alerta", "liq_alerta", "score",
        "smart_money", "entrar_ya", "estado", "precio_entrada", "max_precio", "min_precio", "precio_ultimo",
        "pct_1h", "pct_24h", "motivo_cierre", "fecha_cierre", "bruto_usd", "resultado_opt_usd", "resultado_pes_usd", "flags",
        "trader", "grupo_copia", "copiados", "espejo_motivo", "espejo_opt_usd", "espejo_pes_usd", "creador_pct", "creador_tokens", "clones_48h",
        "holders", "edad_min", "launchpad", "dev_mints"]


def exportar_csv(trials):
    with open(TRIALS_CSV, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for x in trials:
            w.writerow([("|".join(x.get(c) or []) if isinstance(x.get(c), list) else x.get(c)) for c in COLS])


def tstat(vals):
    """t = media / (desviacion / raiz(n)). Con |t| < 2 el resultado puede ser suerte."""
    n = len(vals)
    if n < 3:
        return None
    m = sum(vals) / n
    sd = (sum((v - m) ** 2 for v in vals) / (n - 1)) ** 0.5
    return round(m / (sd / n ** 0.5), 2) if sd > 0 else None


def acierto_necesario(vals):
    """% de acierto para quedar en cero con la ganancia y la perdida medias observadas (ya con comisiones)."""
    g = [v for v in vals if v > 0]
    p = [-v for v in vals if v <= 0]
    if not g or not p:
        return None
    W, L = sum(g) / len(g), sum(p) / len(p)
    return round(L / (W + L) * 100, 1)


def resumen(grupo):
    n = len(grupo)
    if not n:
        return None
    opt = [x["resultado_opt_usd"] for x in grupo]
    pes = [x["resultado_pes_usd"] for x in grupo]
    gan = len([v for v in pes if v > 0])
    tps = len([x for x in grupo if any(v["motivo"] == "tp" for v in x["ventas"])])
    return {"n": n, "ganadoras_pct": round(gan / n * 100, 1), "llegan_2x_pct": round(tps / n * 100, 1),
            "t": tstat(pes), "necesario_pct": acierto_necesario(pes),
            "total_opt": round(sum(opt), 2), "total_pes": round(sum(pes), 2),
            "media_opt": round(sum(opt) / n, 3), "media_pes": round(sum(pes) / n, 3),
            "invertido": round(n * CFG["prueba"]["tamano_usd"], 2)}


def _fmt_extra(r):
    t = "%+.1f" % r["t"] if r.get("t") is not None else "–"
    nec = "%.0f %%" % r["necesario_pct"] if r.get("necesario_pct") is not None else "–"
    return t, nec


def fila(nombre, r):
    if not r:
        return "| %s | 0 | – | – | – | – | – | – | – |" % nombre
    t, nec = _fmt_extra(r)
    return "| %s | %d | %.1f %% | %s | %.1f %% | %+.2f $ | %+.2f $ | %+.3f $ | %s |" % (
        nombre, r["n"], r["ganadoras_pct"], nec, r["llegan_2x_pct"], r["total_opt"], r["total_pes"], r["media_pes"], t)


def resumen_espejo(grupo):
    g = [x for x in grupo if x.get("espejo_pes_usd") is not None]
    if not g:
        return None
    pes = [x["espejo_pes_usd"] for x in g]
    opt = [x["espejo_opt_usd"] for x in g]
    gan = len([v for v in pes if v > 0])
    return {"n": len(g), "ganadoras_pct": round(gan / len(g) * 100, 1), "llegan_2x_pct": float("nan"),
            "t": tstat(pes), "necesario_pct": acierto_necesario(pes),
            "total_opt": round(sum(opt), 2), "total_pes": round(sum(pes), 2), "media_pes": round(sum(pes) / len(g), 3)}


def fila2(nombre, r):
    if not r:
        return "| %s | 0 | – | – | – | – | – | – |" % nombre
    t, nec = _fmt_extra(r)
    return "| %s | %d | %.1f %% | %s | %+.2f $ | %+.2f $ | %+.3f $ | %s |" % (
        nombre, r["n"], r["ganadoras_pct"], nec, r["total_opt"], r["total_pes"], r["media_pes"], t)


def informe_copia(todas):
    cp = [x for x in todas if x["categoria"] == "copia_top"]
    cf = [x for x in todas if x["categoria"] == "confluencia"]
    L = ["", "## Copia de traders de Fomo (desde 17/12/2026)", "",
         "Entrada al precio de DexScreener cuando se detecta la compra (hasta ~15 min tarde). "
         "Plan = stop −30 %, mitad a 2x, cierre 24 h. Espejo = vender cuando el trader vende (máx. 24 h).", "",
         "Abiertas: copia %d · confluencia %d" % (len([x for x in cp if x["estado"] == "abierta" or x.get("espejo_abierta")]),
                                                len([x for x in cf if x["estado"] == "abierta"])), "",
         "| Estrategia | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |",
         "|---|---|---|---|---|---|---|---|"]
    def cerr(g):
        return [x for x in g if x["estado"] == "cerrada"]
    L.append(fila2("Copia top semanal · plan", resumen(cerr(cp))))
    L.append(fila2("Copia top semanal · espejo", resumen_espejo(cp)))
    L.append(fila2("Copia backtest+ · plan", resumen(cerr([x for x in cp if x.get("grupo_copia") == "backtest+"]))))
    L.append(fila2("Copia backtest+ · espejo", resumen_espejo([x for x in cp if x.get("grupo_copia") == "backtest+"])))
    L.append(fila2("Copia resto del top · espejo", resumen_espejo([x for x in cp if x.get("grupo_copia") == "top"])))
    L.append(fila2("Copia con 2+ traders vigilados · plan", resumen(cerr([x for x in cp if len(x.get("copiados") or []) >= 2]))))
    L.append(fila2("Copia anti-scam v2 · plan", resumen(cerr([x for x in cp if "creador_pct" in x and antiscam2(x)]))))
    L.append(fila2("Copia anti-scam v2 · espejo", resumen_espejo([x for x in cp if "creador_pct" in x and antiscam2(x)])))
    L.append(fila2("Confluencia anti-scam v2 · plan", resumen(cerr([x for x in cf if "creador_pct" in x and antiscam2(x)]))))
    L.append(fila2("Confluencia (3+ top) · plan", resumen(cerr(cf))))
    rp = sorted(x["retraso_pct"] for x in cp if x.get("retraso_pct") is not None)
    if rp:
        L += ["", "Coste del retraso: cuando detectamos la compra, el MC ya estaba de mediana un %+.0f %% por encima del precio al que compró el trader (%d casos)." % (rp[len(rp) // 2], len(rp))]
    try:
        sys.path.insert(0, HERE)
        import copia
        st = copia.cargar_estado()
        w = st.get("watch") or {}
        bt = sorted((i for i in w.values() if i.get("grupo") == "backtest+"), key=lambda i: -(i.get("bt_pnl") or 0))
        if w:
            L += ["", "Traders vigilados: %d. Con backtest positivo (copia a 60 s, 7 días): %s" % (
                len(w), ", ".join("%s (%+.0f %%)" % (i["handle"], (i.get("bt_roi") or 0) * 100) for i in bt) or "ninguno")]
    except Exception:
        pass
    return L


RADAR = ("new_alerts", "momentum", "smart_money_alerts")


def informe(trials):
    todas = trials
    trials = [x for x in todas if x["categoria"] in RADAR]
    c = [x for x in trials if x["estado"] == "cerrada"]
    ab = [x for x in trials if x["estado"] == "abierta"]
    L = ["# Prueba en papel del radar", "",
         "Actualizado: %s (hora de Madrid) · Periodo: %s → %s · Tamaño simulado: %.0f $ por alerta" % (
             fecha(ahora()), CFG["prueba"]["inicio"], CFG["prueba"]["fin"], CFG["prueba"]["tamano_usd"]),
         "", "Plan simulado: stop −%d %%, vender %d %% a %.0fx, resto cerrado a las %d h (stop −%d %% también para el resto)." % (
             CFG["plan_loteria"]["stop_pct"], CFG["plan_loteria"]["tp_fraccion_venta"] * 100, CFG["plan_loteria"]["tp_multiplicador"],
             CFG["plan_loteria"]["cierre_horas"], CFG["plan_loteria"]["stop_resto_pct"]),
         "Comisiones: tramos de Fomo en Solana en cada compra y venta (<5 $: 0,10 $; 5–47,50 $: 2 %; hasta 190 $: 0,95 $). Pesimista: además +1,25 % en tokens de pump.fun.", "",
         "Operaciones cerradas: **%d** · abiertas: **%d**" % (len(c), len(ab)), "",
         "| Grupo | N | Ganadoras (pes.) | Acierto necesario | Llegan a 2x | Total optimista | Total pesimista | Media por operación (pes.) | t |",
         "|---|---|---|---|---|---|---|---|---|",
         fila("Todas", resumen(c))]
    for cat, nom in (("new_alerts", "Alertas de explosión"), ("momentum", "Momentum"), ("smart_money_alerts", "Smart money")):
        L.append(fila(nom, resumen([x for x in c if x["categoria"] == cat])))
    L.append(fila("Filtro ENTRAR YA", resumen([x for x in c if x.get("entrar_ya")])))
    L.append(fila("Sin filtro ENTRAR YA", resumen([x for x in c if not x.get("entrar_ya")])))
    L.append(fila("Anti-scam (todas)", resumen([x for x in c if antiscam(x)])))
    L.append(fila("**Anti-scam desde 17/12 17:00**", resumen([x for x in c if antiscam(x) and x["ts_alerta"] >= ANTISCAM_DESDE])))
    L.append(fila("Rechazadas por anti-scam", resumen([x for x in c if not antiscam(x)])))
    L.append(fila("**Anti-scam v2 desde 17/12 18:50**", resumen([x for x in c if x["ts_alerta"] >= ANTISCAM2_DESDE and "creador_pct" in x and antiscam2(x)])))
    L.append(fila("Rechazadas por v2 (desde 17/12 18:50)", resumen([x for x in c if x["ts_alerta"] >= ANTISCAM2_DESDE and "creador_pct" in x and not antiscam2(x)])))
    motivos = {}
    for x in c:
        k = (x["motivo_cierre"] or "?").split(":")[0]
        motivos[k] = motivos.get(k, 0) + 1
    if motivos:
        L += ["", "Cierres: " + ", ".join("%s: %d" % kv for kv in sorted(motivos.items(), key=lambda kv: -kv[1]))]
    mejores = sorted([x for x in c if x["resultado_pes_usd"] > 0], key=lambda x: -x["resultado_pes_usd"])[:5]
    peores = sorted([x for x in c if x["resultado_pes_usd"] <= 0], key=lambda x: x["resultado_pes_usd"])[:5]
    for tit, lst in (("Mejores", mejores), ("Peores", peores)):
        if lst:
            L += ["", "**%s:** " % tit + ", ".join("%s (%+.2f $, %s)" % (x["symbol"], x["resultado_pes_usd"], x["categoria"]) for x in lst)]
    L += ["", "Anti-scam: rechaza LP sin bloquear, liquidez > MC, holder >= 50 % o insiders >= 50 %. Se diseñó el 17/12 mirando los primeros rugs, así que la fila que cuenta es la de \"desde 17/12 17:00\". v2 añade: creador con < 10 % del suministro, creador con < 3 tokens previos y que no sea un clon (otro token con el mismo ticker creado en las 48 h anteriores con liquidez ≥ 5 K$) (cuenta desde 17/12 18:50)."]
    az = [x for x in todas if x["categoria"] == "azar" and x["estado"] == "cerrada"]
    L += ["", "## Base tonta: tokens al azar (desde 18/12/2026)", "",
          "2 tokens al azar por ciclo entre los pools de Solana más activos (liquidez ≥ 10 K$, ≤ 48 h). Mismas reglas y comisiones. Si una estrategia no le gana a esto, no aporta nada.", "",
          "| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |",
          "|---|---|---|---|---|---|---|---|",
          fila2("Azar · plan", resumen(az)),
          fila2("Azar + anti-scam v1 · plan", resumen([x for x in az if antiscam(x)]))]
    hl = [x for x in todas if x["categoria"] == "holders20" and x["estado"] == "cerrada"]
    ct = [x for x in todas if x["categoria"] == "lanzamiento_control" and x["estado"] == "cerrada"]
    L += ["", "## 20 holders en el minuto 10 (guía aidesk.trade, desde 18/12/2026)", "",
          "Lanzamientos nuevos de Jupiter mirados una vez a los ~10–25 min de vida (el ciclo es cada 15 min). Si tienen ≥ 20 holders, operación en papel. "
          "El control es 1 lanzamiento al azar por ciclo de los que no pasan el filtro, a la misma edad: si el filtro no le gana al control, no sirve. "
          "La regla viene de fuera y no se ha tocado con nuestros datos, así que todo cuenta como validación.", "",
          "| Grupo | N | Ganadoras (pes.) | Acierto necesario | Total optimista | Total pesimista | Media por operación (pes.) | t |",
          "|---|---|---|---|---|---|---|---|",
          fila2("20 holders · plan", resumen(hl)),
          fila2("20 holders + anti-scam v2 · plan", resumen([x for x in hl if antiscam2(x)])),
          fila2("Control sin filtro · plan", resumen(ct))]
    L += informe_copia(todas)
    try:
        sys.path.insert(0, HERE)
        import salidas
        L += salidas.informe(todas, antiscam)
    except Exception as e:
        L += ["", "(laboratorio de salidas: error %s)" % str(e)[:80]]
    L += ["", "Cómo leer: **t** mide si el resultado puede ser suerte (|t| < 2: no se puede distinguir del azar). **Acierto necesario** = % de ganadoras para quedar en cero con la ganancia y la pérdida medias de ese grupo. Hay muchas combinaciones de grupos y salidas: alguna saldrá positiva por casualidad, así que solo cuenta la que lo sea en validación y con t ≥ 2."]
    L += ["", "Nota: precios muestreados cada ~15 min; un stop real puede ejecutarse peor (o mejor) que aquí. No es consejo financiero."]
    open(INFORME, "w").write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sin-radar", action="store_true")
    a = ap.parse_args()
    os.makedirs(DATA, exist_ok=True)
    trials = cargar()
    nuevos = 0
    if not a.sin_radar:
        out = lanzar_radar()
        nuevos = registrar(trials, out)
        try:
            nuevos += registrar_azar(trials)
        except Exception as e:
            log("azar fallo: %s" % str(e)[:150])
        try:
            sys.path.insert(0, HERE)
            import holders
            nuevos += holders.registrar(trials, log, fecha, TZ)
        except Exception as e:
            log("holders fallo: %s" % str(e)[:150])
        try:
            sys.path.insert(0, HERE)
            import copia
            cst = copia.cargar_estado()
            n_copia = copia.registrar_copias(trials, cst, log, fecha)
            copia.guardar_estado(cst)
            nuevos += n_copia
        except Exception as e:
            log("copia fallo: %s" % str(e)[:200])
    if not a.sin_radar:
        try:
            enriquecer(trials)
        except Exception as e:
            log("enriquecer fallo: %s" % str(e)[:150])
    n_ab = evaluar(trials)
    if not a.sin_radar:
        try:
            sys.path.insert(0, HERE)
            import salidas
            n_sal = salidas.procesar(trials, comision, CFG["comisiones"]["pesimista_extra_pumpfun_pct"], CFG["prueba"]["tamano_usd"], log)
            if n_sal:
                log("salidas: %d operaciones re-simuladas con velas de 1 min" % n_sal)
        except Exception as e:
            log("salidas fallo: %s" % str(e)[:150])
    guardar(trials)
    exportar_csv(trials)
    informe(trials)
    log("ciclo ok: %d nuevas, %d abiertas evaluadas, %d total" % (nuevos, n_ab, len(trials)))


if __name__ == "__main__":
    main()
