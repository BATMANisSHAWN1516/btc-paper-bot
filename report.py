#!/usr/bin/env python3
"""Builds README.md (results you can read in the GitHub app) and data/summary.json."""
import csv, json, os, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(ROOT, "data")

CH_OUT = ["day", "venue", "start", "end", "result", "trades", "wins", "today", "kept_as_pay", "tomorrow_starts_with", "you_add_tomorrow"]


def carry(end, result, target=37.70, seed=10.0):
    """Hit days: $37.70 is pay, anything above it funds tomorrow's $10 seed."""
    end = float(end)
    pay = target if result == "HIT" else 0.0
    extra = round(max(0.0, end - target), 2) if result == "HIT" else 0.0
    nxt = extra if result == "HIT" else end
    return [pay, round(max(seed, nxt), 2), round(max(0.0, seed - nxt), 2)]


def rows(name):
    p = os.path.join(D, name)
    return list(csv.DictReader(open(p))) if os.path.exists(p) else []

subprocess.run([sys.executable, os.path.join(ROOT, "cutoffs.py")], check=False)
subprocess.run([sys.executable, os.path.join(ROOT, "exits.py")], check=False)  # Dec 18: keep the exit replay fresh. Undo: delete this line
trades, pairs = rows("trades.csv"), rows("pairs.csv")
st = json.load(open(os.path.join(D, "state.json"))) if os.path.exists(os.path.join(D, "state.json")) else {}
summ = {"venues": {}, "pairs": len(pairs), "trades": trades[-200:], "pair_rows": pairs[-100:],
        "sessions": st.get("sessions", [])[-30:], "pending": st.get("pending", [])}
lines = ["# BTC 15-minute paper-trading bot", "",
         "**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).", ""]
lines += ["| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |", "|---|---|---|---|---|---|---|"]
lines_note = "Accounts ending in -6pct copy the same trades with 6% bets instead of 3%."
for r in trades:
    r.setdefault("book", r["venue"]); r["book"] = r["book"] or r["venue"]
books = ["kalshi", "polymarket"] + sorted(({r["book"] for r in trades} | set(st.get("bankroll", {}))) - {"kalshi", "polymarket"})
books = [b for b in books if not b.endswith("-challenge")]
for v in books:
    t = [r for r in trades if r["book"] == v]
    w = sum(r["result"] == "WIN" for r in t)
    pnl = sum(float(r["pnl"]) for r in t)
    avgp = sum(float(r["price"]) for r in t) / len(t) if t else 0
    avgf = sum(float(r["fair"]) for r in t) / len(t) if t else 0
    br = st.get("bankroll", {}).get(v, 500)
    summ["venues"][v] = {"trades": len(t), "wins": w, "pnl": round(pnl, 2), "avg_price": round(avgp, 3),
                         "avg_fair": round(avgf, 3), "bankroll": br}
    lines.append(f"| {v} | {len(t)} | {w} | {(w/len(t)*100 if t else 0):.0f}% | {avgp*100:.0f}¢ (fair said {avgf*100:.0f}¢) | ${pnl:+.2f} | ${br:.2f} |")
lines += ["", lines_note, "", "**How to read it:** the price you pay is what the market thinks the odds are. "
          "If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. "
          "If not, there's no edge.", "", "## Last 25 trades", "",
          "| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |", "|---|---|---|---|---|---|---|---|"]
for r in [r for r in trades if r["book"] == r["venue"]][-25:][::-1]:
    lines.append(f"| {r['window_close_utc'][5:16]} | {r['venue']} | {r['side']} | {r['minutes_left']} | {float(r['price'])*100:.0f}¢ | {float(r['fair'])*100:.0f}¢ | {r['result']} | ${float(r['pnl']):+.2f} |")
lines += ["", f"## Pair idea (both sides under 45¢): seen {len(pairs)} times", ""]
for r in pairs[-10:][::-1]:
    lines.append(f"- {r['seen_utc'][5:16]} {r['venue']}: up {r['up_ask']} + down {r['down_ask']} = {r['total']}, profit per pair after fees ≈ ${r['profit_per_pair_if_filled']}")
