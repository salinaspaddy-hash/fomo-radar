#!/usr/bin/env python3
"""Fomo early memecoin radar (Solana). Headless, keyless, read-only. NEVER trades.

Usage:
  python3 radar.py                 # full run (scanner + smart money + rugcheck + scoring), JSON output
  python3 radar.py --format text   # human-readable summary (Spanish)
  python3 radar.py --no-smart      # skip wallet tracking
  python3 radar.py --no-state      # dry run: don't read/write state.json
"""
import argparse, json, os, sys, time, concurrent.futures as cf
from datetime import datetime, timezone, timedelta
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
STATE_PATH = os.path.join(HERE, "data", "state.json")
WALLETS_PATH = os.path.join(HERE, "wallets.json")
RPC = os.environ.get("SOLANA_RPC", "https://api.mainnet-beta.solana.com")
UA = {"User-Agent": "Mozilla/5.0 (fomo-radar; read-only)", "Accept": "application/json"}
try:
    from zoneinfo import ZoneInfo
    CET = ZoneInfo("Europe/Madrid")
except Exception:
    CET = timezone(timedelta(hours=1))
T0 = time.time()
BUDGET_S = int(os.environ.get("RADAR_BUDGET_S", "55"))
SM_BUDGET_S = int(os.environ.get("RADAR_SM_BUDGET_S", "40"))  # smart money must leave time for rugcheck

# ---------------- thresholds (tuned, see README) ----------------
CFG = dict(
    max_age_h=72, min_liq=15_000, min_mc=30_000, max_mc=1_000_000,
    min_m5_txns=15, min_m5_vol=1_500,
    accel_5m=1.5,      # 5m volume pace (x12) vs 1h volume
    accel_1h=2.0,      # 1h volume pace (x6) vs 6h volume
    min_buy_ratio_m5=0.55, min_buy_ratio_h1=0.50,
    max_h24_change=1900,  # % -> 20x already = parabolic, skip
    max_h1_change=400,    # % in one hour -> too late for a lottery entry
    rug_max=8,            # max RugCheck reports per run
    alert_score=50, watch_score=40, max_contract_penalty=20,
    strong_acc5=3.5, strong_acc1=3.0,  # "surge fuerte": promotes a non-rejected candidate to ALERT whatever its penalties
    sm_window_min=60, sm_lookback_min=90, sm_sigs=20, sm_tx_per_wallet=8,
    realert_hours=3,
    # momentum (bolsa loteria, entrar a mitad de subida sin correccion)
    mom_min_mc=50_000, mom_max_mc=2_000_000, mom_min_liq=12_000,
    mom_min_pc5=5.0, mom_min_pc1h=20.0,   # 5m y 1h claramente positivos
    mom_near_high=0.90,                    # precio >= 90 % del maximo visto
    mom_vol_ratio=1.3,                     # vol5m x12 / vol1h (ritmo 5m vs media horaria)
    mom_min_tx5=10, mom_realert_mc=1.5, mom_rug_max=5, mom_keep_min=90,
)
QUOTES = {
    "So11111111111111111111111111111111111111112": "WSOL",
    "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v": "USDC",
    "Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB": "USDT",
    "USD1ttGY1N17NEEHLmELoaybftRBUSErhqYiQzvEmuB": "USD1",
}
BURN = {"11111111111111111111111111111111", "1nc1nerator11111111111111111111111111111111"}
errors = []

def left():
    return BUDGET_S - (time.time() - T0)

def get_json(url, timeout=10, retries=1):
    for i in range(retries + 1):
        try:
            r = requests.get(url, headers=UA, timeout=timeout)
            if r.status_code == 429 and i < retries:
                time.sleep(1.5); continue
            if r.status_code != 200:
                raise RuntimeError("HTTP %s" % r.status_code)
            return r.json()
        except Exception as e:
            if i >= retries:
                errors.append("%s: %s" % (url.split("?")[0][:90], str(e)[:80]))
                return None
            time.sleep(0.8)

def rpc(method, params, retries=3):
    for i in range(retries + 1):
        try:
            r = requests.post(RPC, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
                              headers={"Content-Type": "application/json"}, timeout=12)
            if r.status_code == 429:
                time.sleep(1.5 * (i + 1)); continue
            j = r.json()
            if "error" in j:
                # a JSON-RPC error (e.g. unknown 'until' signature) won't fix itself on retry
                errors.append("rpc %s: %s" % (method, str(j["error"])[:80]))
                return None
            return j.get("result")
        except Exception as e:
            if i >= retries:
                errors.append("rpc %s: %s" % (method, str(e)[:80]))
                return None
            time.sleep(1.0)
    errors.append("rpc %s: rate limited" % method)
    return None

def fnum(x, d=0.0):
    try:
        return float(x)
    except Exception:
        return d

def now_cet():
    return datetime.now(CET).strftime("%Y-%m-%d %H:%M CET")

def ts_cet(ts):
    return datetime.fromtimestamp(ts, CET).strftime("%d/%m %H:%M CET")

# ---------------- state ----------------
def load_state(use):
    if use and os.path.exists(STATE_PATH):
        try:
            return json.load(open(STATE_PATH))
        except Exception:
            errors.append("state.json corrupt, starting fresh")
    return {"last_sig": {}, "sm_events": [], "alerts": {}, "rug_cache": {}, "runs": 0, "mom_snap": {}, "momentum_alerts": {}}

def save_state(st, use):
    if not use:
        return
    tmp = STATE_PATH + ".tmp"
    json.dump(st, open(tmp, "w"), separators=(",", ":"))
    os.replace(tmp, STATE_PATH)

# ---------------- 1. smart money ----------------
def load_wallets():
    try:
        return json.load(open(WALLETS_PATH))["wallets"]
    except Exception as e:
        errors.append("wallets.json: %s" % e)
        return []

