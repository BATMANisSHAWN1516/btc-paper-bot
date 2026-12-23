#!/usr/bin/env python3
"""
BTC 15-minute PAPER-TRADING bot.  No real money.  No orders.  No API keys.

It only READS public prices:
  - BTC price + 1-minute candles from Coinbase (public)
  - Contract prices for BTC "up in the next 15 min" markets from
    Kalshi (public market data) and Polymarket (public market data)

Every few seconds it applies the rules from the conditions list and, when they
all pass, it writes down the trade it WOULD have made.  After each 15-minute
window closes it checks who won and updates a simulated bankroll.

Rules (from the conditions list / fair-value calculator):
  fair value  = Phi( cushion / (sigma * sqrt(minutes_left)) )
  sigma       = typical 1-minute BTC move, from the last 60 one-minute candles
  enter only with 2-6 minutes left and a cushion over $25
  buy the favoured side only if its price is at least 8c under fair value
  one buy per window per venue, stake 3% of the simulated bankroll, hold to the end
  stop for the night at -10% of the bankroll the night started with
Also logged separately: the "both sides under 45c" pair idea.
"""
import csv, json, math, os, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

CFG = {
    "start_bankroll": 500,
    "stake_pct": 0.03,
    # Extra pretend accounts that copy every trade with a different bet size.
    # Account name = venue + suffix.  "" is the main 3% account.
    "accounts": {"": 0.03, "-6pct": 0.06, "-double": 0.03, "-safe": 0.03, "-careful": 0.03, "-mix": 0.03, "-calib": 0.03, "-real": 0.03, "-fast": 0.03},
    # Daily challenge: start each day (Eastern time) with $10, go all-in on every
    # trade, stop for the day at $37.70 (an hour's wage of profit) or when broke.
    "challenge": {"start": 10.0, "target": 37.70, "confirm_quotes": True,
                  # v2.2: sell the challenge's contract early if it can only be sold for
                  # half (or less) of what it paid.  False = old behaviour (hold to the end).
                  "sell_at_half": False},   # v2.13: hold to the end (Shawn, Dec 17). Undo: True
    # --- Fix added 2026-12-13 after the 7:15 AM loss (see CHANGELOG.md) ---
    # Use the average BTC price over the last N seconds instead of the latest tick,
    # matching how Kalshi settles on a 60-second average.  0 = old behaviour.
    "smooth_seconds": 0,   # v2.1: averaging turned off (it skipped too many good trades)
    # Skip "discounts" bigger than this: they usually mean bad data, not a bargain.
    # None = old behaviour (no cap).
    "max_edge": 0.25,
    "min_left": 2.0, "max_left": 6.0,
    "min_cushion": 25.0,
    "min_edge": 0.08,
    "stop_on_realized": True,
    # v2.9: "-double" = a third 3% account that sells as soon as it can sell for 2x what it paid
    # (or 99c, whichever is lower) instead of holding to the end. Starts fresh at $400.
    "fresh_accounts": ["-double", "-safe", "-careful", "-mix", "-calib", "-real", "-fast"],
    # v2.15: "-real" = 3% hold account that copies the main 8c signal but only "fills" if, on the next
    # price check a few seconds later, the price is still within real_room of our price, the discount is
    # still at least real_min_edge, and only as many contracts as are really for sale. Undo: remove "-real".
    "real_delay_s": 1, "real_room": 0.02, "real_min_edge": 0.06,
    # v2.18: "-fast" = same fill rules as "-real" (room 2c, discount still 6c+, depth-capped) but checked
    # straight away: the moment the signal fires it re-reads BTC and that one order book at the same time
    # (like sending the order instantly) instead of waiting for the next price check. Undo: remove "-fast".
    "fast_room": 0.02, "fast_min_edge": 0.06,
    # v2.18: fetch BTC, Kalshi and Polymarket at the same time instead of one after another, and only
    # read order books for markets closing within 15 min, so each price check is fresher. Undo: False.
    "parallel_fetch": True, "list_cache_s": 20,
    # v2.18b: one-time repair. The 8:16 AM Dec 23 run started from a 2-hour-old copy of the results (a queued
    # backup run), so the 2:25 AM win was dropped from every balance that took it. Added back once at startup.
    "adjust_once": {"id": "2026-12-23 stale-start fix", "add": {
        "kalshi": 4.36, "kalshi-6pct": 8.73, "kalshi-safe": 4.15, "kalshi-double": 4.17, "kalshi-fast": 4.13,
        "kalshi-challenge": 2.49, "polymarket": 4.99, "polymarket-6pct": 9.54, "polymarket-safe": 4.77,
        "polymarket-double": 4.54, "polymarket-fast": 4.31, "polymarket-challenge": 2.72}},
    # v2.14: "-calib" = 3% hold account that adds the 90-day calibration gap to the formula's chance
    # before applying the usual 8c rule (the formula underrated the leader by 3-5c in the 50-90% range).
    "calib_adj": [(0.6, 0.047), (0.7, 0.044), (0.8, 0.036), (0.9, 0.032), (1.01, 0.0)],
    # v2.14: re-read the price this many seconds after each buy and log it (data/delay.csv), to see
    # whether a slower real order would still have filled at our price. Logging only. 0 = off.
    "delay_check_s": 4,
    # v2.12: "-mix" = 3% hold account with its own discount cutoff per venue (best mix in the replay).
    "mix_min_edge": {"kalshi": 0.05, "polymarket": 0.07},
    # v2.11: "-careful" = 3% hold account with all three choppy-day guards: 70%+ only, skip a window
    # once BTC has crossed the start price 3+ times in it, and sit out 1 hour after 2 losses in a row.
    "careful_max_crosses": 3, "careful_cooloff_min": 60,
    # v2.10: "-safe" = a 3% hold account that skips trades the formula gives under a 70% chance.
    "safe_min_fair": 0.70,
    "reset_id": "2026-12-14 live prices, $500",   # change this text to restart the money count again
    "live_book": True,   # v2.8: trade on Kalshi's live order book, not its delayed price list (undo: False)
    # v2.7 safety switch: pause an account (until Shawn + Claude turn it back on) if it falls
    # 25% below its highest balance, or its last 30 trades won less often than they cost.
    "pause_drawdown": 0.25, "pause_lookback": 30,
    # v2.17: on paper these keep trading even when the safety rule fires; the rule still logs a warning for them.
    "pause_exempt": ["kalshi", "polymarket", "kalshi-6pct", "polymarket-6pct", "kalshi-safe", "polymarket-safe", "kalshi-double", "polymarket-double"],
    "session_stop": -0.10,
    "pair_each_under": 0.45,
    "poll_seconds": 10,
    # v2.3: check every 3 seconds while any trade is open (prices are still only
    # written to the snapshot log every ~10 seconds to keep files small).
    "poll_seconds_open": 3,
    # v2.16 speed test: check every second while any market is in the 2-6 min buy window,
    # so signals are fresher and Real's re-check comes ~1 s later instead of ~3.5 s. Undo: 0.
    "poll_seconds_window": 1,
    # Fee models (dollars per contract).  Kalshi: 0.07*P*(1-P), rounded up per order.
    # Polymarket 15-min crypto markets charge a taker fee; modelled the same way so
    # results are not flattered.  Change if their fee schedule differs.
    "fee_rate": {"kalshi": 0.07, "polymarket": 0.07},
    "venues": ["kalshi", "polymarket"],
}
ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
STATE = os.path.join(DATA, "state.json")
TRADES = os.path.join(DATA, "trades.csv")
PAIRS = os.path.join(DATA, "pairs.csv")
CHALLENGE = os.path.join(DATA, "challenge.csv")
CH_COLS = ["day", "venue", "start", "end", "result", "trades", "wins"]
TRADE_COLS = ["venue", "window_close_utc", "market", "entered_utc", "side", "minutes_left",
              "btc_price", "strike", "cushion", "sigma", "fair", "price", "edge",
              "contracts", "cost", "fee", "status", "result", "pnl", "bankroll_after", "book", "rules"]
