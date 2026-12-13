#!/usr/bin/env python3
"""
Real-history check of the fair-value formula (runs on GitHub, needs Coinbase).
Downloads N days of real 1-minute BTC candles and, for every 15-minute window,
looks at the moments the bot could have bought (2-6 min left, cushion > $25).
It compares the formula's chance of winning with how often that side really won,
split by calm/normal/wild hours and by how choppy the window had been.
If the formula says 80% but real life says 72%, buying 8c under "fair" is break-even.
"""
import csv, json, math, os, sys, time, urllib.request
from datetime import datetime, timezone, timedelta

DAYS = int(sys.argv[1]) if len(sys.argv) > 1 else 90
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def get(url):
    for i in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "paper-bot/1.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.loads(r.read().decode())
        except Exception as e:
            time.sleep(2 + 2 * i)
    return []


end = int(time.time()) // 60 * 60
start = end - DAYS * 86400
c = {}
t = start
while t < end:
    t2 = min(end, t + 300 * 60)
    d = get(f"https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=60"
            f"&start={datetime.fromtimestamp(t, timezone.utc).isoformat()}&end={datetime.fromtimestamp(t2, timezone.utc).isoformat()}")
    for row in d or []:
        c[int(row[0])] = (float(row[3]), float(row[4]))     # open, close
    t = t2
    time.sleep(0.35)
print(f"candles: {len(c)}", file=sys.stderr)

rows = []
w = start - start % 900 + 900
while w + 900 <= end:
    if not all((w + 60 * k) in c for k in range(15)) or not all((w - 60 * k) in c for k in range(1, 61)):
        w += 900; continue
    moves = [c[w - 60 * k][1] - c[w - 60 * k][0] for k in range(1, 61)]
    m = sum(moves) / 60
    strike = c[w][0]
    final = c[w + 840][1]
    hour_et = (datetime.fromtimestamp(w, timezone.utc) - timedelta(hours=5)).hour
    path = [c[w + 60 * k][1] for k in range(15)]
    for left in (6, 5, 4, 3, 2):
        k = 15 - left                       # minutes finished so far
        # sigma from the 60 minutes before this moment
        mv = [c[w + 60 * (k - j)][1] - c[w + 60 * (k - j)][0] if (w + 60 * (k - j)) in c else None for j in range(1, 61)]
        mv = [x for x in mv if x is not None]
        if len(mv) < 30:
            continue
        mu = sum(mv) / len(mv)
        sigma = max(5.0, math.sqrt(sum((x - mu) ** 2 for x in mv) / (len(mv) - 1)))
        price = path[k - 1]
        cushion = abs(price - strike)
        if cushion <= 25:
            continue
        side_up = price > strike
        fair = phi(cushion / (sigma * math.sqrt(left)))
        won = (final > strike) == side_up
        crosses = sum(1 for a, b in zip([strike] + path[:k - 1], path[:k]) if (a - strike) * (b - strike) < 0)
        rows.append({"window": w, "left": left, "sigma": round(sigma, 1), "fair": round(fair, 4), "won": int(won),
                     "crosses": crosses, "hour_et": hour_et})
    w += 900

os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "calibration_points.csv"), "w", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)


def table(key, label):
    g = {}
    for r in rows:
        g.setdefault(key(r), []).append(r)
    out = []
    for k in sorted(g):
        rs = g[k]
        fair = sum(r["fair"] for r in rs) / len(rs)
        real = sum(r["won"] for r in rs) / len(rs)
        out.append({"split": label, "group": k, "moments": len(rs), "formula_says": round(fair, 3),
                    "really_won": round(real, 3), "gap_cents": round((real - fair) * 100, 1)})
    return out


sig_cut = sorted(r["sigma"] for r in rows)
lo, hi = sig_cut[len(sig_cut) // 3], sig_cut[2 * len(sig_cut) // 3]
res = []
res += table(lambda r: f"{int(r['fair']*10)*10}-{int(r['fair']*10)*10+10}%", "by formula chance")
res += table(lambda r: "1 calm" if r["sigma"] < lo else ("3 wild" if r["sigma"] > hi else "2 normal"), f"by volatility (calm<{lo:.0f}, wild>{hi:.0f} $/min)")
res += table(lambda r: "0 crosses" if r["crosses"] == 0 else ("1-2 crosses" if r["crosses"] <= 2 else "3+ crosses (choppy)"), "by chop so far in window")
res += table(lambda r: f"{r['left']} min left", "by minutes left")
res += table(lambda r: f"{r['hour_et']:02d}:00 ET", "by hour")
res += table(lambda r: "all", f"all ({DAYS} days)")
with open(os.path.join(OUT, "calibration.csv"), "w", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=list(res[0].keys())); wr.writeheader(); wr.writerows(res)
for r in res:
    print(r)
