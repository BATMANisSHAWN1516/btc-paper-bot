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
| kalshi | 50 | 38 | 76% | 70¢ (fair said 80¢) | $+79.56 | $579.56 |
| polymarket | 51 | 39 | 76% | 69¢ (fair said 79¢) | $+77.60 | $577.60 |
| kalshi-6pct | 46 | 34 | 74% | 70¢ (fair said 80¢) | $+87.24 | $587.24 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 30 | 22 | 73% | 72¢ (fair said 83¢) | $+4.87 | $504.87 |
| kalshi-double | 50 | 38 | 76% | 70¢ (fair said 80¢) | $+64.22 | $564.22 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 10 | 5 | 50% | 76¢ (fair said 85¢) | $-51.58 | $448.42 |
| kalshi-safe | 39 | 30 | 77% | 72¢ (fair said 82¢) | $+37.98 | $537.98 |
| polymarket-6pct | 45 | 33 | 73% | 69¢ (fair said 79¢) | $+69.27 | $569.27 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 35 | 26 | 74% | 70¢ (fair said 81¢) | $+27.05 | $527.05 |
| polymarket-double | 51 | 39 | 76% | 69¢ (fair said 79¢) | $+69.15 | $569.16 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 11 | 7 | 64% | 75¢ (fair said 84¢) | $-31.45 | $468.55 |
| polymarket-safe | 46 | 34 | 74% | 70¢ (fair said 81¢) | $+30.20 | $530.20 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-22T19:30 | polymarket | up | 5.69 | 72¢ | 83¢ | WIN | $+6.11 |
| 12-22T19:30 | kalshi | up | 5.7 | 72¢ | 84¢ | WIN | $+6.11 |
| 12-22T19:00 | polymarket | down | 3.99 | 76¢ | 85¢ | LOSS | $-17.78 |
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

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 441 | 368 | 73 | $-128.50 |
| kalshi | 1c | 273 | 213 | 60 | $-118.70 |
| kalshi | 2c | 190 | 140 | 50 | $-135.70 |
| kalshi | 3c | 139 | 99 | 40 | $-111.17 |
| kalshi | 4c | 102 | 73 | 29 | $-37.69 |
| kalshi | 5c | 77 | 53 | 24 | $-36.44 |
| kalshi | 6c | 55 | 35 | 20 | $-49.32 |
| kalshi | 7c | 42 | 26 | 16 | $-35.85 |
| kalshi | 8c | 33 | 19 | 14 | $-30.75 |
| kalshi | 9c | 27 | 14 | 13 | $-41.60 |
| kalshi | 10c | 22 | 11 | 11 | $-32.41 |
| polymarket | 0c | 463 | 390 | 73 | $-18.22 |
| polymarket | 1c | 294 | 234 | 60 | $-1.93 |
| polymarket | 2c | 221 | 168 | 53 | $-33.59 |
| polymarket | 3c | 164 | 124 | 40 | $+37.38 |
| polymarket | 4c | 120 | 88 | 32 | $+35.13 |
| polymarket | 5c | 89 | 64 | 25 | $+45.41 |
| polymarket | 6c | 68 | 51 | 17 | $+125.48 |
| polymarket | 7c | 56 | 42 | 14 | $+113.95 |
| polymarket | 8c | 51 | 37 | 14 | $+95.75 |
| polymarket | 9c | 45 | 31 | 14 | $+60.07 |
| polymarket | 10c | 41 | 27 | 14 | $+46.96 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 729 | 597 | 82% | 83c | $-195.39 |
| kalshi | 0-2c | 402 | 354 | 88% | 88c | $+0.52 |
| kalshi | 2-4c | 159 | 122 | 77% | 80c | $-122.65 |
| kalshi | 4-6c | 78 | 57 | 73% | 78c | $-73.77 |
| kalshi | 6-8c | 39 | 26 | 67% | 75c | $-58.76 |
| kalshi | 8-10c | 20 | 11 | 55% | 71c | $-54.85 |
| kalshi | 10-15c | 14 | 8 | 57% | 69c | $-30.24 |
| kalshi | 15c+ | 11 | 5 | 45% | 46c | $-1.73 |
| polymarket | below fair (no discount) | 829 | 680 | 82% | 83c | $-215.40 |
| polymarket | 0-2c | 405 | 357 | 88% | 87c | $+11.98 |
| polymarket | 2-4c | 178 | 139 | 78% | 80c | $-91.98 |
| polymarket | 4-6c | 88 | 66 | 75% | 78c | $-49.41 |
| polymarket | 6-8c | 40 | 30 | 75% | 73c | $+15.54 |
| polymarket | 8-10c | 20 | 17 | 85% | 72c | $+41.38 |
| polymarket | 10-15c | 29 | 19 | 66% | 69c | $-15.52 |
| polymarket | 15c+ | 18 | 12 | 67% | 47c | $+74.54 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 50 | 38 | 12 | 0 | $+79.56 |
| kalshi | Sell if it doubles | 50 | 38 | 12 | 38 | $+64.22 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 39 | 30 | 9 | 0 | $+37.98 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 10 | 5 | 5 | 0 | $-51.58 |
| polymarket | Hold to the end | 51 | 39 | 12 | 0 | $+77.60 |
| polymarket | Sell if it doubles | 51 | 39 | 12 | 37 | $+69.15 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 46 | 34 | 12 | 0 | $+30.20 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 35 | 26 | 9 | 0 | $+27.05 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 11 | 7 | 4 | 0 | $-31.45 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 66 | 32 | 48% |
| polymarket | 71 | 37 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 18, hit the target: 2, busted: 0

- Today on kalshi: $0.28 after 1 trades (active); started with $10.00, you'd have added $48.29 so far
- Today on polymarket: $0.45 after 1 trades (active); started with $10.00, you'd have added $58.39 so far
