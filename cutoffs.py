#!/usr/bin/env python3
"""
Replays every saved price check (data/snapshots) to answer:
"what if the 'cents under fair value' rule had been X cents instead of 8?"

For each venue and each cutoff from 0c to 10c it takes the first check in each
window that passes every other rule (2-6 min left, cushion over $25) and is at
least X cents under fair value, buys the favoured side with a fixed $12 bet
(3% of $400), and scores it against how the window actually ended.
Writes data/cutoffs.csv.  Pretend money only.
"""
import csv, glob, os, sys
from collections import defaultdict
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import bot

BET = 12.0
CUTS = list(range(0, 11))


def outcome(rs, settled):
    key = (rs[0]["venue"], rs[0]["market"])
    if key in settled:
        return settled[key]
    last = min(rs, key=lambda r: float(r["minutes_left"]))
    if float(last["minutes_left"]) > 0.5:
        return None                      # no data near the end of this window
    for col, side in (("up_ask", "up"), ("down_ask", "down")):
        try:
            x = float(last[col])
        except ValueError:
            continue
        if x >= 0.9:
            return side
        if x <= 0.1:
            return "down" if side == "up" else "up"
    return "up" if float(last["btc"]) > float(last["strike"]) else "down"


def main():
    D = os.path.join(ROOT, "data")
    rows = []
    for f in sorted(glob.glob(os.path.join(D, "snapshots", "*.csv"))):
        with open(f) as fh:
            # Kalshi prices before v2.8 came from a delayed price list: only count live order-book rows
            rows += [r for r in csv.DictReader(fh) if r.get("venue") != "kalshi" or r.get("price_source") == "order-book"]
    settled = {}
    for tp in [os.path.join(D, "trades.csv")] + sorted(glob.glob(os.path.join(D, "archive", "trades-*.csv"))):
        if not os.path.exists(tp):
            continue
        for t in csv.DictReader(open(tp)):
            if t.get("result") in ("WIN", "LOSS"):
                settled[(t["venue"], t["market"])] = t["side"] if t["result"] == "WIN" else ("down" if t["side"] == "up" else "up")
    wins = defaultdict(list)
    for r in rows:
        wins[(r["venue"], r["market"])].append(r)
    out = {(v, c): {"trades": 0, "wins": 0, "pnl": 0.0, "paid": 0.0, "fair": 0.0} for v in bot.CFG["venues"] for c in CUTS}
    scored = defaultdict(int)
    for (v, mk), rs in wins.items():
        oc = outcome(rs, settled)
        if oc is None:
            continue
        scored[v] += 1
        rs = sorted(rs, key=lambda r: r["utc"])
        for c in CUTS:
            for r in rs:
                m = float(r["minutes_left"])
                if not (bot.CFG["min_left"] <= m <= bot.CFG["max_left"]):
                    continue
                b, k = float(r["btc"]), float(r["strike"])
                if abs(b - k) <= bot.CFG["min_cushion"]:
                    continue
                side = "up" if b > k else "down"
                fu = float(r["fair_up"]); fair = fu if side == "up" else 1 - fu
                try:
                    a = float(r["up_ask"] if side == "up" else r["down_ask"])
                except ValueError:
                    continue
                if not (0 < a < 1) or fair - a < c / 100 - 1e-9:
                    continue
                n = int(BET // a)
                if n < 1:
                    break
                pnl = (n if oc == side else 0) - n * a - bot.fee(v, a, n)
                x = out[(v, c)]
                x["trades"] += 1; x["wins"] += oc == side; x["pnl"] += pnl; x["paid"] += a; x["fair"] += fair
                break
    # Discount buckets: does a bigger discount win more often?  For each window and
    # bucket, the first check whose discount falls inside that bucket.
    BUCKETS = [(-1.0, 0.0, "below fair (no discount)"), (0.0, 0.02, "0-2c"), (0.02, 0.04, "2-4c"), (0.04, 0.06, "4-6c"),
               (0.06, 0.08, "6-8c"), (0.08, 0.10, "8-10c"), (0.10, 0.15, "10-15c"), (0.15, 1.0, "15c+")]
    bk = {(v, b[2]): {"chances": 0, "wins": 0, "pnl": 0.0, "paid": 0.0, "fair": 0.0} for v in bot.CFG["venues"] for b in BUCKETS}
    for (v, mk), rs in wins.items():
        oc = outcome(rs, settled)
        if oc is None:
            continue
        seen = set()
        for r in sorted(rs, key=lambda r: r["utc"]):
            m = float(r["minutes_left"])
            if not (bot.CFG["min_left"] <= m <= bot.CFG["max_left"]):
                continue
            b, k = float(r["btc"]), float(r["strike"])
            if abs(b - k) <= bot.CFG["min_cushion"]:
                continue
            side = "up" if b > k else "down"
            fu = float(r["fair_up"]); fair = fu if side == "up" else 1 - fu
            try:
                a = float(r["up_ask"] if side == "up" else r["down_ask"])
            except ValueError:
                continue
            if not (0 < a < 1):
                continue
            e = fair - a
            for lo, hi, name in BUCKETS:
                if lo <= e < hi and name not in seen:
                    seen.add(name)
                    n = int(BET // a)
                    if n < 1:
                        break
                    x = bk[(v, name)]
                    x["chances"] += 1; x["wins"] += oc == side
                    x["pnl"] += (n if oc == side else 0) - n * a - bot.fee(v, a, n); x["paid"] += a; x["fair"] += fair
                    break
    with open(os.path.join(D, "discounts.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["venue", "discount", "order", "trades", "wins", "losses", "win_rate", "avg_price", "avg_fair", "pnl"])
        for i, (v, (lo, hi, name)) in enumerate([(v, b) for v in bot.CFG["venues"] for b in BUCKETS]):
            x = bk[(v, name)]; n = x["chances"]
            w.writerow([v, name, i, n, x["wins"], n - x["wins"], round(x["wins"] / n, 4) if n else "",
                        round(x["paid"] / n, 4) if n else "", round(x["fair"] / n, 4) if n else "", round(x["pnl"], 2)])
    with open(os.path.join(D, "cutoffs.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["venue", "cutoff_cents", "windows_scored", "trades", "wins", "losses", "win_rate", "avg_price", "avg_fair", "pnl"])
        for (v, c), x in out.items():
            n = x["trades"]
            w.writerow([v, c, scored[v], n, x["wins"], n - x["wins"], round(x["wins"] / n, 4) if n else "",
                        round(x["paid"] / n, 4) if n else "", round(x["fair"] / n, 4) if n else "", round(x["pnl"], 2)])


if __name__ == "__main__":
    main()