def parse_swap(tx, wallet):
    """Return list of (mint, side, token_delta, sol_delta, quote_spent_desc) for wallet in tx."""
    if not tx or not tx.get("meta") or tx["meta"].get("err"):
        return []
    meta = tx["meta"]
    keys = tx["transaction"]["message"]["accountKeys"]
    keys = [k["pubkey"] if isinstance(k, dict) else k for k in keys]
    sol_delta = 0.0
    if wallet in keys:
        i = keys.index(wallet)
        sol_delta = (meta["postBalances"][i] - meta["preBalances"][i]) / 1e9
    deltas = {}
    for side, arr in (("pre", meta.get("preTokenBalances") or []), ("post", meta.get("postTokenBalances") or [])):
        for b in arr:
            if b.get("owner") != wallet:
                continue
            amt = fnum((b.get("uiTokenAmount") or {}).get("uiAmountString") or (b.get("uiTokenAmount") or {}).get("uiAmount"))
            deltas[b["mint"]] = deltas.get(b["mint"], 0.0) + (amt if side == "post" else -amt)
    quote_out = sum(-v for m, v in deltas.items() if m in QUOTES and v < 0)
    quote_in = sum(v for m, v in deltas.items() if m in QUOTES and v > 0)
    wsol = deltas.get("So11111111111111111111111111111111111111112", 0.0)
    sol_total = sol_delta + wsol
    out = []
    for m, v in deltas.items():
        if m in QUOTES or abs(v) < 1e-9:
            continue
        if v > 0 and (sol_total < -0.002 or quote_out > 0):
            out.append((m, "buy", v, round(sol_total, 4), round(quote_out, 2)))
        elif v < 0 and (sol_total > 0.002 or quote_in > 0):
            out.append((m, "sell", v, round(sol_total, 4), round(quote_in, 2)))
        # token arrives without paying anything -> airdrop/transfer -> ignored
    return out

def smart_money(st):
    wl = load_wallets()
    now = time.time()
    lookback = now - CFG["sm_lookback_min"] * 60
    new_events = []

    def scan_wallet(w):
        addr = w["address"]
        params = {"limit": CFG["sm_sigs"]}
        last = st["last_sig"].get(addr)
        if last:
            params["until"] = last
        sigs = rpc("getSignaturesForAddress", [addr, params])
        if sigs is None and last:
            # the stored 'until' signature is unknown to this RPC -> rescan recent history instead
            sigs = rpc("getSignaturesForAddress", [addr, {"limit": CFG["sm_sigs"]}])
        sigs = sigs or []
        res = {"addr": addr, "newest": sigs[0]["signature"] if sigs else last, "events": []}
        todo = [s for s in sigs if not s.get("err") and (s.get("blockTime") or 0) >= lookback][: CFG["sm_tx_per_wallet"]]
        for s in todo:
            if left() < 15 or time.time() - T0 > SM_BUDGET_S:
                res["newest"] = last  # don't skip unprocessed sigs next time
                break
            tx = rpc("getTransaction", [s["signature"], {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 1}])
            for (m, side, d, sol, usd) in parse_swap(tx, addr):
                res["events"].append({"handle": w["handle"], "wallet": addr, "tier": w.get("tier", 2), "mint": m,
                                      "side": side, "amount": d, "sol": sol, "usd_stable": usd, "ts": s.get("blockTime") or int(now),
                                      "sig": s["signature"]})
        return res

    with cf.ThreadPoolExecutor(max_workers=3) as ex:
        for r in ex.map(scan_wallet, wl):
            if r["newest"]:
                st["last_sig"][r["addr"]] = r["newest"]
            new_events += r["events"]
    seen = {e["sig"] + e["mint"] for e in st["sm_events"]}
    for e in new_events:
        if e["sig"] + e["mint"] not in seen:
            st["sm_events"].append(e)
    st["sm_events"] = [e for e in st["sm_events"] if e["ts"] >= now - 6 * 3600]
    # clusters
    win = now - CFG["sm_window_min"] * 60
    by_mint = {}
    for e in st["sm_events"]:
        if e["side"] == "buy" and e["ts"] >= win:
            by_mint.setdefault(e["mint"], []).append(e)
    signals = {}
    for m, evs in by_mint.items():
        handles = sorted({e["handle"] for e in evs})
        top = any(e["tier"] == 1 for e in evs)
        if len(handles) >= 2:
            signals[m] = {"level": "HIGH", "handles": handles, "first_ts": min(e["ts"] for e in evs)}
        elif top:
            signals[m] = {"level": "LOW", "handles": handles, "first_ts": min(e["ts"] for e in evs)}
        else:
            signals[m] = {"level": "INFO", "handles": handles, "first_ts": min(e["ts"] for e in evs)}
    sells = {}
    for e in st["sm_events"]:
        if e["side"] == "sell" and e["ts"] >= win:
            sells.setdefault(e["mint"], set()).add(e["handle"])
    return signals, new_events, {m: sorted(v) for m, v in sells.items()}, len(wl)

# ---------------- 2. breakout scanner ----------------
def collect_candidates(extra_mints):
    src = {}
    jup = {}
    def add(m, s):
        if m and isinstance(m, str) and 32 <= len(m) <= 44:
            src.setdefault(m, set()).add(s)
    urls = {
        "ds_profiles": "https://api.dexscreener.com/token-profiles/latest/v1",
        "ds_boosts": "https://api.dexscreener.com/token-boosts/latest/v1",
        "ds_boosts_top": "https://api.dexscreener.com/token-boosts/top/v1",
        "jup_trend5m": "https://lite-api.jup.ag/tokens/v2/toptrending/5m?limit=100",
        "jup_trend1h": "https://lite-api.jup.ag/tokens/v2/toptrending/1h?limit=100",
        "jup_traded5m": "https://lite-api.jup.ag/tokens/v2/toptraded/5m?limit=100",
        "jup_recent": "https://lite-api.jup.ag/tokens/v2/recent",
        "gt_trending": "https://api.geckoterminal.com/api/v2/networks/solana/trending_pools?duration=5m",
        "gt_new": "https://api.geckoterminal.com/api/v2/networks/solana/new_pools",
        "pump_live": "https://frontend-api-v3.pump.fun/coins/currently-live?limit=50&offset=0&includeNsfw=false",
    }
    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        res = dict(zip(urls, ex.map(lambda u: get_json(u, timeout=10, retries=0), urls.values())))
    for k in ("ds_profiles", "ds_boosts", "ds_boosts_top"):
        for it in res.get(k) or []:
            if it.get("chainId") == "solana":
                add(it.get("tokenAddress"), k)
    for k in ("jup_trend5m", "jup_trend1h", "jup_traded5m", "jup_recent"):
        for it in res.get(k) or []:
            m = it.get("id")
            add(m, k)
            jup.setdefault(m, it)
    for k in ("gt_trending", "gt_new"):
        for p in ((res.get(k) or {}).get("data") or []):
            bid = (((p.get("relationships") or {}).get("base_token") or {}).get("data") or {}).get("id", "")
            add(bid.replace("solana_", ""), k)
    for it in res.get("pump_live") or []:
        add(it.get("mint"), "pump_live")
    for m in extra_mints:
        add(m, "smart_money")
    for m in list(src):
        if m in QUOTES:
            del src[m]
    ok_sources = [k for k, v in res.items() if v]
    return src, jup, ok_sources

CURVE_DEXES = {"pumpfun", "meteoradbc", "launchlab", "raydium-launchlab", "moonshot", "boop", "bags", "believe",
              "heaven", "virtuals", "daosfun", "timefun", "wenfun"}
