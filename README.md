# BTC 15-minute paper-trading bot
> **PAUSED: polymarket-calib** since 2026-12-20T11:17:32Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-calib** since 2026-12-20T10:15:22Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-mix** since 2026-12-20T05:00:22Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 36 | 29 | 81% | 69¢ (fair said 80¢) | $+111.76 | $611.76 |
| polymarket | 34 | 28 | 82% | 69¢ (fair said 79¢) | $+104.42 | $604.42 |
| kalshi-6pct | 35 | 28 | 80% | 69¢ (fair said 80¢) | $+205.32 | $705.32 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 25 | 20 | 80% | 72¢ (fair said 82¢) | $+41.15 | $541.15 |
| kalshi-double | 36 | 29 | 81% | 69¢ (fair said 80¢) | $+97.13 | $597.13 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 7 | 4 | 57% | 76¢ (fair said 85¢) | $-27.84 | $472.16 |
| kalshi-safe | 28 | 22 | 79% | 72¢ (fair said 82¢) | $+38.59 | $538.59 |
| polymarket-6pct | 32 | 26 | 81% | 68¢ (fair said 79¢) | $+194.93 | $694.93 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 25 | 20 | 80% | 70¢ (fair said 81¢) | $+46.20 | $546.20 |
| polymarket-double | 34 | 28 | 82% | 69¢ (fair said 79¢) | $+97.37 | $597.37 |
| polymarket-mix | 28 | 22 | 79% | 71¢ (fair said 81¢) | $+32.81 | $532.81 |
| polymarket-real | 4 | 3 | 75% | 79¢ (fair said 89¢) | $-7.54 | $492.46 |
| polymarket-safe | 29 | 23 | 79% | 70¢ (fair said 80¢) | $+53.17 | $553.17 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-21T01:15 | polymarket | down | 4.91 | 66¢ | 75¢ | WIN | $+8.75 |
| 12-21T01:15 | kalshi | down | 4.9 | 55¢ | 67¢ | WIN | $+13.84 |
| 12-21T00:45 | polymarket | down | 5.93 | 79¢ | 88¢ | WIN | $+4.36 |
| 12-21T00:30 | polymarket | down | 3.0 | 64¢ | 72¢ | LOSS | $-18.38 |
| 12-21T00:30 | kalshi | down | 3.54 | 79¢ | 88¢ | LOSS | $-18.44 |
| 12-20T20:15 | kalshi | up | 5.68 | 76¢ | 84¢ | WIN | $+5.45 |
| 12-20T20:00 | polymarket | up | 4.93 | 68¢ | 79¢ | LOSS | $-18.78 |
| 12-20T20:00 | kalshi | up | 5.36 | 71¢ | 80¢ | LOSS | $-18.84 |
| 12-20T18:15 | kalshi | up | 4.92 | 70¢ | 80¢ | WIN | $+7.41 |
| 12-20T17:30 | polymarket | up | 2.27 | 58¢ | 71¢ | WIN | $+12.49 |
| 12-20T11:45 | polymarket | up | 5.65 | 64¢ | 72¢ | WIN | $+9.62 |
| 12-20T11:45 | kalshi | up | 3.58 | 70¢ | 82¢ | WIN | $+7.41 |
| 12-20T10:15 | kalshi | down | 5.11 | 82¢ | 95¢ | WIN | $+3.73 |
| 12-20T10:15 | polymarket | down | 5.12 | 79¢ | 95¢ | WIN | $+4.36 |
| 12-20T05:00 | polymarket | up | 5.53 | 64¢ | 78¢ | LOSS | $-19.03 |
| 12-20T05:00 | kalshi | up | 5.73 | 71¢ | 80¢ | LOSS | $-18.84 |
| 12-20T01:15 | polymarket | up | 3.03 | 74¢ | 82¢ | WIN | $+5.91 |
| 12-20T01:15 | kalshi | up | 5.49 | 70¢ | 79¢ | WIN | $+7.41 |
| 12-19T22:45 | polymarket | down | 2.64 | 81¢ | 96¢ | LOSS | $-18.88 |
| 12-19T22:45 | kalshi | down | 2.64 | 86¢ | 95¢ | LOSS | $-19.11 |
| 12-19T16:15 | polymarket | down | 3.24 | 84¢ | 94¢ | WIN | $+3.29 |
| 12-19T16:15 | kalshi | down | 3.15 | 82¢ | 94¢ | WIN | $+3.90 |
| 12-19T15:45 | polymarket | up | 5.78 | 69¢ | 79¢ | WIN | $+7.96 |
| 12-19T15:45 | kalshi | up | 5.78 | 69¢ | 82¢ | WIN | $+7.96 |
| 12-19T15:30 | polymarket | up | 5.13 | 68¢ | 77¢ | WIN | $+8.22 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 342 | 289 | 53 | $-51.06 |
| kalshi | 1c | 202 | 160 | 42 | $-48.00 |
| kalshi | 2c | 141 | 105 | 36 | $-74.93 |
| kalshi | 3c | 102 | 74 | 28 | $-53.20 |
| kalshi | 4c | 72 | 52 | 20 | $-4.27 |
| kalshi | 5c | 56 | 39 | 17 | $-2.76 |
| kalshi | 6c | 41 | 26 | 15 | $-21.97 |
| kalshi | 7c | 34 | 23 | 11 | $+8.20 |
| kalshi | 8c | 27 | 18 | 9 | $+23.51 |
| kalshi | 9c | 21 | 13 | 8 | $+12.66 |
| kalshi | 10c | 17 | 10 | 7 | $+10.56 |
| polymarket | 0c | 371 | 318 | 53 | $+74.57 |
| polymarket | 1c | 229 | 184 | 45 | $+42.55 |
| polymarket | 2c | 169 | 129 | 40 | $+3.94 |
| polymarket | 3c | 125 | 96 | 29 | $+72.30 |
| polymarket | 4c | 91 | 67 | 24 | $+44.21 |
| polymarket | 5c | 69 | 50 | 19 | $+53.31 |
| polymarket | 6c | 54 | 41 | 13 | $+112.17 |
| polymarket | 7c | 48 | 38 | 10 | $+130.31 |
| polymarket | 8c | 44 | 34 | 10 | $+116.32 |
| polymarket | 9c | 38 | 28 | 10 | $+81.33 |
| polymarket | 10c | 34 | 24 | 10 | $+68.23 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 575 | 470 | 82% | 83c | $-196.16 |
| kalshi | 0-2c | 312 | 276 | 88% | 88c | $+12.61 |
| kalshi | 2-4c | 116 | 91 | 78% | 80c | $-62.10 |
| kalshi | 4-6c | 54 | 40 | 74% | 78c | $-41.68 |
| kalshi | 6-8c | 27 | 18 | 67% | 73c | $-38.74 |
| kalshi | 8-10c | 16 | 11 | 69% | 71c | $-7.65 |
| kalshi | 10-15c | 10 | 7 | 70% | 68c | $+1.07 |
| kalshi | 15c+ | 9 | 5 | 56% | 41c | $+21.68 |
| polymarket | below fair (no discount) | 674 | 554 | 82% | 83c | $-184.55 |
| polymarket | 0-2c | 324 | 290 | 90% | 88c | $+72.25 |
| polymarket | 2-4c | 134 | 106 | 79% | 79c | $-40.68 |
| polymarket | 4-6c | 66 | 51 | 77% | 78c | $-13.67 |
| polymarket | 6-8c | 29 | 23 | 79% | 73c | $+29.12 |
| polymarket | 8-10c | 18 | 17 | 94% | 72c | $+64.48 |
| polymarket | 10-15c | 23 | 17 | 74% | 69c | $+14.62 |
| polymarket | 15c+ | 16 | 11 | 69% | 45c | $+77.49 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 36 | 29 | 7 | 0 | $+111.76 |
| kalshi | Sell if it doubles | 36 | 29 | 7 | 29 | $+97.13 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 28 | 22 | 6 | 0 | $+38.59 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 25 | 20 | 5 | 0 | $+41.15 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 7 | 4 | 3 | 0 | $-27.84 |
| polymarket | Hold to the end | 34 | 28 | 6 | 0 | $+104.42 |
| polymarket | Sell if it doubles | 34 | 28 | 6 | 26 | $+97.37 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 29 | 23 | 6 | 0 | $+53.17 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 25 | 20 | 5 | 0 | $+46.20 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 28 | 22 | 6 | 0 | $+32.81 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 4 | 3 | 1 | 0 | $-7.54 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 52 | 26 | 50% |
| polymarket | 48 | 27 | 56% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 14, hit the target: 2, busted: 0

- Today on kalshi: $1.12 after 5 trades (active); started with $10.00, you'd have added $29.12 so far
- Today on polymarket: $0.45 after 4 trades (active); started with $10.00, you'd have added $39.31 so far
