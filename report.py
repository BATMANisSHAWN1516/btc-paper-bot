#!/usr/bin/env python3
"""Builds README.md (results you can read in the GitHub app) and data/summary.json."""
import csv, json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(ROOT, "data")

def rows(name):
    p = os.path.join(D, name)
    return list(csv.DictReader(open(p))) if os.path.exists(p) else []

trades, pairs = rows("trades.csv"), rows("pairs.csv")
st = json.load(open(os.path.join(D, "state.json"))) if os.path.exists(os.path.join(D, "state.json")) else {}
summ = {"venues": {}, "pairs": len(pairs), "trades": trades[-200:], "pair_rows": pairs[-100:],
        "sessions": st.get("sessions", [])[-30:], "pending": st.get("pending", [])}
lines = ["# BTC 15-minute paper-trading bot", "",
         "**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.", ""]
lines += ["| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |", "|---|---|---|---|---|---|---|"]
lines_note = "Accounts ending in -6pct copy the same trades with 6% bets instead of 3%."
for r in trades:
    r.setdefault("book", r["venue"]); r["book"] = r["book"] or r["venue"]
books = ["kalshi", "polymarket"] + sorted(({r["book"] for r in trades} | set(st.get("bankroll", {}))) - {"kalshi", "polymarket"})
for v in books:
    t = [r for r in trades if r["book"] == v]
    w = sum(r["result"] == "WIN" for r in t)
    pnl = sum(float(r["pnl"]) for r in t)
    avgp = sum(float(r["price"]) for r in t) / len(t) if t else 0
    avgf = sum(float(r["fair"]) for r in t) / len(t) if t else 0
    br = st.get("bankroll", {}).get(v, 400)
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
open(os.path.join(ROOT, "README.md"), "w").write("\n".join(lines) + "\n")
json.dump(summ, open(os.path.join(D, "summary.json"), "w"), indent=1, default=str)
print("report written")