PAIR_WORKERS = int(os.environ.get("RADAR_PAIR_WORKERS", "16"))
SM_ILLIQUID_USD = 1_000   # smart-money safeguard: below this (or curve only / no pair) -> datos_incompletos_verificar_manual

def _pliq(p):
    return fnum((p.get("liquidity") or {}).get("usd"))

def _is_curve(p):
    return (p.get("dexId") or "").lower() in CURVE_DEXES

def _as_list(j):
    if isinstance(j, list):
        return j
    if isinstance(j, dict):
        return j.get("pairs") or []
    return []

def select_pools(mint, pairs):
    """Common pair-selection helper (used by metrics -> scanner, lottery score, momentum; and symbol lookup).
    - keeps only Solana pairs where mint is the BASE token (pairs where it is the quote belong to another token);
    - dedupes by pairAddress;
    - drops bonding-curve pairs (pumpfun curve, meteoradbc, launchlab...) when a real AMM pool with liquidity exists;
    - main pool = highest liquidity.usd.
    Returns (ordered_pools, main_pool, total_liquidity_usd)."""
    seen, ps = set(), []
    for p in pairs or []:
        if not isinstance(p, dict) or p.get("chainId") != "solana":
            continue
        if (p.get("baseToken") or {}).get("address") != mint:
            continue
        pa = p.get("pairAddress")
        if pa in seen:
            continue
        seen.add(pa)
        ps.append(p)
    real = [p for p in ps if not _is_curve(p) and _pliq(p) > 0]
    if real:
        ps = [p for p in ps if not _is_curve(p)]
    ps.sort(key=_pliq, reverse=True)
    main = ps[0] if ps else None
    total = sum(_pliq(p) for p in ps)
    return ps, main, total

def _looks_dead(mint, pairs):
    ps, main, total = select_pools(mint, pairs)
    return main is None or _pliq(main) <= 0

def dex_pairs(mints, priority=()):
    """Robust pair lookup (fix 14/12/2026, ORDYNALS bug).
    1) DexScreener tokens/v1/solana (batched, 30 mints) + latest/dex/tokens/<mint> (one mint per call:
       batched, latest/dex/tokens is capped at 30 pairs and silently drops pools), merged.
    2) If a mint still looks dead (no pool with liquidity, or only a bonding curve), also
       token-pairs/v1/solana/<mint>.
    Returns {mint: [pairs]} already filtered through select_pools."""
    mints = list(dict.fromkeys(mints))
    raw = {m: [] for m in mints}
    mset = set(mints)
    chunks = [mints[i:i + 30] for i in range(0, len(mints), 30)]

    def f_v1(ch):
        return _as_list(get_json("https://api.dexscreener.com/tokens/v1/solana/" + ",".join(ch), timeout=12))

    latest_failed = set()
    def f_latest(m):
        if left() < 35:  # keep time for rugcheck: the tokens/v1 batch above already gave most pools
            return m, []
        j = get_json("https://api.dexscreener.com/latest/dex/tokens/" + m, timeout=10, retries=1)
        if j is None:
            latest_failed.add(m)
        return m, _as_list(j)

    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        v1 = list(ex.map(f_v1, chunks))
    for arr in v1:
        for p in arr:
            for side in ("baseToken", "quoteToken"):
                ad = (p.get(side) or {}).get("address")
                if ad in mset:
                    raw[ad].append(p)
    if left() > 20:
        with cf.ThreadPoolExecutor(max_workers=PAIR_WORKERS) as ex:
            for m, arr in ex.map(f_latest, mints):
                raw[m] += arr
    else:
        errors.append("pair lookup: skipped latest/dex/tokens (time budget)")
    # Fallback only where it can add something: latest/dex/tokens failed for that mint, or the mint
    # was bought by a tracked wallet. (Checked 14/12: for mints where latest answered, token-pairs/v1
    # returned exactly the same pairs, 0 of ~1030 dead-looking mints rescued.)
    pri = set(priority)
    dead = [m for m in mints if (m in latest_failed or m in pri) and _looks_dead(m, raw[m])]
    dead.sort(key=lambda m: (m in pri, m in latest_failed), reverse=True)
    n_fb = 0
    if dead:
        def f_tp(m):
            if left() < 14:
                return m, None
            return m, _as_list(get_json("https://api.dexscreener.com/token-pairs/v1/solana/" + m, timeout=10, retries=0))
        with cf.ThreadPoolExecutor(max_workers=PAIR_WORKERS) as ex:
            for m, arr in ex.map(f_tp, dead[:600]):
                if arr is None:
                    continue
                raw[m] += arr
                n_fb += 1
        if n_fb < len(dead):
            errors.append("pair lookup: token-pairs fallback done for %d/%d mints (latest failed or smart money)" % (n_fb, len(dead)))
    out = {}
    for m in mints:
        ps, main, total = select_pools(m, raw[m])
        if ps:
            out[m] = ps
    return out

def metrics(mint, pairs, jupit):
    pairs, main, liq_total = select_pools(mint, pairs)
    if not pairs or main is None:
        return None
    created = [p.get("pairCreatedAt") for p in pairs if p.get("pairCreatedAt")]
    age_h = (time.time() * 1000 - min(created)) / 3.6e6 if created else None
    if jupit and (jupit.get("firstPool") or {}).get("createdAt"):
        try:
            jt = datetime.fromisoformat(jupit["firstPool"]["createdAt"].replace("Z", "+00:00")).timestamp()
            age_h = max(age_h or 0, (time.time() - jt) / 3600)
        except Exception:
            pass
    tx = main.get("txns") or {}
    vol = main.get("volume") or {}
    pc = main.get("priceChange") or {}
    g = lambda d, k: d.get(k) or {}
    m5b, m5s = g(tx, "m5").get("buys", 0), g(tx, "m5").get("sells", 0)
    h1b, h1s = g(tx, "h1").get("buys", 0), g(tx, "h1").get("sells", 0)
    info = main.get("info") or {}
    return dict(
        mint=mint, symbol=(main.get("baseToken") or {}).get("symbol"), name=(main.get("baseToken") or {}).get("name"),
        dex=main.get("dexId"), pair=main.get("pairAddress"), url=main.get("url"),
        age_h=round(age_h, 1) if age_h is not None else None,
        price=fnum(main.get("priceUsd")), mc=fnum(main.get("marketCap") or main.get("fdv")),
        liq=fnum((main.get("liquidity") or {}).get("usd")), liq_total=round(liq_total), n_pools=len(pairs),
        curve_only=_is_curve(main),
        v5=fnum(vol.get("m5")), v1h=fnum(vol.get("h1")), v6h=fnum(vol.get("h6")), v24=fnum(vol.get("h24")),
        m5b=m5b, m5s=m5s, h1b=h1b, h1s=h1s,
        pc5=fnum(pc.get("m5")), pc1h=fnum(pc.get("h1")), pc6h=fnum(pc.get("h6")), pc24=fnum(pc.get("h24")),
        socials=len(info.get("socials") or []) + len(info.get("websites") or []),
        jup=dict(organic=fnum(jupit.get("organicScore")), holders=jupit.get("holderCount"),
                 traders5m=(jupit.get("stats5m") or {}).get("numTraders"),
                 netbuyers5m=(jupit.get("stats5m") or {}).get("numNetBuyers"),
                 holderchg1h=(jupit.get("stats1h") or {}).get("holderChange"),
                 liqchg5m=(jupit.get("stats5m") or {}).get("liquidityChange"),
                 liqchg1h=(jupit.get("stats1h") or {}).get("liquidityChange"),
                 top_holders_pct=(jupit.get("audit") or {}).get("topHoldersPercentage"),
                 dev_pct=(jupit.get("audit") or {}).get("devBalancePercentage"),
                 bot_holders_pct=(jupit.get("audit") or {}).get("botHoldersPercentage")) if jupit else None,
    )

