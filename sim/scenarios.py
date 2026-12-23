#!/usr/bin/env python3
"""
Scenario tester: runs the REAL bot.py loop against made-up Bitcoin paths and
made-up Kalshi prices, on a fake clock, so a day takes seconds. Nothing here
touches the internet or the real data files.

Each scenario changes one thing about the world (calm, choppy, spikes, crashes,
outages, a market that is smarter than our model...) and we check what the bot
does and whether anything breaks.
"""
import csv, importlib, json, math, os, random, shutil, sys, tempfile
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


class Clock:
    def __init__(self, t0):
        self.t = float(t0)

    def time(self):
        return self.t

    def sleep(self, s):
        self.t += max(0.0, s)


class World:
    """One made-up day of Bitcoin, second by second, and a Kalshi-like market on it."""

    def __init__(self, t0, hours, seed, sigma=30.0, drift=0.0, jump_rate=0.0, jump_size=0.0,
                 revert=0.0, bad_tick_rate=0.0, crash_windows=0.0, lag=(5, 25), noise=0.02,
                 market_knows_jumps=False, coinbase_outage=0.0, kalshi_outage=0.0, result_delay=0.0,
                 spread_blowout=0.0, vol_regime=False):
        r = random.Random(seed)
        self.r, self.t0, self.n = r, int(t0), int(hours * 3600) + 3600
        self.sigma, self.jump_rate, self.jump_size = sigma, jump_rate, jump_size
        self.noise, self.lag, self.market_knows_jumps = noise, lag, market_knows_jumps
        self.bad_tick_rate, self.spread_blowout = bad_tick_rate, spread_blowout
        p = [60000.0]
        per_s = sigma / math.sqrt(60)
        vol_mult = 1.0
        for i in range(1, self.n):
            if vol_regime and i % 1800 == 0:
                vol_mult = r.choice([0.5, 1.0, 1.0, 2.0, 3.0])
            step = r.gauss(drift / 60, per_s * vol_mult)
            if jump_rate and r.random() < jump_rate / 60:
                step += r.choice([-1, 1]) * jump_size * r.uniform(0.5, 1.5)
            if revert:       # chop: pulled back toward the window's start price
                w0 = (self.t0 + i) - (self.t0 + i) % 900
                anchor = p[min(len(p) - 1, max(0, w0 - self.t0))]
                step += -revert * (p[-1] - anchor) / 60
            p.append(p[-1] + step)
        # crashes: in some windows, a sudden $300-600 move against the favourite with ~2 min left
        for w in range(self.t0 - self.t0 % 900 + 900, self.t0 + self.n - 900, 900):
            if r.random() < crash_windows:
                at = w + 900 - r.randint(60, 150) - self.t0
                if 0 < at < self.n:
                    s0 = w - self.t0
                    sign = -1 if p[at] > p[max(s0, 0)] else 1
                    size = r.uniform(300, 600)
                    for j in range(at, self.n):
                        p[j] += sign * size
        self.p = p
        self.outage = set()
        for kind, frac in (("coinbase", coinbase_outage), ("kalshi", kalshi_outage)):
            k = 0
            while k < self.n:
                if r.random() < frac / 30:
                    for j in range(k, min(self.n, k + 300)):
                        self.outage.add((kind, j))
                    k += 300
                k += 60
        self.result_delay = result_delay
        self.win_noise = {}
        self.realized_sigma = sigma

    def i(self, t):
        return max(0, min(self.n - 1, int(t) - self.t0))

    def price(self, t):
        if ("coinbase", self.i(t)) in self.outage:
            return None
        x = self.p[self.i(t)]
        if self.bad_tick_rate and self.r.random() < self.bad_tick_rate:
            x += self.r.choice([-1, 1]) * self.r.uniform(80, 200)       # one bad print
        return x

    def fair_up(self, t, strike):
        """What a well-informed market thinks 'up' is worth (lagged a few seconds)."""
        tl = t - self.r.uniform(*self.lag)
        x = self.p[self.i(tl)]
        left = max(1.0, (t - t % 900 + 900) - tl) / 60
        s = self.sigma * math.sqrt(left)
        if not (self.market_knows_jumps and self.jump_rate):
            return phi((x - strike) / s)
        # market correctly prices the jumps: average over number/direction of jumps
        lam = self.jump_rate * left
        tot, pk = 0.0, math.exp(-lam)
        for k in range(0, 8):
            if k > 0:
                pk *= lam / k
            sub = 0.0
            for ups in range(k + 1):
                c = math.comb(k, ups) / 2 ** k
                sub += c * phi((x - strike + (2 * ups - k) * self.jump_size) / s)
            tot += pk * sub
        return tot

    def market(self, t):
        if ("kalshi", self.i(t)) in self.outage:
            return []
        w = int(t) - int(t) % 900
        strike = self.p[self.i(w)]
        f = self.fair_up(t, strike)
        if w not in self.win_noise:              # each window has its own sticky mispricing
            self.win_noise[w] = self.r.gauss(0, self.noise)
        n = self.win_noise[w] + self.r.gauss(0, 0.005)
        up = min(0.99, max(0.01, round(f + 0.01 + n, 2)))
        dn = min(0.99, max(0.01, round(1 - f + 0.01 - n, 2)))
        if self.spread_blowout and self.r.random() < self.spread_blowout:
            if self.r.random() < 0.5:
                up = 0.99
            else:
                dn = 0.99
        return [{"venue": "kalshi", "id": f"SIM-{w}", "open": datetime.fromtimestamp(w, timezone.utc),
                 "close": datetime.fromtimestamp(w + 900, timezone.utc), "strike": strike,
                 "up_ask": up, "down_ask": dn}]

    def result(self, mid, t):
        w = int(mid.split("-")[1])
        if t < w + 900 + self.result_delay:
            return None
        return "up" if self.p[self.i(w + 899)] > self.p[self.i(w)] else "down"


