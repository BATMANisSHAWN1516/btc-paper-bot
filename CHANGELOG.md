# Changelog: rule changes to the paper bot

Every rule change is listed here with how to undo it. Each trade in
`data/trades.csv` has a `rules` column saying which version made it, so
results before and after a change can be compared.

## v2.17 - 2026-12-22, 4:45 AM ET - main accounts keep trading on paper

**Why:** Shawn chose "Main accounts back on" on Dec 22. The safety rule had
paused every account, which stopped the main test from collecting data.

**What changed:** new `pause_exempt` list: 3% (`kalshi`, `polymarket`), 6%,
70%+ (`-safe`) and Double. These are removed from "paused" at startup and are
never paused again. When the rule would fire, the bot logs a WARNING and saves
it in `pause_warn` in state.json instead. Careful, Mix and Calib stay paused.
Real and the challenges are unchanged. The rule stays fully on for real money.

**How to undo:** set `"pause_exempt": []` and restart. The rule will pause the
accounts again on its next check if they still fail it.

## v2.4 - 2026-12-13, 8:00 AM ET - challenge sells at half of its HIGHEST price

**Why:** the 7:15 AM trade was bought at 15c, rose to 85c, then slid to 4c.
"Half of what we paid" (7.5c) only triggered at the bottom. "Half of the
highest price" would have sold at about 42c.

**What changed:** the $10 challenge tracks the best sell price since buying
and sells if it falls to half of that. Also added as the "trail" rule in the
`exits.py` replay so it can be compared with holding.

**How to undo:** set `"sell_at_half": False` (hold to the end), or restore
v2.2's code from git history to measure half from the buy price again.

## v2.3 - 2026-12-13, 8:00 AM ET - check every 3 seconds while a trade is open

**What changed:** `poll_seconds_open: 3`. With no open trade it still checks
every 10 seconds; with one open it checks every 3 seconds, so "sell at half"
reacts faster. The snapshot log still saves about every 10 seconds.

**How to undo:** set `"poll_seconds_open": 10`.

## v2.2 - 2026-12-13, 7:55 AM ET - "sell at half" on the $10 challenge only

**What changed:** the $10 all-in challenge now sells its contract early if it
can only be sold for half (or less) of what it paid, instead of riding it to $0.
The 3% and 6% accounts still hold to the end. Sales are logged in
`data/trades.csv` with status `sold-at-half <price>`.

**How to undo:** set `"sell_at_half": False` in the `challenge` settings in `bot.py`.

## v2.1 - 2026-12-13, 7:45 AM ET - keep the cap, drop the averaging

**Why:** replaying the night showed the 60-second average lags a trending
price, so v2 would have skipped 6 of the 7 winning trades. The 25c cap on its
own blocks the 7:15 AM spike loss (its "discount" was 66c) and keeps every win
(their discounts were 8-13c).

**What changed:** `smooth_seconds: 0` (latest tick again). `max_edge: 0.25` stays.

**How to undo:** set `"smooth_seconds": 60` to go back to v2, or also set
`"max_edge": None` (or use branch `restore-before-smoothing-fix`) to go back to v1.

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

## 2026-12-13 challenge replay
Shawn asked to pretend all rules (v2.4) were in place from the start of today's $10 challenge.
With the 25¢ cap, the 7:15 AM spike buy (15¢, 66¢ edge) is skipped. The 7:30 AM down trade at 50¢
(58 contracts all-in, fee $1.02) wins, taking $30.23 → $58.21, so Kalshi day 2026-12-13 is marked HIT.
Undo: `git revert` this commit.

## v2.5 challenge carries surplus (2026-12-13)
Shawn's pick: on a HIT day $37.70 counts as pay and everything above it is the next day's starting
stake (never less than $10). Other days carry whatever is left; the top-up to $10 is logged in
state.json challenge_added as money Shawn would add. Undo: revert this commit.

## v2.6 fixes found by the scenario tester (2026-12-13)
Found with `sim/scenarios.py` / `sim/compare.py` (runs the real bot on made-up days, fake clock).
1. Challenge trailing stop: one bad Kalshi quote could fake a crash (sell) or a fake new high.
   Now a price only counts when two checks in a row agree. In the "one bad quote" test the
   challenge went from 0 of 10 days hitting $37.70 to 5 of 10. Undo: `"confirm_quotes": False`.
2. The -10% stop counted open bets as already lost, so the 6% account stopped after one loss.
   Now it counts money actually lost. Undo: `"stop_on_realized": False`.