def surge_check(x, relaxed=False):
    """Return (passes, reasons_failed, derived)."""
    fails = []
    m5t = x["m5b"] + x["m5s"]; h1t = x["h1b"] + x["h1s"]
    acc5 = (x["v5"] * 12) / max(x["v1h"], 1)
    acc1 = (x["v1h"] * 6) / max(x["v6h"], 1)
    txg = (m5t * 12) / max(h1t, 1)
    br5 = x["m5b"] / max(m5t, 1); br1 = x["h1b"] / max(h1t, 1)
    d = dict(acc5=round(acc5, 2), acc1=round(acc1, 2), txg=round(txg, 2), br5=round(br5, 2), br1=round(br1, 2), m5t=m5t)
    if not relaxed:
        if x["age_h"] is None or x["age_h"] > CFG["max_age_h"]: fails.append("age")
        if not (CFG["min_mc"] <= x["mc"] <= CFG["max_mc"]): fails.append("mc")
    if x["liq"] < CFG["min_liq"]: fails.append("liq")
    if m5t < CFG["min_m5_txns"] or x["v5"] < CFG["min_m5_vol"]: fails.append("m5_activity")
    if acc5 < CFG["accel_5m"] and acc1 < CFG["accel_1h"]: fails.append("no_volume_spike")
    if br5 < CFG["min_buy_ratio_m5"] or br1 < CFG["min_buy_ratio_h1"]: fails.append("sells_dominate")
    if txg < 1.2 and acc1 < CFG["accel_1h"]: fails.append("tx_not_growing")
    if x["pc5"] <= 0 and x["pc1h"] <= 5: fails.append("price_not_up")
    if x["pc24"] > CFG["max_h24_change"] or x["pc1h"] > CFG["max_h1_change"]: fails.append("parabolic")
    return (not fails), fails, d

# ---------------- 3. RugCheck filter ----------------
def rug_eval(mint, st, main_pair=None):
    c = st["rug_cache"].get(mint)
    if c and "penalties" in c["r"] and time.time() - c["t"] < 1800 and c["r"].get("lp_main_pair") == main_pair:
        return c["r"]
    rep = get_json("https://api.rugcheck.xyz/v1/tokens/%s/report" % mint, timeout=15, retries=1)
    if not rep:
        return {"ok": None, "reject": ["rugcheck_unavailable"], "flags": [], "info": {}}
    reject, flags, pen = [], [], []
    def F(txt, pts):
        flags.append(txt); pen.append([txt, pts])
    tok = rep.get("token") or {}
    supply = fnum(tok.get("supply")) or 1
    if rep.get("mintAuthority") or tok.get("mintAuthority"): reject.append("mint_authority")
    if rep.get("freezeAuthority") or tok.get("freezeAuthority"): reject.append("freeze_authority")
    tf = rep.get("transferFee") or {}
    tf_auth = tf.get("authority")
    if rep.get("tokenProgram", "").startswith("TokenzQd") and tf_auth and tf_auth not in BURN:
        reject.append("token2022_fee_modifiable(%.1f%%)" % fnum(tf.get("pct")))
    elif fnum(tf.get("pct")) > 0:
        F("⚠️ fee fija de transferencia %.1f %% (no modificable)" % fnum(tf.get("pct")), int(min(20, 5 + fnum(tf.get("pct")) * 3)))
    ext = rep.get("token_extensions") or {}
    if not isinstance(ext, dict): ext = {}
    if ext.get("permanentDelegate"): F("⚠️ permanent delegate (pueden mover/quemar tus tokens)", 25)
    if ext.get("nonTransferable"): reject.append("unsellable:non_transferable")
    if ext.get("pausableConfig"): F("⚠️ token pausable (pueden congelar transferencias)", 20)
    das = json.dumps(ext.get("defaultAccountState") or "").lower()
    if "frozen" in das: reject.append("freeze:default_account_frozen")
    tfc = ext.get("transferFeeConfig")
    if tfc:
        a1 = tfc.get("transferFeeConfigAuthority") or tfc.get("authority")
        if a1 and a1 not in BURN: reject.append("token2022_fee_modifiable")
    th = ext.get("transferHook")
    if th and (th.get("programId") if isinstance(th, dict) else th): reject.append("transfer_hook")
    if rep.get("rugged"): F("⚠️ RugCheck lo marca como RUGGED", 40)
    risks = rep.get("risks") or []
    rnames = [r.get("name", "") for r in risks]
    for r in risks:
        n = (r.get("name") or "").lower()
        if any(k in n for k in ("honeypot", "not sellable", "unsellable", "cannot sell", "freeze")):
            reject.append("risk:" + r.get("name"))
    known = rep.get("knownAccounts") or {}
    excl = set(BURN)
    for a, v in known.items():
        if (v or {}).get("type") in ("AMM", "LOCKER"):
            excl.add(a)
    for mk in rep.get("markets") or []:
        for k in ("pubkey", "liquidityA", "liquidityB", "liquidityAAccount", "liquidityBAccount"):
            v = mk.get(k)
            if isinstance(v, str): excl.add(v)
    holders = [h for h in (rep.get("topHolders") or []) if h.get("owner") not in excl and h.get("address") not in excl]
    top1 = max([fnum(h.get("pct")) for h in holders] or [0])
    top10 = sum(fnum(h.get("pct")) for h in holders[:10])
    if top1 > 20: F("⚠️ top holder %.0f %%" % top1, int(min(25, 8 + (top1 - 20) * 0.8)))
    nets = rep.get("insiderNetworks") or []
    ins_tot = sum(fnum(n.get("currentHolding", n.get("tokenAmount"))) for n in nets if (n.get("size") or 0) >= 2) / supply * 100
    ins_max = max([fnum(n.get("currentHolding", n.get("tokenAmount"))) / supply * 100 for n in nets] or [0])
    if ins_tot > 15: F("⚠️ insiders %.0f %% (cluster mayor %.0f %%)" % (ins_tot, ins_max), int(min(25, 8 + (ins_tot - 15) * 0.6)))
    lp_pct = None
    mk = rep.get("markets") or []
    lp_pool = None
    if mk:
        # LP lock of the same main pool the radar selected on DexScreener (select_pools), if RugCheck lists it;
        # otherwise the largest market, skipping bonding-curve markets when a real pool exists.
        best = next((m for m in mk if main_pair and m.get("pubkey") == main_pair), None)
        lp_pool = "dex_main" if best else "rugcheck_largest"
        if best is None:
            curve_types = ("dbc", "pump_fun", "launchlab", "moonshot", "boop", "bonding")
            is_curve_mk = lambda m: any(k in (m.get("marketType") or "").lower() for k in curve_types) and "amm" not in (m.get("marketType") or "").lower()
            real_mk = [m for m in mk if not is_curve_mk(m)]
            best = max(real_mk or mk, key=lambda m: fnum((m.get("lp") or {}).get("lpLockedUSD")) + fnum((m.get("lp") or {}).get("quoteUSD")))
        lp_pct = fnum((best.get("lp") or {}).get("lpLockedPct"), None)
        mtype = best.get("marketType", "")
        if lp_pct is not None and lp_pct < 90:
            F("⚠️ LP desbloqueada (%.0f %% bloqueada, %s)" % (lp_pct, mtype), 10)
    else:
        F("sin pool AMM (bonding curve?)", 4)
    if (rep.get("tokenMeta") or {}).get("mutable"): F("metadata mutable", 3)
    if top10 > 35: F("top10 %.0f %%" % top10, 6)
    if 5 < ins_tot <= 15: F("insiders %.0f %%" % ins_tot, 5)
    if any("creator" in n.lower() and "rug" in n.lower() for n in rnames): F("⚠️ creador con historial de rugs", 8)
    out = {"ok": not reject, "reject": reject, "flags": flags, "penalties": pen,
           "info": {"score_norm": rep.get("score_normalised"), "top1": round(top1, 1), "top10": round(top10, 1),
                    "insiders_pct": round(ins_tot, 1), "insider_max_net_pct": round(ins_max, 1),
                    "insider_wallets": rep.get("graphInsidersDetected"), "lp_locked_pct": lp_pct,
                    "lp_pool": lp_pool, "lp_market": (best.get("pubkey") if mk else None),
                    "holders": rep.get("totalHolders"), "launchpad": (rep.get("launchpad") or {}).get("name") if isinstance(rep.get("launchpad"), dict) else rep.get("launchpad"),
                    "risks": rnames[:6]}}
    out["lp_main_pair"] = main_pair
    st["rug_cache"][mint] = {"t": time.time(), "r": out}
    return out