PAIR_COLS = ["venue", "window_close_utc", "market", "seen_utc", "minutes_left",
             "up_ask", "down_ask", "total", "fee_per_pair", "profit_per_pair_if_filled"]
UA = {"User-Agent": "paper-bot/1.0", "Accept": "application/json"}
POOL = ThreadPoolExecutor(max_workers=6)    # v2.18: top-level fetches
BOOKS = ThreadPoolExecutor(max_workers=8)   # v2.18: order books inside a venue
_KLIST = {"t": 0.0, "d": None}
_PEV = {}


def now():
    return datetime.now(timezone.utc)


def iso(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_t(s):
    if not s:
        return None
    s = s.replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(s)
    except ValueError:
        return datetime.fromisoformat(s.split(".")[0] + "+00:00")


def get(url, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=10) as r:
                return json.loads(r.read().decode())
        except Exception as e:  # network hiccup: retry, then give up quietly
            err = e
            time.sleep(1 + i)
    log(f"fetch failed {url[:90]} : {err}")
    return None


def log(msg):
    print(f"[{iso(now())}] {msg}", flush=True)


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def fnum(*vals):
    for v in vals:
        if v is None or v == "":
            continue
        try:
            return float(v)
        except (TypeError, ValueError):
            pass
    return None


# ---------------------------------------------------------------- BTC (Coinbase)
class Btc:
    def __init__(self):
        self.candles = {}      # minute start (int ts) -> (open, close)
        self.last_candle_fetch = 0

    def price(self):
        d = get("https://api.exchange.coinbase.com/products/BTC-USD/ticker")
        return fnum(d.get("price")) if d else None

    def refresh_candles(self):
        if time.time() - self.last_candle_fetch < 50:
            return
        d = get("https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=60")
        if d:
            for t, lo, hi, op, cl, vol in d:
                self.candles[int(t)] = (float(op), float(cl))
            self.last_candle_fetch = time.time()

    def sigma(self):
        self.refresh_candles()
        ks = sorted(self.candles)[-61:-1]          # last 60 finished minutes
        moves = [self.candles[k][1] - self.candles[k][0] for k in ks]
        if len(moves) < 20:
            return 40.0
        m = sum(moves) / len(moves)
        return max(5.0, math.sqrt(sum((x - m) ** 2 for x in moves) / (len(moves) - 1)))

    def open_at(self, ts):
        """Coinbase open price of the minute starting at ts (proxy for a window's start price)."""
        self.refresh_candles()
        c = self.candles.get(int(ts))
        return c[0] if c else None

    def close_before(self, ts):
        self.refresh_candles()
        c = self.candles.get(int(ts) - 60)
        return c[1] if c else None


# ---------------------------------------------------------------- Venues
def kalshi_markets(btc):
    url = "https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KXBTC15M&status=open&limit=20"
    if not CFG.get("parallel_fetch"):
        d = get(url)
    else:
        if _KLIST["d"] is None or time.time() - _KLIST["t"] > CFG.get("list_cache_s", 20):
            d0 = get(url)
            if d0:
                _KLIST.update(t=time.time(), d=d0)
        d = _KLIST["d"]
    obs = {}
    if CFG.get("parallel_fetch") and CFG.get("live_book"):
        soon = [m["ticker"] for m in (d or {}).get("markets", [])
                if parse_t(m.get("close_time")) and 0 < (parse_t(m.get("close_time")) - now()).total_seconds() <= 15.5 * 60]
        for tk, ob in zip(soon, BOOKS.map(lambda tk: get(f"https://api.elections.kalshi.com/trade-api/v2/markets/{tk}/orderbook"), soon)):
            obs[tk] = ob
    out = []
    for m in (d or {}).get("markets", []):
        close = parse_t(m.get("close_time"))
        opn = parse_t(m.get("open_time"))
        if not close or not opn:
            continue
        strike = fnum(m.get("floor_strike"), m.get("functional_strike"))
        if strike is None:
            strike = btc.open_at(opn.timestamp())
        yes_ask = fnum(m.get("yes_ask_dollars"))
        if yes_ask is None and m.get("yes_ask") is not None:
            yes_ask = float(m["yes_ask"]) / 100
        no_ask = fnum(m.get("no_ask_dollars"))
        if no_ask is None and m.get("no_ask") is not None:
            no_ask = float(m["no_ask"]) / 100
        row = {"venue": "kalshi", "id": m["ticker"], "open": opn, "close": close,
               "strike": strike, "up_ask": yes_ask, "down_ask": no_ask,
               "up_ask_api": yes_ask, "down_ask_api": no_ask}
        if CFG.get("parallel_fetch") and CFG.get("live_book") and m["ticker"] not in obs:
            row["up_ask"] = row["down_ask"] = None   # not closing within 15 min: book not read
        elif CFG.get("live_book") and close > now():
            # v2.8: Kalshi's market list can run 20-40 s behind its order book, which made
            # stale prices look like discounts. Use the live order book's best asks instead.
            # (Book lists bids only: best YES ask = 1 - best NO bid, and vice versa.)
            ob = (obs[m["ticker"]] if m["ticker"] in obs else get(f"https://api.elections.kalshi.com/trade-api/v2/markets/{m['ticker']}/orderbook")) or {}
            ob = ob.get("orderbook_fp") or ob.get("orderbook") or {}
            def best(key):
                lv = ob.get(key + "_dollars") or [[float(p) / 100, q] for p, q in (ob.get(key) or [])]
                return max([float(p) for p, q in lv if float(q) > 0] or [0.0])
            nb, yb = best("no"), best("yes")
            row["up_ask"] = round(1 - nb, 4) if nb > 0 else None
            row["down_ask"] = round(1 - yb, 4) if yb > 0 else None
        out.append(row)
    return out


def kalshi_result(mid):
    d = get(f"https://api.elections.kalshi.com/trade-api/v2/markets/{mid}")
    m = (d or {}).get("market") or {}
    r = (m.get("result") or "").lower()
    if r in ("yes", "no"):
        return "up" if r == "yes" else "down"
    return None


def calib_fair(fair):
    for hi, adj in CFG.get("calib_adj", []):
        if fair < hi:
            return min(0.99, fair + adj)
    return fair


def poly_depth(token, ask):
    """v2.14: contracts for sale on Polymarket at our price or better."""
    d = get(f"https://clob.polymarket.com/book?token_id={token}")
    if not d:
        return None
    return sum(fnum(x.get("size")) or 0 for x in d.get("asks", []) if (fnum(x.get("price")) or 9) <= ask + 1e-9)


def best_ask(token):
    """Lowest sell offer on Polymarket's live order book (gamma's cached prices can lag)."""
    d = get(f"https://clob.polymarket.com/book?token_id={token}")
    asks = [fnum(x.get("price")) for x in (d or {}).get("asks", [])]
    asks = [a for a in asks if a is not None]
    return min(asks) if asks else None


def poly_markets(btc):
    out = []
    t = int(time.time())
    start = t - t % 900                      # only the window that is running now
    if CFG.get("parallel_fetch") and start in _PEV:
        rows = [dict(r) for r in _PEV[start]]
        asks = list(BOOKS.map(best_ask, [tk for r in rows for tk in r["tokens"]]))
        for i, r in enumerate(rows):
            r["up_ask"], r["down_ask"] = asks[2 * i], asks[2 * i + 1]
        return rows
    d = get(f"https://gamma-api.polymarket.com/events?slug=btc-updown-15m-{start}")
    for ev in d or []:
        strike = fnum((ev.get("eventMetadata") or {}).get("priceToBeat"))  # Chainlink start price
        if strike is None:
            continue                         # don't guess the start price: a wrong one fakes an edge
        for m in ev.get("markets", []):
            if m.get("closed"):
                continue
            outcomes = [o.lower() for o in json.loads(m.get("outcomes") or "[]")]
            tokens = json.loads(m.get("clobTokenIds") or "[]")
            if outcomes[:2] != ["up", "down"] or len(tokens) < 2:
                continue
            out.append({"venue": "polymarket", "id": m.get("slug") or ev.get("slug"),
                        "open": datetime.fromtimestamp(start, timezone.utc),
                        "close": datetime.fromtimestamp(start + 900, timezone.utc),
                        "strike": strike, "up_ask": best_ask(tokens[0]), "down_ask": best_ask(tokens[1]),
                        "tokens": tokens[:2]})
    if CFG.get("parallel_fetch") and out:
        for k in [k for k in _PEV if k < start]:
            del _PEV[k]
        _PEV[start] = [{k: v for k, v in r.items() if k not in ("up_ask", "down_ask")} for r in out]
    return out


def poly_result(mid):
    # v2.9b: closed markets aren't returned by markets?slug=..., so every Polymarket trade was falling
    # back to the Coinbase estimate after 30 min. The event's own final price vs price-to-beat is official.
    e = get(f"https://gamma-api.polymarket.com/events?slug={mid}")
    for ev in e or []:
        md = ev.get("eventMetadata") or {}
        fin, beat = fnum(md.get("finalPrice")), fnum(md.get("priceToBeat"))
        if ev.get("closed") and fin is not None and beat is not None:
            return "up" if fin >= beat else "down"
    d = get(f"https://gamma-api.polymarket.com/markets?slug={mid}&closed=true")
    if not d:
        return None
    m = d[0]
    try:
        prices = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
    except ValueError:
        return None
    if m.get("closed") and len(prices) == 2 and max(prices) > 0.99:
        return "up" if prices[0] > prices[1] else "down"
    return None


def kalshi_depth(mid, side, ask):
    """How many contracts were really for sale at our price or better (checks if a fill was realistic).
    Kalshi's book lists bids only: buying YES at a = selling into NO bids at (1 - a) or higher."""
    d = get(f"https://api.elections.kalshi.com/trade-api/v2/markets/{mid}/orderbook")
    ob = (d or {}).get("orderbook_fp") or (d or {}).get("orderbook") or {}   # Kalshi now answers with "orderbook_fp"
    other = "no" if side == "up" else "yes"
    levels = ob.get(other + "_dollars") or [[float(p) / 100, q] for p, q in (ob.get(other) or [])]
    tot = 0
    for p, q in levels:
        if float(p) >= round(1 - ask, 4) - 1e-9:
            tot += float(q)
    return tot if d else None


def book_side(v, m, side):
    """v2.18: one fresh order-book read -> (best ask for our side, contracts for sale at that ask)."""
    if v == "kalshi":
        d = get(f"https://api.elections.kalshi.com/trade-api/v2/markets/{m['id']}/orderbook", tries=1)
        ob = (d or {}).get("orderbook_fp") or (d or {}).get("orderbook") or {}
        other = "no" if side == "up" else "yes"
        lv = ob.get(other + "_dollars") or [[float(p) / 100, q] for p, q in (ob.get(other) or [])]
        bids = [(float(p), float(q)) for p, q in lv if float(q) > 0]
        if not bids:
            return None, 0
        bb = max(p for p, _ in bids)
        return round(1 - bb, 4), sum(q for p, q in bids if p >= bb - 1e-9)
    d = get(f"https://clob.polymarket.com/book?token_id={m['tokens'][0 if side == 'up' else 1]}", tries=1)
    asks = [(fnum(x.get("price")), fnum(x.get("size")) or 0) for x in (d or {}).get("asks", [])]
    asks = [(p, q) for p, q in asks if p is not None and q > 0]
    if not asks:
        return None, 0
    a = min(p for p, _ in asks)
    return a, sum(q for p, q in asks if p <= a + 1e-9)


def fast_fill(st, sess, btc, v, m, side, ask, sigma, data_t):
    """v2.18 "-fast": decide the fill right away from a fresh BTC price + order book read in parallel."""
    acct = v + "-fast"
    fb, fk = POOL.submit(btc.price), POOL.submit(book_side, v, m, side)
    p2 = fb.result()
    try:
        ask2, dep = fk.result()
    except Exception as e:
        ask2, dep = None, 0
        log(f"fast book read failed: {e}")
    secs = round(time.time() - data_t, 2)
    left2 = (m["close"] - now()).total_seconds() / 60
    fu = phi((p2 - m["strike"]) / (sigma * math.sqrt(max(left2, 0.05)))) if p2 else None
    f2 = None if fu is None else (fu if side == "up" else 1 - fu)
    why = ""
    if p2 is None:
        why = "no BTC price"
    elif ask2 is None or not (0 < ask2 < 1):
        why = "nothing for sale"
    elif ask2 > ask + CFG["fast_room"] + 1e-9:
        why = f"price moved to {ask2}"
    elif abs(p2 - m["strike"]) <= CFG["min_cushion"] or left2 < CFG["min_left"] - 0.1:
        why = "cushion or time gone"
    elif f2 - ask2 < CFG["fast_min_edge"]:
        why = f"discount shrank to {(f2 - ask2)*100:.1f}c"
    n = 0 if why else min(int(st["bankroll"][acct] * CFG["accounts"]["-fast"] // ask2), int(dep))
    if not why and n < 1:
        why = "nothing for sale"
    if acct in sess["stopped"] or acct in st.get("paused", {}):
        why = why or "account stopped"
    append_csv(os.path.join(DATA, "fast_fills.csv"), ["utc", "venue", "market", "side", "signal_price", "secs_since_data",
               "btc_later", "price_later", "fair_later", "for_sale", "contracts", "filled", "why_not"],
               {"utc": iso(now()), "venue": v, "market": m["id"], "side": side, "signal_price": ask, "secs_since_data": secs,
                "btc_later": p2, "price_later": ask2, "fair_later": None if f2 is None else round(f2, 4), "for_sale": dep,
                "contracts": 0 if why else n, "filled": "no" if why else "yes", "why_not": why})
    if why:
        log(f"FAST skip {m['id']}: {why} ({secs}s)")
        return
    st["pending"].append({"venue": v, "book": acct, "window_close_utc": iso(m["close"]), "market": m["id"],
        "entered_utc": iso(now()), "side": side, "minutes_left": round(left2, 2), "btc_price": p2,
        "strike": m["strike"], "cushion": round(abs(p2 - m["strike"]), 2), "sigma": round(sigma, 2),
        "fair": round(f2, 4), "price": ask2, "edge": round(f2 - ask2, 4), "contracts": n,
        "cost": round(n * ask2, 2), "fee": fee(v, ask2, n), "status": "open", "rules": RULES_TAG()})
    log(f"PAPER BUY {acct} {m['id']} {side} x{n} @ {ask2} (signal {ask}, {secs}s after data, {dep} for sale)")


def venue_markets(v, btc):
    try:
        return VENUES[v][0](btc)
    except Exception as e:
        log(f"{v} fetch failed: {e}")
        return []


VENUES = {"kalshi": (kalshi_markets, kalshi_result), "polymarket": (poly_markets, poly_result)}


def fee(venue, price, n):
    return math.ceil(CFG["fee_rate"][venue] * n * price * (1 - price) * 100) / 100


# ---------------------------------------------------------------- State + files
def load_state():
    if os.path.exists(STATE):
        with open(STATE) as f:
            st = json.load(f)
    else:
        st = {"bankroll": {}, "pending": [], "done_windows": [], "pair_windows": [], "sessions": []}
    migrate(st)
    apply_reset(st)
    return st


def apply_reset(st):
    """One-time money-count reset: when CFG["reset_id"] changes, archive trades.csv and put every 3%/6%/double
    account back to the starting bankroll (challenges untouched)."""
    rid = CFG.get("reset_id")
    if not rid or st.get("reset_id") == rid or st["pending"]:
        return
    stamp = now().strftime("%Y-%m-%dT%H%M")
    os.makedirs(os.path.join(DATA, "archive"), exist_ok=True)
    if os.path.exists(TRADES):
        os.replace(TRADES, os.path.join(DATA, "archive", f"trades-before-reset-{stamp}.csv"))
    for acct in list(st["bankroll"]):
        if not acct.endswith("-challenge"):
            st["bankroll"][acct] = CFG["start_bankroll"]
    st["peak"], st["paused"] = {}, {}
    st["reset_at"] = iso(now()); st["reset_id"] = rid
    log(f"RESET: money count restarted at ${CFG['start_bankroll']:.0f} per account; old trades archived")


def migrate(st):
    """Add the 'book' column and any new pretend accounts, replaying past trades for them."""
    old = []
    if os.path.exists(TRADES):
        with open(TRADES) as f:
            old = list(csv.DictReader(f))
        if old and list(old[0].keys()) != TRADE_COLS:
            for r in old:
                r["book"] = r.get("book") or r["venue"]
                r["rules"] = r.get("rules") or "v1 (latest tick, no cap)"
            with open(TRADES, "w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=TRADE_COLS); w.writeheader()
                for r in old:
                    w.writerow({k: r.get(k, "") for k in TRADE_COLS})
    for v in CFG["venues"]:
        for suf, pct in CFG["accounts"].items():
            acct = v + suf
            if acct in st["bankroll"]:
                continue
            br = CFG["start_bankroll"]
            if suf in CFG.get("fresh_accounts", []):
                st["bankroll"][acct] = br
                continue
            for r in [r for r in old if r["venue"] == v and r.get("book", v) == v and r["result"] in ("WIN", "LOSS")]:
                price = float(r["price"]); n = int(br * pct // price)
                if n < 1:
                    continue
                fe = fee(v, price, n); cost = round(n * price, 2)
                pnl = (n if r["result"] == "WIN" else 0) - cost - fe
                br = round(br + pnl, 2)
                row = dict(r, contracts=n, cost=cost, fee=fe, pnl=round(pnl, 2), bankroll_after=br, book=acct,
                           status=r["status"] + "-replayed")
                append_csv(TRADES, TRADE_COLS, row)
            st["bankroll"][acct] = br
    for t in st["pending"]:
        t.setdefault("book", t["venue"])


def save_state(st):
    st["done_windows"] = st["done_windows"][-400:]
    st["pair_windows"] = st["pair_windows"][-400:]
    st["done_acct"] = st.get("done_acct", [])[-400:]
    st["delay"] = [d for d in st.get("delay", []) if time.time() - d["due"] < 900]
    st["real_wait"] = [d for d in st.get("real_wait", []) if time.time() - d["due"] < 900]
    with open(STATE, "w") as f:
        json.dump(st, f, indent=1, default=str)


def append_csv(path, cols, row):
    new = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in cols})


def RULES_TAG():
    return f"v2.18 (avg {CFG['smooth_seconds']}s, cap {CFG['max_edge']}, challenge sell-at-half-of-peak {CFG['challenge'].get('sell_at_half')})"


SNAP_COLS = ["utc", "venue", "market", "minutes_left", "btc", "strike", "sigma", "fair_up", "up_ask", "down_ask",
             "btc_raw", "smooth_seconds", "max_edge", "up_ask_api", "down_ask_api", "price_source"]


def snapshot(row):
    p = os.path.join(DATA, "snapshots", now().strftime("%Y-%m-%d") + ".csv")
    if os.path.exists(p):
        with open(p) as f:
            if "price_source" not in f.readline():
                p = p[:-4] + "-v3.csv"      # older file without the new columns: start a new one
    os.makedirs(os.path.dirname(p), exist_ok=True)
    append_csv(p, SNAP_COLS, row)


# ---------------------------------------------------------------- Settlement
def et_day():
    """Today's date in US Eastern time (v2.6: follows daylight saving time)."""
    try:
        from zoneinfo import ZoneInfo
        return now().astimezone(ZoneInfo("America/New_York")).strftime("%Y-%m-%d")
    except Exception:
        return (now() - timedelta(hours=5)).strftime("%Y-%m-%d")


def challenge_tick(st):
    """Roll each venue's $10 challenge over to a new day, and mark hits or busts."""
    c = CFG["challenge"]
    chs = st.setdefault("challenge", {})
    for v in CFG["venues"]:
        acct = v + "-challenge"
        ch = chs.get(v)
        busy = any(t.get("book") == acct for t in st["pending"])
        if ch is None:
            ch = chs[v] = {"day": et_day(), "status": "active", "trades": 0, "wins": 0}
            st["bankroll"][acct] = c["start"]
        if ch["status"] == "active" and not busy:
            br = st["bankroll"][acct]
            if br >= c["target"]:
                ch["status"] = "HIT"
                log(f"CHALLENGE {v}: hit ${c['target']:.2f} (now ${br:.2f}) - done for the day")
            elif br < 0.02:
                ch["status"] = "BUST"
                log(f"CHALLENGE {v}: busted - done for the day")
        if ch["day"] != et_day() and not busy:
            append_csv(CHALLENGE, CH_COLS, {"day": ch["day"], "venue": v, "start": ch.get("start", c["start"]),
                       "end": st["bankroll"][acct], "result": ch["status"] if ch["status"] != "active" else "ENDED-UNDER",
                       "trades": ch["trades"], "wins": ch["wins"]})
            # v2.5 (Shawn's pick): on a HIT day $37.70 is pay and everything above it becomes
            # the next day's starting stake (at least $10). Any other day: what's left carries
            # over, and the top-up to $10 is logged as money Shawn would add.
            end = st["bankroll"][acct]
            nxt = end - c["target"] if ch["status"] == "HIT" else end
            added = round(max(0.0, c["start"] - nxt), 2)
            nxt = round(max(c["start"], nxt), 2)
            st.setdefault("challenge_added", {})[v] = round(st.get("challenge_added", {}).get(v, 0.0) + added, 2)
            log(f"CHALLENGE {v}: new day starts with ${nxt:.2f} (you'd add ${added:.2f})")
            chs[v] = {"day": et_day(), "status": "active", "trades": 0, "wins": 0, "start": nxt}
            st["bankroll"][acct] = nxt


def alert(settled, st):
    """Post one comment per settled window on the repo's 'Trade alerts' issue -> GitHub app notification."""
    tok, repo, issue = os.environ.get("GITHUB_TOKEN"), os.environ.get("GITHUB_REPOSITORY"), os.environ.get("ALERT_ISSUE")
    if not (tok and repo and issue and settled):
        return
    groups = {}
    for t in settled:
        groups.setdefault((t["venue"], t["market"]), []).append(t)
    for (v, mkt), ts in groups.items():
        main = next((t for t in ts if t.get("book") == v), ts[0])
        close_et = (parse_t(main["window_close_utc"]) - timedelta(hours=5)).strftime("%-I:%M %p ET")
        lines = [f"**{main['result']}** on {v.title()}: bought {main['side'].upper()} at {float(main['price'])*100:.0f}c "
                 f"(fair value {float(main['fair'])*100:.0f}c), window closed {close_et}. Pretend money only.", ""]
        names = {"": "3% account", "-6pct": "6% account", "-challenge": "$10 challenge"}
        for t in ts:
            suf = t["book"][len(v):]
            lines.append(f"- {names.get(suf, t['book'])}: {float(t['pnl']):+.2f} -> ${float(t['bankroll_after']):.2f}")
        body = json.dumps({"body": "\n".join(lines)}).encode()
        req = urllib.request.Request(f"https://api.github.com/repos/{repo}/issues/{issue}/comments", data=body, method="POST",
                                     headers={"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json", **UA})
        try:
            urllib.request.urlopen(req, timeout=10).read()
        except Exception as e:
            log(f"alert failed: {e}")


def settle(st, btc, force_proxy=False):
    still = []
    settled = []
    for t in st["pending"]:
        close = parse_t(t["window_close_utc"])
        age = (now() - close).total_seconds()
        if age < 20:
            still.append(t); continue
        winner = VENUES[t["venue"]][1](t["market"])
        how = "venue"
        if winner is None and (age > 1800 or force_proxy):
            # venue hasn't published a result yet: use Coinbase last-minute close vs strike
            last = btc.close_before(close.timestamp())
            if last is None:
                still.append(t); continue
            winner, how = ("up" if last > float(t["strike"]) else "down"), "coinbase-proxy"
        if winner is None:
            still.append(t); continue
        won = winner == t["side"]
        pnl = (float(t["contracts"]) if won else 0.0) - float(t["cost"]) - float(t["fee"])
        b = t.get("book", t["venue"])
        st["bankroll"][b] = round(st["bankroll"][b] + pnl, 2)
        t.update(status="settled-" + how, result="WIN" if won else "LOSS", pnl=round(pnl, 2),
                 bankroll_after=st["bankroll"][b])
        append_csv(TRADES, TRADE_COLS, t)
        settled.append(t)
        if b.endswith("-careful"):
            streak = st.setdefault("loss_streak", {})
            streak[b] = streak.get(b, 0) + 1 if not won else 0
            if streak[b] >= 2:
                st.setdefault("cooloff", {})[b] = iso(now() + timedelta(minutes=CFG.get("careful_cooloff_min", 60)))
                streak[b] = 0
                log(f"COOL-OFF {b}: 2 losses in a row, sitting out {CFG.get('careful_cooloff_min', 60)} min")
        if b.endswith("-challenge"):
            ch = st.get("challenge", {}).get(t["venue"])
            if ch:
                ch["wins"] += 1 if won else 0
        log(f"SETTLED {b} {t['market']} {t['side']} -> {t['result']} pnl {pnl:+.2f}  bankroll {st['bankroll'][b]:.2f}")
    st["pending"] = still
    alert(settled, st)


def guard(st):
    """v2.7 safety switch for the 3%/6% accounts. Paused accounts keep logging but stop buying.
    To turn one back on: delete it from "paused" in data/state.json (and its "peak" if you want a fresh high)."""
    if not CFG.get("pause_drawdown"):
        return
    paused, peak = st.setdefault("paused", {}), st.setdefault("peak", {})
    rows = []
    if os.path.exists(TRADES):
        with open(TRADES) as f:
            rows = list(csv.DictReader(f))
    for acct, bal in st["bankroll"].items():
        if acct.endswith("-challenge"):
            continue
        mine = [r for r in rows if r.get("book") == acct and r.get("result") in ("WIN", "LOSS")]
        hist = [float(r["bankroll_after"]) for r in mine if r.get("bankroll_after")]
        peak[acct] = round(max([peak.get(acct, CFG["start_bankroll"]), bal] + hist), 2)
        exempt = acct in CFG.get("pause_exempt", [])
        if exempt:
            paused.pop(acct, None)
        elif acct in paused:
            continue
        why = None
        if bal < peak[acct] * (1 - CFG["pause_drawdown"]):
            why = f"down {100 * (1 - bal / peak[acct]):.0f}% from its high of ${peak[acct]:.2f}"
        last = mine[-CFG["pause_lookback"]:]
        if len(last) >= CFG["pause_lookback"]:
            wr = sum(r["result"] == "WIN" for r in last) / len(last)
            be = sum(float(r["price"]) + float(r["fee"]) / max(1, int(r["contracts"])) for r in last) / len(last)
            if wr < be:
                why = f"last {len(last)} trades won {wr*100:.0f}%, needed {be*100:.0f}% to break even"
        if why and exempt:
            warn = st.setdefault("pause_warn", {})
            if warn.get(acct, {}).get("why") != why:
                log(f"WARNING {acct}: {why}. Exempt from pausing on paper (v2.17), still buying.")
            warn[acct] = {"at": iso(now()), "why": why, "bankroll": bal}
        elif exempt:
            st.setdefault("pause_warn", {}).pop(acct, None)
        elif why:
            paused[acct] = {"at": iso(now()), "why": why, "bankroll": bal}
            log(f"PAUSED {acct}: {why}. No new buys until turned back on.")


def checkpoint(label):
    """On GitHub, save results to the repo so they survive and show up on the phone."""
    if not os.environ.get("AUTOCOMMIT"):
        return
    import subprocess
    sh = lambda c: subprocess.run(c, shell=True, cwd=ROOT, capture_output=True, text=True)
    sh(f"{sys.executable} report.py")
    sh("git add -A data README.md")
    if sh(f'git commit -qm "{label}"').returncode == 0:
        r = sh("git pull -q --rebase -X ours && git push -q")
        log("saved results to GitHub" if r.returncode == 0 else f"save failed: {r.stderr[-200:]}")


# ---------------------------------------------------------------- Main loop
def run(minutes):
    os.makedirs(DATA, exist_ok=True)
    st = load_state()
    btc = Btc()
    ticks = []
    crosses = {}      # v2.11: market key -> [last side, number of times BTC crossed the start price]
    last_snap = {}
    adj = CFG.get("adjust_once") or {}
    if adj.get("id") and st.get("adjust_done") != adj["id"]:
        for a, amt in adj.get("add", {}).items():
            if a in st["bankroll"]:
                st["bankroll"][a] = round(st["bankroll"][a] + amt, 2)
        st["adjust_done"] = adj["id"]
        log(f"ADJUST once ({adj['id']}): {adj.get('add')}")
    sess = {"started": iso(now()), "start_bankroll": dict(st["bankroll"]), "stopped": {}}
    st["sessions"].append(sess)
    end = time.time() + minutes * 60
    last_save = last_commit = time.time()
    challenge_tick(st)
    guard(st)
    log(f"Rules: smooth_seconds={CFG['smooth_seconds']} max_edge={CFG['max_edge']}")
    log(f"Paper bot started for {minutes} min. Bankrolls: {st['bankroll']}")
    while time.time() < end:
        loop_t = time.time()
        in_window = False
        if CFG.get("parallel_fetch"):
            btc.refresh_candles()
            fb = POOL.submit(btc.price)
            fm = {v: POOL.submit(venue_markets, v, btc) for v in CFG["venues"]}
            raw = fb.result()
            got = {v: f.result() for v, f in fm.items()}
        else:
            raw = btc.price()
            got = None
        price = raw
        if raw is not None:
            ticks.append((time.time(), raw))
            ticks[:] = [x for x in ticks if time.time() - x[0] <= max(CFG["smooth_seconds"], 1)]
            if CFG["smooth_seconds"]:
                price = sum(x[1] for x in ticks) / len(ticks)
        sigma = btc.sigma()
        if price is not None:
            for v in CFG["venues"]:
                for m in (got[v] if got is not None else VENUES[v][0](btc)):
                    left = (m["close"] - now()).total_seconds() / 60
                    if CFG["min_left"] - 0.2 <= left <= CFG["max_left"] + 0.2:
                        in_window = True
                    if left <= 0 or left > 15 or m["strike"] is None:
                        continue
                    key = f"{v}|{m['id']}"
                    fair_up = phi((price - m["strike"]) / (sigma * math.sqrt(max(left, 0.05))))
                    if time.time() - last_snap.get(key, 0) >= 9:
                      last_snap[key] = time.time()
                      snapshot({"utc": iso(now()), "venue": v, "market": m["id"], "minutes_left": round(left, 2),
                              "btc": price, "strike": m["strike"], "sigma": round(sigma, 2),
                              "fair_up": round(fair_up, 4), "up_ask": m["up_ask"], "down_ask": m["down_ask"],
                              "btc_raw": raw, "smooth_seconds": CFG["smooth_seconds"], "max_edge": CFG["max_edge"],
                              "up_ask_api": m.get("up_ask_api"), "down_ask_api": m.get("down_ask_api"),
                              "price_source": "order-book" if (v == "kalshi" and CFG.get("live_book")) else "price-list"})
                    # v2.14 fill-delay check: price a few seconds after our buy (logging only)
                    for dl in [d_ for d_ in st.get("delay", []) if d_["market"] == m["id"] and d_["venue"] == v and time.time() >= d_["due"]]:
                        later = m["up_ask"] if dl["side"] == "up" else m["down_ask"]
                        append_csv(os.path.join(DATA, "delay.csv"), ["utc", "venue", "market", "side", "price", "fair", "secs_later", "price_later", "still_fills"],
                                   {"utc": dl["utc"], "venue": v, "market": m["id"], "side": dl["side"], "price": dl["price"], "fair": dl["fair"],
                                    "secs_later": round(time.time() - parse_t(dl["utc"]).timestamp(), 1), "price_later": later,
                                    "still_fills": "yes" if later is not None and later <= dl["price"] + 1e-9 else "no"})
                        st["delay"].remove(dl)
                    # v2.15 "-real": decide the delayed, depth-capped fill
                    for rw in [r_ for r_ in st.get("real_wait", []) if r_["market"] == m["id"] and r_["venue"] == v and time.time() >= r_["due"]]:
                        st["real_wait"].remove(rw)
                        acct = v + "-real"
                        later = m["up_ask"] if rw["side"] == "up" else m["down_ask"]
                        fnow = fair_up if rw["side"] == "up" else 1 - fair_up
                        why = ""
                        if later is None or not (0 < later < 1):
                            why = "no price"
                        elif later > rw["price"] + CFG["real_room"] + 1e-9:
                            why = f"price moved to {later}"
                        elif abs(price - m["strike"]) <= CFG["min_cushion"] or left < CFG["min_left"] - 0.1:
                            why = "cushion or time gone"
                        elif fnow - later < CFG["real_min_edge"]:
                            why = f"discount shrank to {(fnow - later)*100:.1f}c"
                        n = int(st["bankroll"][acct] * CFG["accounts"]["-real"] // later) if not why else 0
                        dep = None
                        if not why:
                            try:
                                dep = kalshi_depth(m["id"], rw["side"], later) if v == "kalshi" else \
                                      poly_depth(m["tokens"][0 if rw["side"] == "up" else 1], later)
                            except Exception as e:
                                log(f"real depth check failed: {e}")
                            if dep is not None:
                                n = min(n, int(dep))
                            if n < 1:
                                why = "nothing for sale"
                        if acct in sess["stopped"] or acct in st.get("paused", {}):
                            why = why or "account stopped"
                        append_csv(os.path.join(DATA, "real_fills.csv"), ["utc", "venue", "market", "side", "signal_price", "secs_later",
                                   "price_later", "fair_later", "for_sale", "contracts", "filled", "why_not"],
                                   {"utc": rw["utc"], "venue": v, "market": m["id"], "side": rw["side"], "signal_price": rw["price"],
                                    "secs_later": round(time.time() - parse_t(rw["utc"]).timestamp(), 1), "price_later": later,
                                    "fair_later": round(fnow, 4), "for_sale": dep, "contracts": n if not why else 0,
                                    "filled": "no" if why else "yes", "why_not": why})
                        if why:
                            log(f"REAL skip {m['id']}: {why}")
                            continue
                        st["pending"].append({"venue": v, "book": acct, "window_close_utc": rw["close"], "market": m["id"],
                            "entered_utc": iso(now()), "side": rw["side"], "minutes_left": round(left, 2), "btc_price": price,
                            "strike": m["strike"], "cushion": round(abs(price - m["strike"]), 2), "sigma": round(sigma, 2),
                            "fair": round(fnow, 4), "price": later, "edge": round(fnow - later, 4), "contracts": n,
                            "cost": round(n * later, 2), "fee": fee(v, later, n), "status": "open", "rules": RULES_TAG()})
                        log(f"PAPER BUY {acct} {m['id']} {rw['side']} x{n} @ {later} (signal {rw['price']}, {dep} for sale)")
                    # challenge "sell at half" rule
                    if CFG["challenge"].get("sell_at_half"):
                        for t in [t for t in st["pending"] if t.get("book") == v + "-challenge" and t["market"] == m["id"]]:
                            other = m["down_ask"] if t["side"] == "up" else m["up_ask"]
                            if other is None:
                                continue
                            bid = round(1 - other, 4)
                            # v2.4: half of the HIGHEST price since buying (trailing stop),
                            # not half of what we paid.
                            # v2.6: a price only counts if two checks in a row agree, so one bad
                            # quote can't fake a new high or a crash (undo: confirm_quotes False).
                            prev = float(t["last_bid"]) if t.get("last_bid") is not None else bid
                            t["last_bid"] = bid
                            lo, hi = (min(bid, prev), max(bid, prev)) if CFG["challenge"].get("confirm_quotes") else (bid, bid)
                            t["peak_bid"] = max(float(t.get("peak_bid") or t["price"]), lo)
                            if hi <= 0.5 * t["peak_bid"]:
                                n = int(t["contracts"]); sf = fee(v, bid, n) if bid > 0 else 0
                                pnl = n * bid - sf - float(t["cost"]) - float(t["fee"])
                                acct = t["book"]
                                st["bankroll"][acct] = round(st["bankroll"][acct] + pnl, 2)
                                t.update(status=f"sold-at-half-of-peak {bid*100:.0f}c (peak {t['peak_bid']*100:.0f}c)", result="WIN" if pnl > 0 else "LOSS",
                                         pnl=round(pnl, 2), bankroll_after=st["bankroll"][acct])
                                append_csv(TRADES, TRADE_COLS, t)
                                st["pending"].remove(t)
                                log(f"SOLD AT HALF {acct} {m['id']} {t['side']} @ {bid} (paid {t['price']}) pnl {pnl:+.2f}")
                    # v2.9 "-double" accounts: sell once the contract is worth 2x what we paid (max 99c)
                    for t in [t for t in st["pending"] if t.get("book") == v + "-double" and t["market"] == m["id"]]:
                        other = m["down_ask"] if t["side"] == "up" else m["up_ask"]
                        if other is None:
                            continue
                        bid = round(1 - other, 4)
                        prev = float(t["last_bid"]) if t.get("last_bid") is not None else 0.0
                        t["last_bid"] = bid
                        if min(bid, prev) >= min(2 * float(t["price"]), 0.99):     # two checks in a row agree
                            n = int(t["contracts"]); sf = fee(v, bid, n)
                            pnl = n * bid - sf - float(t["cost"]) - float(t["fee"])
                            acct = t["book"]
                            st["bankroll"][acct] = round(st["bankroll"][acct] + pnl, 2)
                            t.update(status=f"sold-at-double {bid*100:.0f}c", result="WIN" if pnl > 0 else "LOSS",
                                     pnl=round(pnl, 2), bankroll_after=st["bankroll"][acct])
                            append_csv(TRADES, TRADE_COLS, t)
                            st["pending"].remove(t)
                            log(f"SOLD AT DOUBLE {acct} {m['id']} {t['side']} @ {bid} (paid {t['price']}) pnl {pnl:+.2f}")
                    # pair idea: both sides cheap at once
                    ua, da = m["up_ask"], m["down_ask"]
                    if ua and da and ua < CFG["pair_each_under"] and da < CFG["pair_each_under"] and key not in st["pair_windows"]:
                        f = fee(v, ua, 1) + fee(v, da, 1)
                        append_csv(PAIRS, PAIR_COLS, {"venue": v, "window_close_utc": iso(m["close"]), "market": m["id"],
                                   "seen_utc": iso(now()), "minutes_left": round(left, 2), "up_ask": ua, "down_ask": da,
                                   "total": round(ua + da, 4), "fee_per_pair": f,
                                   "profit_per_pair_if_filled": round(1 - ua - da - f, 4)})
                        st["pair_windows"].append(key)
                        log(f"PAIR seen {v} {m['id']} up {ua} + down {da}")
                    # main rule
                    ch = st.get("challenge", {}).get(v, {})
                    ch_ok = ch.get("status") == "active" and not any(t.get("book") == v + "-challenge" for t in st["pending"])
                    if key in st["done_windows"] or (all(v + s_ in sess["stopped"] for s_ in CFG["accounts"]) and not ch_ok):
                        continue
                    if not (CFG["min_left"] <= left <= CFG["max_left"]):
                        continue
                    sd = 1 if price > m["strike"] else -1
                    cr = crosses.setdefault(key, [sd, 0])
                    if sd != cr[0]:
                        cr[0], cr[1] = sd, cr[1] + 1
                    cushion = abs(price - m["strike"])
                    if cushion <= CFG["min_cushion"]:
                        continue
                    side = "up" if price > m["strike"] else "down"
                    fair = fair_up if side == "up" else 1 - fair_up
                    ask = ua if side == "up" else da
                    if not ask or ask <= 0 or ask >= 1:
                        continue
                    edge = fair - ask
                    cal_edge = calib_fair(fair) - ask if "-calib" in CFG["accounts"] else -1
                    gate = CFG["min_edge"]
                    if "-mix" in CFG["accounts"]:
                        gate = min(gate, CFG.get("mix_min_edge", {}).get(v, gate))
                    if edge < gate and cal_edge < CFG["min_edge"]:
                        continue
                    main_ok = edge >= CFG["min_edge"]   # v2.12: below this only the -mix account may buy
                    if edge < gate:
                        main_ok = False   # only -calib can buy here
                    if CFG["max_edge"] is not None and edge > CFG["max_edge"]:
                        log(f"SKIP {v} {m['id']}: discount {edge*100:.0f}c is too big to trust (likely a price spike)")
                        continue
                    bought = False; bought_mix = False
                    for suf, pct in CFG["accounts"].items():
                        acct = v + suf
                        n = int(st["bankroll"][acct] * pct // ask)
                        if suf in ("-real", "-fast"):
                            continue   # v2.15/v2.18: decided separately, see real_wait / fast_fill
                        if suf == "-calib":
                            akey = acct + "|" + key
                            if not (CFG["min_edge"] <= cal_edge <= (CFG["max_edge"] or 9)) or akey in st.setdefault("done_acct", []):
                                continue
                        elif suf == "-mix":
                            akey = acct + "|" + key
                            if edge < CFG.get("mix_min_edge", {}).get(v, CFG["min_edge"]) or akey in st.setdefault("done_acct", []):
                                continue
                        elif not main_ok:
                            continue
                        if acct in sess["stopped"] or acct in st.get("paused", {}) or n < 1:
                            continue
                        if suf in ("-safe", "-careful") and fair < CFG.get("safe_min_fair", 0):
                            continue
                        if suf == "-careful":
                            if cr[1] >= CFG.get("careful_max_crosses", 99):
                                log(f"CAREFUL skip {m['id']}: BTC crossed the start price {cr[1]} times (choppy)")
                                continue
                            cool = st.get("cooloff", {}).get(acct)
                            if cool and now() < parse_t(cool):
                                continue
                        t = {"venue": v, "book": acct, "window_close_utc": iso(m["close"]), "market": m["id"], "entered_utc": iso(now()),
                             "side": side, "minutes_left": round(left, 2), "btc_price": price, "strike": m["strike"],
                             "cushion": round(cushion, 2), "sigma": round(sigma, 2), "fair": round(fair, 4), "price": ask,
                             "edge": round(edge, 4), "contracts": n, "cost": round(n * ask, 2), "fee": fee(v, ask, n),
                             "status": "open", "rules": RULES_TAG()}
                        st["pending"].append(t)
                        if suf in ("-mix", "-calib"):
                            st["done_acct"].append(acct + "|" + key); bought_mix = True
                        else:
                            bought = True
                        log(f"PAPER BUY {acct} {m['id']} {side} x{n} @ {ask} (fair {fair:.2f}, edge {edge:+.2f}, {left:.1f} min left, cushion ${cushion:.0f})")
                    if ch_ok and main_ok:
                        acct = v + "-challenge"; cash = st["bankroll"][acct]
                        n = int(cash // ask)
                        while n > 0 and n * ask + fee(v, ask, n) > cash:
                            n -= 1
                        if n > 0:
                            st["pending"].append({"venue": v, "book": acct, "window_close_utc": iso(m["close"]), "market": m["id"],
                                "entered_utc": iso(now()), "side": side, "minutes_left": round(left, 2), "btc_price": price,
                                "strike": m["strike"], "cushion": round(cushion, 2), "sigma": round(sigma, 2), "fair": round(fair, 4),
                                "price": ask, "edge": round(edge, 4), "contracts": n, "cost": round(n * ask, 2),
                                "fee": fee(v, ask, n), "status": "open", "rules": RULES_TAG()})
                            ch["trades"] += 1; bought = True
                            log(f"PAPER BUY {acct} {m['id']} {side} x{n} @ {ask} (all-in ${cash:.2f})")
                    if bought:
                        st["done_windows"].append(key)
                    if main_ok and "-fast" in CFG["accounts"] and (v + "-fast") in st["bankroll"] \
                            and f"{v}-fast|{key}" not in st.setdefault("done_acct", []):
                        st["done_acct"].append(f"{v}-fast|{key}")
                        fast_fill(st, sess, btc, v, m, side, ask, sigma, loop_t)
                    if main_ok and "-real" in CFG["accounts"] and (v + "-real") in st["bankroll"] \
                            and f"{v}-real|{key}" not in st.setdefault("done_acct", []):
                        st["done_acct"].append(f"{v}-real|{key}")
                        st.setdefault("real_wait", []).append({"venue": v, "market": m["id"], "side": side, "price": ask,
                            "close": iso(m["close"]), "utc": iso(now()), "due": time.time() + CFG.get("real_delay_s", 1)})
                    if (bought or bought_mix) and CFG.get("delay_check_s"):
                        st.setdefault("delay", []).append({"venue": v, "market": m["id"], "side": side, "price": ask,
                            "fair": round(fair, 4), "utc": iso(now()), "due": time.time() + CFG["delay_check_s"]})
                    if (bought or bought_mix) and v == "polymarket" and m.get("tokens"):
                        try:
                            dep = poly_depth(m["tokens"][0 if side == "up" else 1], ask)
                            want = max([int(t["contracts"]) for t in st["pending"] if t["market"] == m["id"]] or [0])
                            append_csv(os.path.join(DATA, "depth.csv"), ["utc", "market", "side", "price", "contracts_for_sale", "biggest_order"],
                                       {"utc": iso(now()), "market": m["id"], "side": side, "price": ask,
                                        "contracts_for_sale": dep, "biggest_order": want})
                        except Exception as e:
                            log(f"poly depth check failed: {e}")
                    if bought or bought_mix:
                        if v == "kalshi":
                            try:
                                dep = kalshi_depth(m["id"], side, ask)
                                want = max([int(t["contracts"]) for t in st["pending"] if t["market"] == m["id"]] or [0])
                                append_csv(os.path.join(DATA, "depth.csv"), ["utc", "market", "side", "price", "contracts_for_sale", "biggest_order"],
                                           {"utc": iso(now()), "market": m["id"], "side": side, "price": ask,
                                            "contracts_for_sale": dep, "biggest_order": want})
                            except Exception as e:
                                log(f"depth check failed: {e}")
        settle(st, btc)
        challenge_tick(st)
        guard(st)
        for v in list(st["bankroll"]):
            if v not in sess["stopped"] and not v.endswith("-challenge"):
                # v2.6: the -10% stop counts money actually lost, not trades still open
                # (before, one loss plus one open 6% bet looked like -12% and stopped the 6% account).
                open_cost = 0 if CFG.get("stop_on_realized") else sum(float(t["cost"]) + float(t["fee"]) for t in st["pending"] if t.get("book", t["venue"]) == v)
                worst = st["bankroll"][v] - open_cost
                if worst <= sess["start_bankroll"].get(v, CFG["start_bankroll"]) * (1 + CFG["session_stop"]):
                    sess["stopped"][v] = iso(now())
                    log(f"STOP {v}: down 10% for this session, no more buys tonight")
        if time.time() - last_save > 60:
            save_state(st); last_save = time.time()
        if time.time() - last_commit > 900:
            checkpoint("results update"); last_commit = time.time()
        gap = CFG["poll_seconds_open"] if st["pending"] else CFG["poll_seconds"]
        if in_window and CFG.get("poll_seconds_window"):
            gap = min(gap, CFG["poll_seconds_window"])
        time.sleep(max(0.5, gap - (time.time() - loop_t)))
    # let the last windows finish and settle
    deadline = time.time() + 10 * 60
    while st["pending"] and time.time() < deadline:
        settle(st, btc, force_proxy=time.time() > deadline - 60)
        time.sleep(30)
    sess["ended"] = iso(now()); sess["end_bankroll"] = dict(st["bankroll"])
    save_state(st)
    log(f"Done. Bankrolls: {st['bankroll']}")
    checkpoint("results " + now().strftime("%Y-%m-%d"))


if __name__ == "__main__":
    run(float(sys.argv[1]) if len(sys.argv) > 1 else 340)