with open(os.path.join(D, "venues.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["venue", "trades", "wins", "win_rate", "avg_price", "avg_fair", "pnl", "bankroll"])
    for v, x in summ["venues"].items():
        w.writerow([v, x["trades"], x["wins"], round(x["wins"] / x["trades"], 4) if x["trades"] else "", x["avg_price"], x["avg_fair"], x["pnl"], x["bankroll"]])
cut = rows("cutoffs.csv")
lines += ["", "## What if the cents rule were different? (replay of every logged price check, $12 per trade)", "",
          "| Venue | Cutoff | Trades | Wins | Losses | P&L |", "|---|---|---|---|---|---|"]
for r in cut:
    lines.append(f"| {r['venue']} | {r['cutoff_cents']}c | {r['trades']} | {r['wins']} | {r['losses']} | ${float(r['pnl']):+.2f} |")
disc = rows("discounts.csv")
lines += ["", "## Does a bigger discount win more? ($12 per trade, one per window per bucket)", "",
          "| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |", "|---|---|---|---|---|---|---|"]
for r in disc:
    wr = f"{float(r['win_rate'])*100:.0f}%" if r["win_rate"] else "-"
    ap = f"{float(r['avg_price'])*100:.0f}c" if r["avg_price"] else "-"
    lines.append(f"| {r['venue']} | {r['discount']} | {r['trades']} | {r['wins']} | {wr} | {ap} | ${float(r['pnl']):+.2f} |")
# v2.9 head-to-head: hold-to-the-end (3%) vs sell-if-it-doubles (3%), same windows, since the double account started
tr = rows("trades.csv")
lines += ["", "## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)", "",
          "| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |", "|---|---|---|---|---|---|---|"]
for v in ("kalshi", "polymarket"):
    dbl = [r for r in tr if r.get("book") == v + "-double"]
    since = "2026-12-14T05:55:00Z"
    hold = [r for r in tr if r.get("book") == v and r.get("entered_utc", "") >= since]
    safe = [r for r in tr if r.get("book") == v + "-safe"]
    careful = [r for r in tr if r.get("book") == v + "-careful"]
    mix = [r for r in tr if r.get("book") == v + "-mix"]
    calib = [r for r in tr if r.get("book") == v + "-calib"]
    real = [r for r in tr if r.get("book") == v + "-real"]
    fast = [r for r in tr if r.get("book") == v + "-fast"]
    for name, rs in (("Hold to the end", hold), ("Sell if it doubles", dbl), ("70%+ only (from Dec 14 7 PM)", safe),
                     ("Careful: 70%+, skip choppy, cool-off (from Dec 15)", careful),
                     ("Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM)", mix),
                     ("Calibrated formula, 8c (from Dec 17 3 AM)", calib),
                     ("Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night)", real),
                     ("Fast fills: same rules as Realistic, checked instantly (from Dec 22 night)", fast)):
        lines.append(f"| {v} | {name} | {len(rs)} | {sum(r['result'] == 'WIN' for r in rs)} | {sum(r['result'] == 'LOSS' for r in rs)} | "
                     f"{sum('sold' in r['status'] for r in rs)} | ${sum(float(r['pnl']) for r in rs):+.2f} |")
# v2.14 fill-delay check
dl = rows("delay.csv") if os.path.exists(os.path.join(D, "delay.csv")) else []
if dl:
    lines += ["", "## Fill-delay check: would a slower order still get our price?", "",
              "| Venue | Buys checked | Still fills a few seconds later | Share |", "|---|---|---|---|"]
    for v in ("kalshi", "polymarket"):
        rs = [r for r in dl if r["venue"] == v]
        ok = sum(r["still_fills"] == "yes" for r in rs)
        lines.append(f"| {v} | {len(rs)} | {ok} | {ok / len(rs):.0%} |" if rs else f"| {v} | 0 | 0 | - |")
ch = rows("challenge.csv")
live = st.get("challenge", {})
lines += ["", "## $10 to $37.70 daily challenge (all-in, pretend money)", "",
          f"Finished days: {len(ch)}, hit the target: {sum(r['result'] == 'HIT' for r in ch)}, busted: {sum(r['result'] == 'BUST' for r in ch)}", ""]
lines.insert(1, "> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.")
for a, info in st.get("paused", {}).items():
    lines.insert(1, f"> **PAUSED: {a}** since {info['at']} ({info['why']}). Logging only, no new buys until turned back on.")
for v, c in live.items():
    lines.append(f"- Today on {v}: ${st['bankroll'].get(v + '-challenge', 0):.2f} after {c['trades']} trades ({c['status']}); "
                 f"started with ${c.get('start', 10):.2f}, you'd have added ${st.get('challenge_added', {}).get(v, 0):.2f} so far")
with open(os.path.join(D, "challenge_days.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(CH_OUT)
    for r in ch:
        w.writerow([r[k] for k in CH_OUT[:7]] + ["no"] + carry(r["end"], r["result"]))
    for v, c in live.items():
        w.writerow([c["day"], v, c.get("start", 10), st["bankroll"].get(v + "-challenge", 10), c["status"], c["trades"], c["wins"], "yes"] + carry(st["bankroll"].get(v + "-challenge", 10), c["status"]))
open(os.path.join(ROOT, "README.md"), "w").write("\n".join(lines) + "\n")
json.dump(summ, open(os.path.join(D, "summary.json"), "w"), indent=1, default=str)
print("report written")