# ---------------- 4. lottery score ----------------
def lottery_score(x, d, rug, sm):
    s, why = 0, []
    # surge strength 0-30
    sp = min(15, max(0, (d["acc5"] - 1) * 6)) + min(15, max(0, (d["acc1"] - 1) * 5))
    s += sp; why.append("surge %+d (vol5m x%.1f, vol1h x%.1f)" % (sp, d["acc5"], d["acc1"]))
    # buy pressure 0-20
    bp = min(12, max(0, (d["br5"] - 0.5) * 60)) + min(8, max(0, (d["br1"] - 0.5) * 40))
    s += bp; why.append("compras %+d (5m %d%%, 1h %d%%)" % (bp, d["br5"] * 100, d["br1"] * 100))
    # participation 0-15
    pt = min(8, d["m5t"] / 10)
    j = x.get("jup") or {}
    if j.get("traders5m"): pt += min(4, j["traders5m"] / 25)
    if j.get("holderchg1h") and j["holderchg1h"] > 0: pt += min(3, j["holderchg1h"])
    pt = min(15, pt); s += pt; why.append("participacion %+d (%d tx/5m)" % (pt, d["m5t"]))
    # early-ness 0-10
    e = 0
    if 50_000 <= x["mc"] <= 500_000: e += 6
    elif x["mc"] <= 1_000_000: e += 3
    if x["pc24"] < 400: e += 4
    elif x["pc24"] < 1000: e += 2
    s += e; why.append("temprano %+d (MC %s, 24h %+.0f%%)" % (e, kfmt(x["mc"]), x["pc24"]))
    # liquidity 0-10
    lr = x["liq"] / max(x["mc"], 1)
    l = (5 if x["liq"] >= 30_000 else 2) + (5 if lr >= 0.12 else 2 if lr >= 0.06 else 0)
    s += l; why.append("liquidez %+d (%s, %.0f%% del MC)" % (l, kfmt(x["liq"]), lr * 100))
    # smart money 0-20
    if sm:
        b = 20 if sm["level"] == "HIGH" else 10 if sm["level"] == "LOW" else 6
        s += b; why.append("smart money %+d (%s)" % (b, ", ".join(sm["handles"])))
    if x["socials"]:
        s += 3; why.append("socials +3")
    # penalties
    tot = sum(p for _, p in rug.get("penalties", []))
    cap = CFG["max_contract_penalty"]
    for f, p in rug.get("penalties", []):
        why.append("%s -%d" % (f, p))
    if tot:
        s -= min(tot, cap)
        if tot > cap: why.append("penalizacion contrato limitada a -%d (total %d)" % (cap, tot))
    if j.get("organic") is not None and j.get("organic") < 20 and j.get("holders"):
        s -= 5; why.append("organic score bajo (%.0f) -5" % j["organic"])
    if j.get("bot_holders_pct") and fnum(j["bot_holders_pct"]) > 30:
        s -= 5; why.append("bots %.0f%% -5" % fnum(j["bot_holders_pct"]))
    return max(0, min(100, int(round(s)))), why

def strong_surge(d):
    return d["acc5"] >= CFG["strong_acc5"] or d["acc1"] >= CFG["strong_acc1"]

def kfmt(v):
    v = fnum(v)
    return "$%.2fM" % (v / 1e6) if v >= 1e6 else "$%.0fK" % (v / 1e3)

def plan(x):
    p = x["price"]
    return {"entrada": "~5 USD (bolsa loteria, minimo por comisiones)", "precio_ref": p,
            "vender_50pct_en": round(p * 2, 12), "stop": round(p * 0.70, 12),
            "nota": "Riesgo extremo: asume perder el 100%. Stop -30% o mas cerrado; vender la mitad a 2x. Solo con OK explicito de Paddy."}