def run_scenario(name, hours=24, seed=1, cfg=None, **kw):
    tmp = tempfile.mkdtemp(prefix="sim-")
    os.environ.pop("AUTOCOMMIT", None); os.environ.pop("ALERT_ISSUE", None)
    import bot
    bot = importlib.reload(bot)
    bot.DATA = tmp
    bot.STATE, bot.TRADES = os.path.join(tmp, "state.json"), os.path.join(tmp, "trades.csv")
    bot.PAIRS, bot.CHALLENGE = os.path.join(tmp, "pairs.csv"), os.path.join(tmp, "challenge.csv")
    bot.CFG["venues"] = ["kalshi"]
    for k, v in (cfg or {}).items():
        if isinstance(v, dict):
            bot.CFG[k].update(v)
        else:
            bot.CFG[k] = v
    t0 = datetime(2027, 1, 4, 5, 0, tzinfo=timezone.utc).timestamp()   # midnight ET
    clock = Clock(t0)
    world = World(t0 - 3600, hours + 1, seed, **kw)      # one extra hour first so sigma has history
    bot.time = clock
    bot.now = lambda: datetime.fromtimestamp(clock.t, timezone.utc)

    class FakeBtc(bot.Btc):
        def price(self):
            return world.price(clock.t)

        def refresh_candles(self):
            m0 = int(clock.t) - int(clock.t) % 60
            for k in range(m0 - 70 * 60, m0, 60):
                if k >= world.t0 - 3600:
                    self.candles[k] = (world.p[world.i(k)], world.p[world.i(k + 59)])
    bot.Btc = FakeBtc
    bot.kalshi_depth = lambda *a: None
    def fake_book(v, m, side, lag=0.4):   # v2.18 "-fast": the book as it looks ~0.4 s later
        for x in world.market(clock.t + lag):
            if x["id"] == m["id"]:
                return (x["up_ask"] if side == "up" else x["down_ask"]), 10 ** 6
        return None, 0
    bot.book_side = fake_book
    bot.VENUES = {"kalshi": (lambda b: world.market(clock.t), lambda mid: world.result(mid, clock.t))}
    out = open(os.path.join(tmp, "log.txt"), "w")
    real_print = print
    bot.print = lambda *a, **k: real_print(*a, file=out)
    bot.run(hours * 60)
    out.close()
    st = json.load(open(bot.STATE))
    trades = list(csv.DictReader(open(bot.TRADES))) if os.path.exists(bot.TRADES) else []
    log = open(os.path.join(tmp, "log.txt")).read()
    ch = list(csv.DictReader(open(bot.CHALLENGE))) if os.path.exists(bot.CHALLENGE) else []
    problems = check(trades, st, log, world)
    shutil.rmtree(tmp, ignore_errors=True)
    return {"name": name, "seed": seed, "trades": trades, "state": st, "log": log, "challenge": ch,
            "problems": problems}


def check(trades, st, log, world):
    """Things that should never happen, whatever the market does."""
    bad = []
    seen = set()
    for t in trades:
        key = (t["book"], t["market"])
        if key in seen:
            bad.append(f"two buys in one window: {key}")
        seen.add(key)
        if not (1.9 <= float(t["minutes_left"]) <= 6.1):
            bad.append(f"bought outside 2-6 min: {t['market']} {t['minutes_left']}")
        if float(t["cushion"]) <= 25:
            bad.append(f"cushion too small: {t['market']}")
        lo = 0.06 if t["book"].endswith(("-real", "-fast")) else 0.05 if t["book"].endswith("-mix") else 0.08
        if float(t["edge"]) < lo - 1e-9 or (float(t["edge"]) > 0.25 + 1e-9 and not t["book"].endswith(("-real", "-fast"))):
            bad.append(f"edge outside 8-25c: {t['market']} {t['edge']}")
        if t["result"] == "WIN" and "sold" not in t["status"] and abs(float(t["pnl"]) - (int(t["contracts"]) - float(t["cost"]) - float(t["fee"]))) > 0.011:
            bad.append(f"win paid wrong amount: {t['market']}")
        if t["status"].startswith("settled"):
            truth = world.result(t["market"], 1e12)
            if (truth == t["side"]) != (t["result"] == "WIN"):
                bad.append(f"settled wrong: {t['market']} {t['status']}")
    for acct, b in st["bankroll"].items():
        if b < 0:
            bad.append(f"negative bankroll {acct} {b}")
    if st["pending"]:
        bad.append(f"{len(st['pending'])} trades never settled")
    if "Traceback" in log:
        bad.append("crash")
    return bad