3. The challenge's midnight reset now follows daylight saving time (was fixed UTC-5).

## v2.6b fill check (2026-12-13)
After each Kalshi paper buy, the bot reads Kalshi's public order book and logs in data/depth.csv how
many contracts were really for sale at our price or better, next to our biggest order. If that number
is often smaller than our order, the paper results are too rosy. Read-only; never places orders.
Undo: revert this commit.

## v2.7 safety switch (2026-12-13, Shawn asked for it)
The 3% and 6% accounts pause themselves (keep logging, stop buying) if either:
- the balance falls 25% below its highest point, or
- the last 30 trades won less often than they cost (average price + fee per contract).
A paused account stays paused until Shawn and Claude review and turn it back on
(delete it from "paused" in data/state.json). The README shows a PAUSED banner.
Undo: set `"pause_drawdown": 0` in CFG.

## v2.8 live order-book prices (2026-12-14) - important
The order-book check (v2.6b) showed 0 contracts for sale at our price on every Kalshi trade. A probe
comparing Kalshi's market list with its live order book every 20 s showed the market list running
20-40 s behind (e.g. list said up 65c while the book was already at 72c). The bot was treating those
delayed prices as discounts, so many past "trades" were at prices that no longer existed.
Now Kalshi prices come from the live order book; the old list prices are still logged in snapshots
(up_ask_api / down_ask_api) for comparison. Past results before v2.8 are likely too rosy.
Undo: `"live_book": False`.

## v2.9 "sell if it doubles" test account (2026-12-14, Shawn asked)
New pretend accounts kalshi-double / polymarket-double: same buys and 3% size as the main account, but
each trade is sold as soon as it can be sold for 2x what was paid, or 99c if that's lower (two checks
in a row must agree). Starts fresh at $400 so it can be compared with the main 3% (hold) account.
The 3% and 6% accounts are unchanged. Undo: remove "-double" from CFG["accounts"].

## v2.9b Polymarket results (2026-12-14)
Every Polymarket trade was being settled by the Coinbase estimate after 30 minutes, because Polymarket's
markets lookup hides closed markets. Now the bot reads the event's official final price vs price-to-beat.
A probe of the 1:45 and 2:00 AM windows showed the Coinbase estimate had matched both, so no past
results change. Undo: revert this commit.

## Money-count reset (2026-12-14, Shawn asked)
Because Kalshi results before v2.8 used delayed prices, every 3% / 6% / double account restarts at $500 (Shawn picked $500)
on the next run (CFG["reset_id"]; old trades moved to data/archive/). Challenges continue.
The cutoff test now only counts Kalshi snapshots taken from the live order book.
Undo: restore data/archive/trades-before-reset-*.csv to data/trades.csv and the old balances from git history.

## v2.10 "70%+ only" test account (2026-12-14 7 PM ET, Shawn said yes)
New accounts kalshi-safe / polymarket-safe: same as the 3% hold account, but skip any trade where the
formula's chance of winning is under 70% (Kalshi's losses clustered in those closer calls).
Starts fresh at $500. Undo: remove "-safe" from CFG["accounts"].

## v2.11 "careful" test account (2026-12-15 12:30 AM ET, Shawn said go ahead, keep it reversible)
New accounts kalshi-careful / polymarket-careful (3%, hold to the end, start at $500) with all three
choppy-day guards: (1) skip trades the formula gives under 70%, (2) skip a window once Bitcoin has
crossed the start price 3+ times in it, (3) sit out 60 minutes after 2 losses in a row.
The 3% / 6% / double / 70%+ accounts are unchanged.
Undo: remove "-careful" from CFG["accounts"] (or revert this commit). Tune: careful_max_crosses, careful_cooloff_min.

## v2.12 "mix" test account (2026-12-15 8:30 PM ET, Shawn said yes)
New accounts kalshi-mix / polymarket-mix (3%, hold to the end, start at $500) that use a different
discount cutoff per site: 5c on Kalshi and 7c on Polymarket (the best pair in the replay of all saved
prices: +$133.50 vs +$92.89 for 8c on both). Every other account still uses 8c, and a window where only
the mix account buys stays open for the 8c accounts and the challenge.
Undo: remove "-mix" from CFG["accounts"]. Tune: CFG["mix_min_edge"].

