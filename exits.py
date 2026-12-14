#!/usr/bin/env python3
"""
Replays every real paper trade (main 3% account) against early-exit rules,
using the saved price checks after the buy.  Pretend money; no live change.

  hold      - keep until the window ends (what the bot does now)
  double    - sell as soon as the contract can be sold for 2x what we paid
              (or 99c, if 2x is above $1)
  half      - sell as soon as it can only be sold for half what we paid
  both      - double OR half, whichever happens first
  trail     - sell as soon as it drops to half of the highest price seen since buying

The sell price is the best bid, which for these yes/no markets is
1 - (the other side's ask).  Fees are charged on the sale too.
Writes data/exits.csv (totals) and data/exit_trades.csv (per trade).
"""
import csv, glob, os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import bot

RULES = ["hold", "double", "half", "both", "trail"]


def main():
    D = os.path.join(ROOT, "data")
    snaps = {}
    for f in sorted(glob.glob(os.path.join(D, "snapshots", "*.csv"))):
        for r in csv.DictReader(open(f)):
            snaps.setdefault((r["venue"], r["market"]), []).append(r)
    tp = os.path.join(D, "trades.csv")
    trades = [t for t in (csv.DictReader(open(tp)) if os.path.exists(tp) else [])
              if (t.get("book") or t["venue"]) == t["venue"] and t["result"] in ("WIN", "LOSS")]
    per, tot = [], {r: {"trades": 0, "wins": 0, "losses": 0, "pnl": 0.0, "early_exits": 0} for r in RULES}
    for t in trades:
        v, side, price, n = t["venue"], t["side"], float(t["price"]), int(float(t["contracts"]))
        buy_cost = n * price + bot.fee(v, price, n)
        other = "down_ask" if side == "up" else "up_ask"
        path = sorted((r for r in snaps.get((v, t["market"]), []) if r["utc"] > t["entered_utc"]), key=lambda r: r["utc"])
        bids = []
        for r in path:
            try:
                bids.append((r["utc"], round(1 - float(r[other]), 4)))
            except ValueError:
                pass
        row = {"venue": v, "market": t["market"], "window_close_utc": t["window_close_utc"], "side": side,
               "paid": price, "result": t["result"], "best_bid_after": max((b for _, b in bids), default=""),
               "worst_bid_after": min((b for _, b in bids), default="")}
        for rule in RULES:
            sold = None
            peak = price
            for when, b in bids:
                peak = max(peak, b)
                if rule == "trail" and b <= 0.5 * peak:
                    sold = (when, b); break
                if rule in ("double", "both") and b >= min(2 * price, 0.99):
                    sold = (when, b); break
                if rule in ("half", "both") and b <= 0.5 * price:
                    sold = (when, b); break
            if sold:
                pnl = n * sold[1] - bot.fee(v, sold[1], n) - buy_cost
                row[rule] = f"sold {sold[1]*100:.0f}c"
            else:
                pnl = (n if t["result"] == "WIN" else 0) - buy_cost
                row[rule] = "held"
            row[rule + "_pnl"] = round(pnl, 2)
            x = tot[rule]; x["trades"] += 1; x["pnl"] += pnl; x["early_exits"] += bool(sold)
            x["wins" if pnl > 0 else "losses"] += 1
        per.append(row)
    labels = {"hold": "Hold to the end (current)", "double": "Sell if it doubles", "half": "Sell if it halves",
              "both": "Sell if it doubles or halves",
              "trail": "Sell at half of its highest price"}
    with open(os.path.join(D, "exits.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["rule", "label", "trades", "wins", "losses", "early_exits", "pnl"])
        for r in RULES:
            x = tot[r]; w.writerow([r, labels[r], x["trades"], x["wins"], x["losses"], x["early_exits"], round(x["pnl"], 2)])
    cols = ["venue", "market", "window_close_utc", "side", "paid", "result", "best_bid_after", "worst_bid_after"] + \
           [c for r in RULES for c in (r, r + "_pnl")]
    with open(os.path.join(D, "exit_trades.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(per)


if __name__ == "__main__":
    main()