SCENARIOS = {
    "calm, steady trend (like last night)": dict(sigma=25, drift=3),
    "normal day": dict(sigma=35),
    "choppy: price keeps returning to the start line": dict(sigma=45, revert=0.6),
    "wild day (3x normal moves)": dict(sigma=100),
    "volatility switches every 30 min": dict(sigma=35, vol_regime=True),
    "Coinbase bad prints (spikes like 7:15 AM)": dict(sigma=35, bad_tick_rate=0.01),
    "flash moves late in 1 of 10 windows": dict(sigma=35, crash_windows=0.10),
    "news jumps the market sees coming": dict(sigma=30, jump_rate=0.05, jump_size=150, market_knows_jumps=True),
    "data outages + late Kalshi results": dict(sigma=35, coinbase_outage=0.05, kalshi_outage=0.05, result_delay=2400),
    "Kalshi spread blowouts (one bad quote)": dict(sigma=35, spread_blowout=0.02),
    "efficient market (no lag, tiny noise)": dict(sigma=35, lag=(0, 1), noise=0.005),
}


def summarize(results):
    by = {}
    for r in results:
        b = by.setdefault(r["name"], {"days": 0, "trades": 0, "wins": 0, "pnl3": 0.0, "pnl6": 0.0, "worst3": 0.0,
                                      "worst_day3": 0.0, "stops": 0, "skips": 0, "ch_hit": 0, "ch_bust": 0,
                                      "ch_sells": 0, "ch_sell_then_would_win": 0, "problems": []})
        b["days"] += 1
        main = [t for t in r["trades"] if t["book"] == "kalshi"]
        b["trades"] += len(main); b["wins"] += sum(t["result"] == "WIN" for t in main)
        b["pnl3"] += r["state"]["bankroll"]["kalshi"] - 400
        b["pnl6"] += r["state"]["bankroll"]["kalshi-6pct"] - 400
        b["worst_day3"] = min(b["worst_day3"], r["state"]["bankroll"]["kalshi"] - 400)
        run, worst = 0, 0
        for t in main:
            run = run + 1 if t["result"] == "LOSS" else 0
            worst = max(worst, run)
        b["worst3"] = max(b["worst3"], worst)
        b["stops"] += r["log"].count("STOP ")
        b["skips"] += r["log"].count("SKIP ")
        chs = r["state"]["challenge"]["kalshi"]["status"]
        b["ch_hit"] += chs == "HIT"; b["ch_bust"] += chs == "BUST"
        sells = [t for t in r["trades"] if "sold-at-half" in t["status"]]
        b["ch_sells"] += len(sells)
        b["problems"] += [f"seed {r['seed']}: {p}" for p in r["problems"]]
    return by


if __name__ == "__main__":
    seeds = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    hours = float(sys.argv[2]) if len(sys.argv) > 2 else 24
    only = sys.argv[3] if len(sys.argv) > 3 else None
    results = []
    for name, kw in SCENARIOS.items():
        if only and only not in name:
            continue
        for s in range(seeds):
            results.append(run_scenario(name, hours=hours, seed=s, **kw))
            print(f"done {name} seed {s}", file=sys.stderr, flush=True)
    by = summarize(results)
    rows = []
    for name, b in by.items():
        wr = b["wins"] / b["trades"] if b["trades"] else 0
        rows.append({"scenario": name, "days": b["days"], "trades": b["trades"], "win_rate": round(wr, 3),
                     "avg_day_3pct": round(b["pnl3"] / b["days"], 2), "worst_day_3pct": round(b["worst_day3"], 2),
                     "avg_day_6pct": round(b["pnl6"] / b["days"], 2), "longest_losing_streak": b["worst3"],
                     "stop_triggers": b["stops"], "spike_skips": b["skips"], "challenge_hit_days": b["ch_hit"],
                     "challenge_bust_days": b["ch_bust"], "challenge_early_sells": b["ch_sells"],
                     "problems": len(b["problems"])})
        for p in b["problems"][:5]:
            print("PROBLEM", name, p)
    w = csv.DictWriter(sys.stdout, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
