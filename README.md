# BTC 15-minute paper-trading bot
> **PAUSED: polymarket-calib** since 2026-12-20T11:17:32Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-calib** since 2026-12-20T10:15:22Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-mix** since 2026-12-20T05:00:22Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 35 | 28 | 80% | 69¢ (fair said 80¢) | $+97.92 | $597.92 |
| polymarket | 32 | 26 | 81% | 68¢ (fair said 79¢) | $+91.31 | $591.31 |
| kalshi-6pct | 35 | 28 | 80% | 69¢ (fair said 80¢) | $+205.32 | $705.32 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 25 | 20 | 80% | 72¢ (fair said 82¢) | $+41.15 | $541.15 |
| kalshi-double | 35 | 28 | 80% | 69¢ (fair said 80¢) | $+83.85 | $583.85 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 7 | 4 | 57% | 76¢ (fair said 85¢) | $-27.84 | $472.16 |
| kalshi-safe | 28 | 22 | 79% | 72¢ (fair said 82¢) | $+38.59 | $538.59 |
| polymarket-6pct | 32 | 26 | 81% | 68¢ (fair said 79¢) | $+194.93 | $694.93 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 23 | 18 | 78% | 70¢ (fair said 81¢) | $+34.46 | $534.46 |
| polymarket-double | 32 | 26 | 81% | 68¢ (fair said 79¢) | $+85.10 | $585.10 |
| polymarket-mix | 26 | 20 | 77% | 70¢ (fair said 80¢) | $+24.51 | $524.51 |
| polymarket-real | 4 | 3 | 75% | 79¢ (fair said 89¢) | $-7.54 | $492.46 |
| polymarket-safe | 27 | 21 | 78% | 69¢ (fair said 80¢) | $+41.43 | $541.43 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-19T15:30 | kalshi | up | 5.13 | 68¢ | 80¢ | WIN | $+8.22 |
| 12-19T15:15 | polymarket | up | 3.76 | 74¢ | 84¢ | WIN | $+5.91 |
| 12-19T15:15 | kalshi | up | 4.97 | 79¢ | 88¢ | WIN | $+4.56 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 339 | 286 | 53 | $-55.87 |
| kalshi | 1c | 199 | 157 | 42 | $-52.81 |
| kalshi | 2c | 138 | 102 | 36 | $-79.74 |
| kalshi | 3c | 99 | 71 | 28 | $-57.35 |
| kalshi | 4c | 71 | 51 | 20 | $-6.24 |
| kalshi | 5c | 55 | 38 | 17 | $-4.47 |
| kalshi | 6c | 40 | 25 | 15 | $-26.37 |
| kalshi | 7c | 34 | 23 | 11 | $+8.20 |
| kalshi | 8c | 27 | 18 | 9 | $+23.51 |
| kalshi | 9c | 21 | 13 | 8 | $+12.66 |
| kalshi | 10c | 17 | 10 | 7 | $+10.56 |
| polymarket | 0c | 368 | 315 | 53 | $+69.66 |
| polymarket | 1c | 226 | 181 | 45 | $+37.64 |
| polymarket | 2c | 166 | 126 | 40 | $-0.97 |
| polymarket | 3c | 122 | 93 | 29 | $+67.39 |
| polymarket | 4c | 89 | 65 | 24 | $+39.86 |
| polymarket | 5c | 67 | 48 | 19 | $+48.96 |
| polymarket | 6c | 54 | 41 | 13 | $+112.17 |
| polymarket | 7c | 48 | 38 | 10 | $+130.31 |
| polymarket | 8c | 44 | 34 | 10 | $+116.32 |
| polymarket | 9c | 38 | 28 | 10 | $+81.33 |
| polymarket | 10c | 34 | 24 | 10 | $+68.23 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 574 | 469 | 82% | 83c | $-199.27 |
| kalshi | 0-2c | 309 | 273 | 88% | 88c | $+8.53 |
| kalshi | 2-4c | 113 | 88 | 78% | 80c | $-66.28 |
| kalshi | 4-6c | 53 | 39 | 74% | 77c | $-43.65 |
| kalshi | 6-8c | 26 | 17 | 65% | 73c | $-43.14 |
| kalshi | 8-10c | 16 | 11 | 69% | 71c | $-7.65 |
| kalshi | 10-15c | 10 | 7 | 70% | 68c | $+1.07 |
| kalshi | 15c+ | 9 | 5 | 56% | 41c | $+21.68 |
| polymarket | below fair (no discount) | 673 | 553 | 82% | 83c | $-187.95 |
| polymarket | 0-2c | 321 | 287 | 89% | 88c | $+67.48 |
| polymarket | 2-4c | 131 | 103 | 79% | 79c | $-45.05 |
| polymarket | 4-6c | 64 | 49 | 77% | 78c | $-18.02 |
| polymarket | 6-8c | 29 | 23 | 79% | 73c | $+29.12 |
| polymarket | 8-10c | 18 | 17 | 94% | 72c | $+64.48 |
| polymarket | 10-15c | 23 | 17 | 74% | 69c | $+14.62 |
| polymarket | 15c+ | 16 | 11 | 69% | 45c | $+77.49 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 35 | 28 | 7 | 0 | $+97.92 |
| kalshi | Sell if it doubles | 35 | 28 | 7 | 28 | $+83.85 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 28 | 22 | 6 | 0 | $+38.59 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 25 | 20 | 5 | 0 | $+41.15 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 7 | 4 | 3 | 0 | $-27.84 |
| polymarket | Hold to the end | 32 | 26 | 6 | 0 | $+91.31 |
| polymarket | Sell if it doubles | 32 | 26 | 6 | 24 | $+85.10 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 27 | 21 | 6 | 0 | $+41.43 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 23 | 18 | 5 | 0 | $+34.46 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 26 | 20 | 6 | 0 | $+24.51 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 4 | 3 | 1 | 0 | $-7.54 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 51 | 25 | 49% |
| polymarket | 45 | 24 | 53% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 14, hit the target: 2, busted: 0

- Today on kalshi: $0.69 after 4 trades (active); started with $10.00, you'd have added $29.12 so far
- Today on polymarket: $0.45 after 4 trades (active); started with $10.00, you'd have added $39.31 so far