# ---------------- 5. momentum (bolsa loteria) ----------------
def momentum_market_check(x, prev):
    """Market-side momentum conditions (no RugCheck). prev = snapshot from the previous run or None.
    Returns (ok, fails, info)."""
    fails, info = [], {}
    now = time.time()
    m5t = x["m5b"] + x["m5s"]; h1t = x["h1b"] + x["h1s"]
    if not (CFG["mom_min_mc"] <= x["mc"] <= CFG["mom_max_mc"]): fails.append("mc_fuera_banda")
    if x["liq"] < CFG["mom_min_liq"]: fails.append("liq_baja")
    # breaking highs with volume
    if x["pc5"] < CFG["mom_min_pc5"]: fails.append("5m_no_sube")
    if x["pc1h"] < CFG["mom_min_pc1h"]: fails.append("1h_no_sube")
    hi_prev = prev.get("hi_price") if prev and now - prev.get("t", 0) < CFG["mom_keep_min"] * 60 else None
    hi = max(hi_prev or 0, x["price"])
    info["hi_price"] = hi
    info["near_high_pct"] = round(x["price"] / hi * 100, 1) if hi else None
    info["high_basis"] = "maximo visto por el radar" if hi_prev else "sin historial previo (primera vez visto)"
    if hi and x["price"] < hi * CFG["mom_near_high"]: fails.append("lejos_del_maximo")
    # volume: 5m vs average 5m over the token's life within the last hour
    # ritmo de 5m llevado a 1h (x12) frente al volumen de 1h, igual que el escaner de explosiones.
    # No se ajusta por edad: en un token de <1h el propio pump infla la "media" y lo penalizaria.
    vr = x["v5"] * 12 / max(x["v1h"], 1)
    info["vol_ratio"] = round(vr, 2)
    if m5t < CFG["mom_min_tx5"] or vr < CFG["mom_vol_ratio"]: fails.append("volumen_5m_no_destaca")
    # buyers > sellers (DexScreener tx counts; Jupiter numNetBuyers if available)
    if not (x["m5b"] > x["m5s"] and x["h1b"] > x["h1s"]): fails.append("ventas>=compras")
    j = x.get("jup") or {}
    nb = j.get("netbuyers5m")
    info["netbuyers5m"] = nb
    if nb is not None and fnum(nb) < 0: fails.append("net_sellers_jup")
    # liquidity rising
    liq_ok, basis = False, None
    if prev and 60 <= now - prev.get("t", 0) <= 30 * 60:
        pl, pm = prev.get("liq") or 0, prev.get("mc") or 0
        info["liq_prev"] = round(pl); info["mc_prev"] = round(pm)
        if pl and x["liq"] >= pl * 1.02:
            liq_ok, basis = True, "liquidez +%.0f %% vs ejecucion anterior" % ((x["liq"] / pl - 1) * 100)
        elif pl and pm and x["liq"] >= pl * 0.90 and x["mc"] >= pm * 1.05:
            liq_ok, basis = True, "liquidez estable (%.0f %%) mientras el MC sube +%.0f %%" % (x["liq"] / pl * 100, (x["mc"] / pm - 1) * 100)
        else:
            basis = "liquidez no sube vs ejecucion anterior"
    else:
        lc5, lc1 = j.get("liqchg5m"), j.get("liqchg1h")
        if lc5 is not None or lc1 is not None:
            if fnum(lc5) > 0 or fnum(lc1) > 0:
                liq_ok, basis = True, "liquidez Jupiter 5m %+.0f %% / 1h %+.0f %%" % (fnum(lc5), fnum(lc1))
            else:
                basis = "liquidez Jupiter no sube"
        elif x["mc"] and x["liq"] / x["mc"] >= 0.08 and x["pc1h"] > 0:
            liq_ok, basis = True, "sin historial: liquidez %.0f %% del MC y precio al alza" % (x["liq"] / x["mc"] * 100)
        else:
            basis = "sin historial de liquidez"
    info["liq_basis"] = basis
    if not liq_ok: fails.append("liquidez_no_sube")
    return (not fails), fails, info

def momentum_scan(allm, st, results, use_state):
    """Evaluate momentum on every token seen; returns (new_momentum_alerts, evaluated_count)."""
    now = time.time()
    snap = st.setdefault("mom_snap", {})
    mal = st.setdefault("momentum_alerts", {})
    checked = {r["mint"]: r["rug"] for r in results}
    cands = []
    n_eval = 0
    for m, x in allm.items():
        prev = snap.get(m)
        if not (CFG["mom_min_mc"] * 0.5 <= x["mc"] <= CFG["mom_max_mc"] * 1.5):
            continue
        n_eval += 1
        ok, fails, info = momentum_market_check(x, prev)
        if ok:
            cands.append((x, info))
    # rank by 5m strength, limit rugchecks
    cands.sort(key=lambda t: t[0]["pc5"] + t[1]["vol_ratio"] * 10, reverse=True)
    out, fetched = [], 0
    for x, info in cands:
        m = x["mint"]
        rug = checked.get(m)
        if rug is None:
            if fetched >= CFG["mom_rug_max"] or left() < 8:
                continue
            rug = rug_eval(m, st, x.get("pair")); fetched += 1
        if rug.get("ok") is not True:
            continue  # hard reject or RugCheck unavailable -> cannot confirm clean contract
        flags = list(rug.get("flags", []))
        if any("RUGGED" in f for f in flags):
            continue  # rugged counts as not clean for momentum
        prev_a = mal.get(m)
        if prev_a and x["mc"] <= prev_a.get("mc", 0) * CFG["mom_realert_mc"]:
            continue  # already alerted, MC not >50 % higher
        j = x.get("jup") or {}
        reason = ("Momentum: 5m %+.0f %%, 1h %+.0f %%, precio al %.0f %% del maximo (%s); vol5m x%.1f su media; "
                  "compras/ventas 5m %d/%d, 1h %d/%d%s; liq %s (%s); contrato sin rechazos duros%s" % (
                      x["pc5"], x["pc1h"], info.get("near_high_pct") or 0, info["high_basis"], info["vol_ratio"],
                      x["m5b"], x["m5s"], x["h1b"], x["h1s"],
                      (", net buyers 5m Jupiter %+d" % int(fnum(j.get("netbuyers5m")))) if j.get("netbuyers5m") is not None else "",
                      kfmt(x["liq"]), info.get("liq_basis"),
                      (" pero con flags: " + ", ".join(flags)) if flags else ""))
        if prev_a:
            reason += "; re-alerta: MC +%.0f %% desde la alerta anterior" % ((x["mc"] / prev_a["mc"] - 1) * 100)
        out.append({"mint": m, "symbol": x["symbol"], "name": x["name"], "mc": round(x["mc"]), "liq": round(x["liq"]), "liq_total": x.get("liq_total"),
                    "pair": x.get("pair"), "price": x["price"], "age_h": x["age_h"],
                    "chg": {"m5": x["pc5"], "h1": x["pc1h"]}, "m5_change": x["pc5"], "h1_change": x["pc1h"],
                    "buys_sells": {"m5": "%d/%d" % (x["m5b"], x["m5s"]), "h1": "%d/%d" % (x["h1b"], x["h1s"]),
                                   "basis": "DexScreener nº de transacciones compra/venta",
                                   "jup_netbuyers5m": j.get("netbuyers5m")},
                    "vol_ratio_5m": info["vol_ratio"], "near_high_pct": info.get("near_high_pct"),
                    "liq_basis": info.get("liq_basis"),
                    "flags": flags, "warnings": [f for f in flags if f.startswith("⚠️")],
                    "url": x["url"], "reason": reason, "plan": plan(x)})
        mal[m] = {"t": now, "mc": x["mc"], "sym": x["symbol"]}
    # update snapshots (after evaluation so comparison is vs previous run)
    for m, x in allm.items():
        prev = snap.get(m) or {}
        hi = max(prev.get("hi_price") or 0, x["price"]) if prev and now - prev.get("t", 0) < CFG["mom_keep_min"] * 60 else x["price"]
        snap[m] = {"t": now, "liq": x["liq"], "mc": x["mc"], "price": x["price"], "hi_price": hi}
    for m in [m for m, v in snap.items() if now - v.get("t", 0) > CFG["mom_keep_min"] * 60]:
        del snap[m]
    for m in [m for m, v in mal.items() if now - v.get("t", 0) > 24 * 3600]:
        del mal[m]
    return out, n_eval