## v2.13 challenge holds to the end (2026-12-17 12:30 AM ET, Shawn said switch it)
On Dec 16 the challenge's sell-at-half-of-peak rule sold both trades (Kalshi 52c, Polymarket 63c) that
then won; holding would have hit $37.70 on Kalshi. The exit replay also favors holding. The challenge now
holds every trade to settlement, like the 3% account. Undo: set `"sell_at_half": True` in CFG["challenge"].

## v2.14 three realism tests (2026-12-17 3 AM ET, Shawn said go ahead)
1. Fill-delay check: a few seconds after each paper buy the bot re-reads the price and logs to
   data/delay.csv whether a slower real order would still have filled at our price. Logging only.
   Undo: `"delay_check_s": 0`.
2. Polymarket order-book depth: after each Polymarket buy, contracts for sale at our price or better
   are logged to data/depth.csv (Kalshi already had this). Logging only.
3. "-calib" test accounts (3%, hold, start $500): add the 90-day calibration gap (+4.7c / 4.4c / 3.6c /
   3.2c for 50-60 / 60-70 / 70-80 / 80-90% fair, 0 above 90%) to the formula's chance, then use the usual
   8c rule. The trade row's "edge" column is the calibrated edge for this account.
   Undo: remove "-calib" from CFG["accounts"].

## Dec 18 — report also refreshes the exit replay
report.py now runs exits.py as well as cutoffs.py, so data/exits.csv (and the results page) stays current. Before this it only refreshed when run by hand. No trading change. Undo: delete the exits.py line in report.py.

## v2.15 (Dec 17, 9 PM ET) — "realistic fills" test account (-real)
New $500, 3% hold account. It copies the main 8c signal but only counts a buy if, at the next price check
(a few seconds later, slower than a real bot would be), (1) the price is no more than 2c worse than the
signal price, (2) the discount is still at least 6c with the fresh fair value, (3) the cushion and time
rules still hold, and (4) it buys no more contracts than are really for sale. Each decision, filled or
not, is logged to data/real_fills.csv. Main accounts and the challenge are unchanged.
Undo: remove "-real" from CFG["accounts"] (or set real_room / real_min_edge as wanted).

## v2.16 (Dec 20, 3 AM ET) — speed test: 1-second checks in the buy window
While any market has 2-6 minutes left, the bot now checks prices every second (was every 10 s,
or 3 s with a trade open). Signals are fresher for every account, and Real's fill re-check comes
about 1-2 s after the signal instead of ~3.5 s. Buy rules are unchanged.
Undo: set "poll_seconds_window" to 0.

## v2.18 - 2026-12-22, 9:50 PM ET - faster price checks and the "-fast" account

**Why:** Shawn asked for a faster, stronger version after Real showed that slow
fills mostly get the losing trades. The trades where Real missed because the
price ran away went 42-18, and the ones it did fill went 10-7.

**What changed:**
- `parallel_fetch: True`. Each price check now reads Coinbase, Kalshi and
  Polymarket at the same time instead of one after another. It only reads Kalshi
  order books for markets closing within 15 minutes, and it reuses the Kalshi
  market list (20 s) and the Polymarket window details (per window). Each check
  should take about one web round trip instead of several, so signals are fresher
  for every account.
- New `-fast` 3% account at $500. It uses the same fill rules as `-real`: price
  within 2c of the signal, discount still 6c or more, cushion and time still OK,
  and capped at the contracts really for sale. The difference is that it checks
  straight away. The moment a signal fires, it re-reads BTC and that one order
  book in parallel, like sending the order instantly. Every decision is logged to
  `data/fast_fills.csv` with `secs_since_data`.
- Simulator: a fake `book_side` (the book 0.4 s later), and the safety check now
  allows the 6c fills of `-real` and `-fast`.

**How to undo:** remove `"-fast"` from `accounts` to drop the account. Set
`"parallel_fetch": False` to go back to one-at-a-time reads.

## v2.18b - 2026-12-23, 6:10 AM ET - fix stale start after a queued run

**Why:** the backup schedule run was queued at 1:17 AM and only started at
3:16 AM, after the previous run ended. GitHub gave it the 1:17 AM copy of the
results, so the 2:25 AM win (both venues) was dropped from the balances.
trades.csv still has the trade.

**What changed:** the workflow now always resets to the latest saved results
before starting. A one-time `adjust_once` adds the dropped win back to each
account that took it (3%, 6%, 70%+, Double, Fast and the challenges). It is
applied once at startup and recorded in state.json as `adjust_done`.

**How to undo:** remove the "Use the latest results" step. `adjust_once` only
ever applies once.

