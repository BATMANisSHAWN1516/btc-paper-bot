# Changelog: rule changes to the paper bot

Every rule change is listed here with how to undo it. Each trade in
`data/trades.csv` has a `rules` column saying which version made it, so
results before and after a change can be compared.

## v2 - 2026-12-13, 7:40 AM ET - "price spike" fix

**Why:** the first loss (7:00-7:15 AM window, Kalshi). Coinbase showed a
one-tick $100 jump, the bot's fair value said "up" was worth 81c while Kalshi
sold it at 15c, and the bot bought. The spike faded; Kalshi settles on a
60-second average, so the market was right.

**What changed (in `bot.py`, `CFG`):**
- `smooth_seconds: 60`: fair value uses the average BTC price of the last
  60 seconds instead of the latest tick.
- `max_edge: 0.25`: skip any "discount" over 25c as likely bad data.

**How to undo (pick one):**
1. Flip the switches in `bot.py`: set `"smooth_seconds": 0` and `"max_edge": None`.
2. Or restore the old code exactly: branch `restore-before-smoothing-fix`
   holds the bot as it was right before this change (commit 31cdc69).

Logged with it: snapshots now also store `btc_raw` (the latest tick) next to
`btc` (the price the rules used), plus which switches were on.

## v1 - 2026-12-12 - first version
Latest-tick price, no cap on the discount. 8c minimum discount, 2-6 min left,
cushion over $25, 3% bets, -10% session stop.
