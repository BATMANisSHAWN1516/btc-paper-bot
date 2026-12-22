# BTC 15-minute paper-trading bot
> **PAUSED: polymarket-careful** since 2026-12-21T14:30:33Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-careful** since 2026-12-21T11:30:21Z (last 30 trades won 73%, needed 74% to break even). Logging only, no new buys until turned back on.
> **PAUSED: polymarket-mix** since 2026-12-21T07:46:07Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: polymarket-calib** since 2026-12-20T11:17:32Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-calib** since 2026-12-20T10:15:22Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-mix** since 2026-12-20T05:00:22Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 49 | 37 | 76% | 70¢ (fair said 80¢) | $+73.45 | $573.45 |
| polymarket | 49 | 38 | 78% | 69¢ (fair said 79¢) | $+89.27 | $589.27 |
| kalshi-6pct | 45 | 33 | 73% | 70¢ (fair said 80¢) | $+74.75 | $574.75 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 30 | 22 | 73% | 72¢ (fair said 83¢) | $+4.87 | $504.87 |
| kalshi-double | 49 | 37 | 76% | 70¢ (fair said 80¢) | $+58.23 | $558.23 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 10 | 5 | 50% | 76¢ (fair said 85¢) | $-51.58 | $448.42 |
| kalshi-safe | 38 | 29 | 76% | 72¢ (fair said 82¢) | $+32.14 | $532.14 |
| polymarket-6pct | 43 | 32 | 74% | 68¢ (fair said 79¢) | $+92.59 | $592.59 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 35 | 26 | 74% | 70¢ (fair said 81¢) | $+27.05 | $527.05 |
| polymarket-double | 49 | 38 | 78% | 69¢ (fair said 79¢) | $+80.30 | $580.31 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 10 | 7 | 70% | 76¢ (fair said 85¢) | $-16.64 | $483.36 |
| polymarket-safe | 44 | 33 | 75% | 70¢ (fair said 81¢) | $+40.85 | $540.85 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-22T18:00 | polymarket | down | 3.48 | 61¢ | 70¢ | WIN | $+10.45 |
| 12-22T18:00 | kalshi | down | 3.12 | 62¢ | 72¢ | WIN | $+9.81 |
| 12-22T16:00 | polymarket | down | 2.09 | 67¢ | 77¢ | LOSS | $-17.92 |
| 12-22T15:30 | polymarket | down | 4.85 | 77¢ | 90¢ | WIN | $+5.00 |
| 12-22T15:30 | kalshi | down | 4.84 | 75¢ | 83¢ | WIN | $+5.21 |
| 12-22T15:15 | kalshi | up | 3.68 | 70¢ | 79¢ | WIN | $+6.56 |
| 12-22T15:00 | polymarket | up | 2.1 | 76¢ | 86¢ | WIN | $+5.22 |
| 12-22T14:45 | polymarket | up | 2.53 | 68¢ | 83¢ | WIN | $+7.61 |
| 12-22T14:45 | kalshi | up | 2.53 | 70¢ | 83¢ | WIN | $+6.56 |
| 12-22T13:45 | polymarket | down | 4.99 | 74¢ | 85¢ | WIN | $+5.67 |
| 12-22T13:45 | kalshi | down | 5.0 | 74¢ | 83¢ | WIN | $+5.17 |
| 12-22T13:30 | polymarket | down | 5.64 | 72¢ | 81¢ | LOSS | $-17.62 |
| 12-22T13:30 | kalshi | down | 5.64 | 72¢ | 81¢ | LOSS | $-16.89 |
| 12-22T11:45 | kalshi | up | 5.27 | 59¢ | 68¢ | LOSS | $-17.61 |
| 12-21T11:30 | kalshi | up | 3.32 | 90¢ | 98¢ | LOSS | $-17.22 |
| 12-21T08:45 | polymarket | up | 4.49 | 82¢ | 93¢ | WIN | $+3.56 |
| 12-21T08:45 | kalshi | up | 4.5 | 79¢ | 92¢ | WIN | $+4.36 |
| 12-21T08:00 | polymarket | down | 5.97 | 65¢ | 73¢ | WIN | $+8.68 |
| 12-21T07:45 | polymarket | up | 2.42 | 70¢ | 84¢ | LOSS | $-17.87 |
| 12-21T07:45 | kalshi | up | 5.2 | 73¢ | 83¢ | LOSS | $-17.86 |
| 12-21T07:15 | polymarket | down | 4.95 | 59¢ | 71¢ | WIN | $+11.39 |
| 12-21T06:15 | polymarket | down | 5.92 | 67¢ | 77¢ | WIN | $+7.86 |
| 12-21T06:15 | kalshi | down | 5.92 | 66¢ | 75¢ | WIN | $+8.75 |
| 12-21T05:15 | polymarket | down | 3.2 | 64¢ | 72¢ | WIN | $+8.94 |
| 12-21T02:15 | polymarket | down | 4.34 | 59¢ | 67¢ | LOSS | $-17.61 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 433 | 361 | 72 | $-129.72 |
| kalshi | 1c | 266 | 207 | 59 | $-118.82 |
| kalshi | 2c | 184 | 134 | 50 | $-147.52 |
| kalshi | 3c | 134 | 94 | 40 | $-123.09 |
| kalshi | 4c | 98 | 69 | 29 | $-45.67 |
| kalshi | 5c | 75 | 51 | 24 | $-40.54 |
| kalshi | 6c | 53 | 33 | 20 | $-53.42 |
| kalshi | 7c | 42 | 26 | 16 | $-35.85 |
| kalshi | 8c | 33 | 19 | 14 | $-30.75 |
| kalshi | 9c | 27 | 14 | 13 | $-41.60 |
| kalshi | 10c | 22 | 11 | 11 | $-32.41 |
| polymarket | 0c | 455 | 383 | 72 | $-14.96 |
| polymarket | 1c | 287 | 228 | 59 | $+1.05 |
| polymarket | 2c | 214 | 162 | 52 | $-31.83 |
| polymarket | 3c | 158 | 118 | 40 | $+24.38 |
| polymarket | 4c | 117 | 85 | 32 | $+24.42 |
| polymarket | 5c | 88 | 63 | 25 | $+40.07 |
| polymarket | 6c | 67 | 50 | 17 | $+120.14 |
| polymarket | 7c | 56 | 42 | 14 | $+113.95 |
| polymarket | 8c | 51 | 37 | 14 | $+95.75 |
| polymarket | 9c | 45 | 31 | 14 | $+60.07 |
| polymarket | 10c | 41 | 27 | 14 | $+46.96 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 722 | 591 | 82% | 83c | $-196.90 |
| kalshi | 0-2c | 394 | 347 | 88% | 88c | $+1.47 |
| kalshi | 2-4c | 154 | 117 | 76% | 80c | $-129.04 |
| kalshi | 4-6c | 75 | 54 | 72% | 77c | $-79.00 |
| kalshi | 6-8c | 37 | 24 | 65% | 74c | $-62.86 |
| kalshi | 8-10c | 20 | 11 | 55% | 71c | $-54.85 |
| kalshi | 10-15c | 14 | 8 | 57% | 69c | $-30.24 |
| kalshi | 15c+ | 11 | 5 | 45% | 46c | $-1.73 |
| polymarket | below fair (no discount) | 822 | 674 | 82% | 83c | $-217.39 |
| polymarket | 0-2c | 397 | 350 | 88% | 87c | $+15.04 |
| polymarket | 2-4c | 172 | 134 | 78% | 80c | $-85.49 |
| polymarket | 4-6c | 86 | 64 | 74% | 78c | $-54.78 |
| polymarket | 6-8c | 39 | 29 | 74% | 73c | $+10.20 |
| polymarket | 8-10c | 20 | 17 | 85% | 72c | $+41.38 |
| polymarket | 10-15c | 29 | 19 | 66% | 69c | $-15.52 |
| polymarket | 15c+ | 18 | 12 | 67% | 47c | $+74.54 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 49 | 37 | 12 | 0 | $+73.45 |
| kalshi | Sell if it doubles | 49 | 37 | 12 | 37 | $+58.23 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 38 | 29 | 9 | 0 | $+32.14 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 10 | 5 | 5 | 0 | $-51.58 |
| polymarket | Hold to the end | 49 | 38 | 11 | 0 | $+89.27 |
| polymarket | Sell if it doubles | 49 | 38 | 11 | 36 | $+80.30 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 44 | 33 | 11 | 0 | $+40.85 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 35 | 26 | 9 | 0 | $+27.05 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 10 | 7 | 3 | 0 | $-16.64 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 65 | 32 | 49% |
| polymarket | 69 | 36 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 18, hit the target: 2, busted: 0

- Today on kalshi: $0.28 after 1 trades (active); started with $10.00, you'd have added $48.29 so far
- Today on polymarket: $0.45 after 1 trades (active); started with $10.00, you'd have added $58.39 so far