# ---------------- main ----------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--format", choices=["json", "text"], default="json")
    ap.add_argument("--no-smart", action="store_true")
    ap.add_argument("--no-state", action="store_true")
    ap.add_argument("--all", action="store_true", help="include near-misses in output")
    a = ap.parse_args()
    use_state = not a.no_state
    st = load_state(use_state)
    st["runs"] = st.get("runs", 0) + 1
    st["rug_cache"] = {k: v for k, v in st.get("rug_cache", {}).items() if time.time() - v["t"] < 3600}

    sm_signals, sm_new, sm_sells, n_wallets = ({}, [], {}, 0)
    with cf.ThreadPoolExecutor(max_workers=2) as ex:
        fut_sm = None if a.no_smart else ex.submit(smart_money, st)
        fut_c = ex.submit(collect_candidates, [])
        src, jup, ok_sources = fut_c.result()
        if fut_sm:
            sm_signals, sm_new, sm_sells, n_wallets = fut_sm.result()
    for m in sm_signals:
        src.setdefault(m, set()).add("smart_money")
    if use_state:
        for m, v in (st.get("mom_snap") or {}).items():
            if m not in src and time.time() - v.get("t", 0) < CFG["mom_keep_min"] * 60:
                src.setdefault(m, set()).add("mom_rescan")
    pairs = dex_pairs(src.keys(), priority=list(sm_signals.keys()))
    allm = {}
    passed, near = [], []
    for m, ps in pairs.items():
        x = metrics(m, ps, jup.get(m))
        if not x:
            continue
        allm[m] = x
        sm = sm_signals.get(m)
        ok, fails, d = surge_check(x, relaxed=bool(sm))
        x["src"] = sorted(src.get(m, []))
        if ok or (sm and sm["level"] in ("HIGH", "LOW") and x["liq"] >= CFG["min_liq"]):
            passed.append((x, d, sm, fails))
        elif len(fails) <= 2 and "age" not in fails and "mc" not in fails:
            near.append({"symbol": x["symbol"], "mint": m, "mc": kfmt(x["mc"]), "falla": fails})
    passed.sort(key=lambda t: (t[2] is not None, t[1]["acc5"] + t[1]["acc1"] + t[1]["br5"] * 3), reverse=True)
    results = []
    for x, d, sm, fails in passed[: CFG["rug_max"]]:
        if left() < 6:
            errors.append("time budget hit before rugcheck of all candidates"); break
        rug = rug_eval(x["mint"], st, x.get("pair"))
        score, why = lottery_score(x, d, rug, sm)
        results.append({"symbol": x["symbol"], "name": x["name"], "mint": x["mint"], "url": x["url"],
                        "flags": rug.get("flags", []), "warnings": [f for f in rug.get("flags", []) if f.startswith("⚠️")],
                        "age_h": x["age_h"], "mc": round(x["mc"]), "liq": round(x["liq"]), "liq_total": x.get("liq_total"),
                        "pair": x.get("pair"), "dex": x.get("dex"), "price": x["price"],
                        "chg": {"5m": x["pc5"], "1h": x["pc1h"], "24h": x["pc24"]},
                        "tx5m": "%d/%d" % (x["m5b"], x["m5s"]), "tx1h": "%d/%d" % (x["h1b"], x["h1s"]),
                        "metrics": d, "smart_money": sm, "smart_sells": sm_sells.get(x["mint"]),
                        "surge_fails": fails or None, "sources": x["src"],
                        "rug": rug, "score": score if rug.get("ok") else 0, "raw_score": score, "why": why,
                        "status": ("REJECT" if rug.get("ok") is False else "NO_RUGCHECK" if rug.get("ok") is None
                                   else "ALERT" if (score >= CFG["alert_score"] or strong_surge(d)) else "WATCH" if score >= CFG["watch_score"] else "LOW"),
                        "strong_surge": strong_surge(d),
                        "plan": plan(x) if rug.get("ok") and (score >= CFG["watch_score"] or strong_surge(d)) else None})
    results.sort(key=lambda r: r["score"], reverse=True)
    # dedupe alerts
    now = time.time()
    new_alerts = []
    for r in results:
        if r["status"] != "ALERT":
            continue
        prev = st["alerts"].get(r["mint"])
        if not prev or now - prev["t"] > CFG["realert_hours"] * 3600 or r["score"] >= prev["score"] + 10:
            new_alerts.append(r["mint"]); st["alerts"][r["mint"]] = {"t": now, "score": r["score"], "sym": r["symbol"]}
    sm_alerts = []
    def sm_liquidity_info(m):
        """Liquidity status of a smart-money mint after the robust pair lookup."""
        x = allm.get(m)
        if x is None:
            return True, {"mc": None, "liq": 0, "liq_total": 0, "pair": None, "dex": None}
        # "illiquid" = no pool with real liquidity / still only on a bonding curve (data missing),
        # not merely below the scanner's 15K liquidity filter.
        illiquid = x["liq"] < SM_ILLIQUID_USD or bool(x.get("curve_only"))
        return illiquid, {"mc": round(x["mc"]), "liq": round(x["liq"]), "liq_total": x.get("liq_total"),
                          "pair": x.get("pair"), "dex": x.get("dex")}
    for m, sig in sm_signals.items():
        illiquid, li = sm_liquidity_info(m)
        # HIGH/LOW always; INFO only if it still looks illiquid (safeguard: never drop it silently)
        if sig["level"] not in ("HIGH", "LOW") and not illiquid:
            continue
        key = "sm:" + m
        prev = st["alerts"].get(key)
        if not prev or set(sig["handles"]) - set(prev.get("handles", [])) or (illiquid and not prev.get("incomplete")):
            ps, main, _ = select_pools(m, pairs.get(m, []))
            sym = ((main or {}).get("baseToken") or {}).get("symbol")
            rr = next((r for r in results if r["mint"] == m), None)
            ent = {"mint": m, "symbol": sym, **sig, "first": ts_cet(sig["first_ts"]),
                   "radar_status": rr["status"] if rr else "not_scored", "score": rr["score"] if rr else None,
                   "reject": rr["rug"].get("reject") if rr else None,
                   "flags": rr["flags"] if rr else None, "warnings": rr["warnings"] if rr else None,
                   **li}
            if illiquid:
                ent["datos_incompletos_verificar_manual"] = True
                ent["aviso"] = ("⚠️ datos_incompletos_verificar_manual: compra de smart money en %s pero el token sigue "
                                "pareciendo sin liquidez (liq %s, dex %s) tras consultar todos los pools. "
                                "NO descartar sin comprobarlo a mano en DexScreener." % (m, li["liq"], li["dex"]))
                ent["flags"] = list(ent["flags"] or []) + ["⚠️ datos_incompletos_verificar_manual"]
                ent["warnings"] = list(ent["warnings"] or []) + ["⚠️ datos_incompletos_verificar_manual"]
            sm_alerts.append(ent)
            st["alerts"][key] = {"t": now, "handles": sig["handles"], "score": 0,
                                 "incomplete": bool(illiquid or (prev or {}).get("incomplete"))}
    try:
        momentum, mom_eval = momentum_scan(allm, st, results, use_state)
    except Exception as e:
        momentum, mom_eval = [], 0
        errors.append("momentum: %s" % str(e)[:100])
    st["alerts"] = {k: v for k, v in st["alerts"].items() if now - v["t"] < 48 * 3600}
    save_state(st, use_state)
    out = {"run_at": now_cet(), "elapsed_s": round(time.time() - T0, 1), "sources_ok": ok_sources,
           "candidates_seen": len(src), "with_pairs": len(pairs), "passed_surge": len(passed),
           "wallets_tracked": n_wallets, "smart_money_new_txs": len(sm_new),
           "new_alerts": [r for r in results if r["mint"] in new_alerts],
           "smart_money_alerts": sm_alerts,
           "momentum": momentum,
           "smart_money_recent": [{"h": e["handle"], "side": e["side"], "mint": e["mint"], "usd": e.get("usd_stable"), "sol": e["sol"], "at": ts_cet(e["ts"])} for e in sorted(st["sm_events"], key=lambda e: -e["ts"])[:8]],
           "results": [{k: r[k] for k in ("symbol", "mint", "status", "score", "raw_score", "mc", "liq", "liq_total", "age_h", "chg", "tx5m", "smart_money")} | {"reject": r["rug"].get("reject"), "flags": r["rug"].get("flags")} for r in results],
           "errors": errors[:8],
           "disclaimer": "Bolsa loteria: riesgo extremo, la mayoria va a cero. No es consejo financiero. No se ejecuta nada sin OK de Paddy."}
    if a.all:
        out["near_misses"] = near[:10]
        out["results_full"] = results
    if a.format == "json":
        print(json.dumps(out, ensure_ascii=False, separators=(",", ":"), default=str))
    else:
        print(render_text(out, results))

def render_text(out, results):
    L = ["Radar %s | %ss | %d tokens vistos, %d pasan surge, %d wallets" % (out["run_at"], out["elapsed_s"], out["candidates_seen"], out["passed_surge"], out["wallets_tracked"])]
    for s in out["smart_money_alerts"]:
        if s.get("datos_incompletos_verificar_manual"):
            L.append(s["aviso"])
        L.append("SMART MONEY %s: %s (%s) compran %s desde %s -> radar: %s %s" % (s["level"], s.get("symbol") or "?", s["mint"], ", ".join(s["handles"]), s["first"], s.get("radar_status"), ",".join(s.get("reject") or []) + " " + " ".join(s.get("warnings") or [])))
    for r in out["new_alerts"]:
        L.append("ALERTA %s score %d | MC %s liq %s edad %sh | 5m %+.0f%% 1h %+.0f%% | tx5m %s" % (r["symbol"], r["score"], kfmt(r["mc"]), kfmt(r["liq"]), r["age_h"], r["chg"]["5m"], r["chg"]["1h"], r["tx5m"]))
        L.append("  " + "; ".join(r["why"]))
        L.append("  flags: %s | %s" % (", ".join(r["flags"]) or "-", r["url"]))
        p = r["plan"]; L.append("  Plan: ~5 USD, vender 50%% a %.8g, stop %.8g (-30%%)" % (p["vender_50pct_en"], p["stop"]))
    for r in out.get("momentum", []):
        L.append("MOMENTUM %s | MC %s liq %s | 5m %+.0f%% 1h %+.0f%% | tx5m %s" % (r["symbol"], kfmt(r["mc"]), kfmt(r["liq"]), r["m5_change"], r["h1_change"], r["buys_sells"]["m5"]))
        L.append("  " + r["reason"])
        L.append("  flags: %s | %s" % (", ".join(r["flags"]) or "-", r["url"]))
    for r in results:
        if r["mint"] in out["new_alerts"] or any(r["mint"] == x["mint"] for x in out["new_alerts"]):
            continue
        L.append("- %s %s score %d/%d MC %s %s" % (r["symbol"], r["status"], r["score"], r["raw_score"], kfmt(r["mc"]), ("RECHAZO: " + ",".join(r["rug"]["reject"])) if r["rug"].get("reject") else " ".join(r["warnings"])))
    if out["errors"]:
        L.append("errores: " + " | ".join(out["errors"]))
    L.append(out["disclaimer"])
    return "\n".join(L)

if __name__ == "__main__":
    main()
