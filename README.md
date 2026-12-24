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
| kalshi | 61 | 47 | 77% | 70¢ (fair said 81¢) | $+103.13 | $603.13 |
| polymarket | 61 | 47 | 77% | 69¢ (fair said 80¢) | $+93.05 | $593.05 |
| kalshi-6pct | 57 | 43 | 75% | 70¢ (fair said 81¢) | $+135.78 | $635.78 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 30 | 22 | 73% | 72¢ (fair said 83¢) | $+4.87 | $504.87 |
| kalshi-double | 61 | 47 | 77% | 70¢ (fair said 81¢) | $+87.21 | $587.22 |
| kalshi-fast | 7 | 6 | 86% | 74¢ (fair said 86¢) | $+15.35 | $515.35 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 11 | 5 | 45% | 75¢ (fair said 84¢) | $-64.79 | $435.21 |
| kalshi-safe | 49 | 39 | 80% | 72¢ (fair said 83¢) | $+77.62 | $577.62 |
| polymarket-6pct | 55 | 41 | 75% | 69¢ (fair said 80¢) | $+98.06 | $598.06 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 35 | 26 | 74% | 70¢ (fair said 81¢) | $+27.05 | $527.05 |
| polymarket-double | 61 | 47 | 77% | 69¢ (fair said 80¢) | $+82.13 | $582.14 |
| polymarket-fast | 7 | 6 | 86% | 72¢ (fair said 84¢) | $+17.95 | $517.95 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 12 | 7 | 58% | 75¢ (fair said 83¢) | $-38.50 | $461.50 |
| polymarket-safe | 55 | 42 | 76% | 71¢ (fair said 82¢) | $+61.15 | $561.15 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-24T04:45 | polymarket | down | 4.54 | 65¢ | 85¢ | WIN | $+8.68 |
| 12-24T04:45 | kalshi | down | 4.55 | 69¢ | 86¢ | WIN | $+7.37 |
| 12-24T03:15 | polymarket | down | 2.79 | 57¢ | 81¢ | WIN | $+12.38 |
| 12-24T03:15 | kalshi | down | 2.79 | 61¢ | 81¢ | WIN | $+10.45 |
| 12-23T19:30 | kalshi | up | 4.11 | 74¢ | 84¢ | WIN | $+5.67 |
| 12-23T17:45 | polymarket | up | 3.28 | 65¢ | 82¢ | WIN | $+8.32 |
| 12-23T17:45 | kalshi | up | 3.28 | 66¢ | 82¢ | WIN | $+8.10 |
| 12-23T13:30 | polymarket | down | 5.95 | 73¢ | 81¢ | LOSS | $-17.11 |
| 12-23T13:30 | kalshi | down | 5.95 | 73¢ | 82¢ | LOSS | $-17.86 |
| 12-23T13:15 | polymarket | up | 3.8 | 83¢ | 93¢ | WIN | $+3.20 |
| 12-23T13:15 | kalshi | up | 3.8 | 82¢ | 94¢ | WIN | $+3.56 |
| 12-23T12:45 | polymarket | down | 5.81 | 82¢ | 91¢ | WIN | $+3.56 |
| 12-23T12:45 | kalshi | down | 5.81 | 80¢ | 90¢ | WIN | $+3.96 |
| 12-23T12:30 | polymarket | up | 4.97 | 71¢ | 82¢ | WIN | $+6.33 |
| 12-23T12:30 | kalshi | up | 4.98 | 73¢ | 81¢ | WIN | $+5.89 |
| 12-23T08:45 | kalshi | down | 3.63 | 62¢ | 83¢ | WIN | $+9.81 |
| 12-23T07:30 | polymarket | up | 4.94 | 76¢ | 89¢ | WIN | $+4.99 |
| 12-23T07:30 | kalshi | up | 4.94 | 78¢ | 89¢ | WIN | $+4.36 |
| 12-23T04:45 | polymarket | up | 5.92 | 86¢ | 95¢ | WIN | $+2.48 |
| 12-23T00:45 | polymarket | down | 3.57 | 60¢ | 70¢ | LOSS | $-17.38 |
| 12-23T00:45 | kalshi | down | 3.51 | 52¢ | 61¢ | LOSS | $-17.74 |
| 12-22T19:30 | polymarket | up | 5.69 | 72¢ | 83¢ | WIN | $+6.11 |
| 12-22T19:30 | kalshi | up | 5.7 | 72¢ | 84¢ | WIN | $+6.11 |
| 12-22T19:00 | polymarket | down | 3.99 | 76¢ | 85¢ | LOSS | $-17.78 |
| 12-22T18:00 | polymarket | down | 3.48 | 61¢ | 70¢ | WIN | $+10.45 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 521 | 437 | 84 | $-155.05 |
| kalshi | 1c | 323 | 253 | 70 | $-149.92 |
| kalshi | 2c | 225 | 166 | 59 | $-166.20 |
| kalshi | 3c | 160 | 113 | 47 | $-142.57 |
| kalshi | 4c | 116 | 81 | 35 | $-64.95 |
| kalshi | 5c | 86 | 59 | 27 | $-39.54 |
| kalshi | 6c | 61 | 39 | 22 | $-53.86 |
| kalshi | 7c | 47 | 30 | 17 | $-28.63 |
| kalshi | 8c | 37 | 22 | 15 | $-25.90 |
| kalshi | 9c | 31 | 17 | 14 | $-36.75 |
| kalshi | 10c | 26 | 14 | 12 | $-27.56 |
| polymarket | 0c | 552 | 468 | 84 | $+18.16 |
| polymarket | 1c | 351 | 282 | 69 | $+21.08 |
| polymarket | 2c | 257 | 196 | 61 | $-31.17 |
| polymarket | 3c | 189 | 143 | 46 | $+36.83 |
| polymarket | 4c | 142 | 104 | 38 | $+36.77 |
| polymarket | 5c | 100 | 71 | 29 | $+32.93 |
| polymarket | 6c | 76 | 56 | 20 | $+115.57 |
| polymarket | 7c | 61 | 46 | 15 | $+124.37 |
| polymarket | 8c | 55 | 40 | 15 | $+101.78 |
| polymarket | 9c | 48 | 34 | 14 | $+78.08 |
| polymarket | 10c | 44 | 30 | 14 | $+64.97 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 857 | 706 | 82% | 83c | $-176.58 |
| kalshi | 0-2c | 471 | 416 | 88% | 88c | $-18.80 |
| kalshi | 2-4c | 187 | 143 | 76% | 80c | $-160.33 |
| kalshi | 4-6c | 88 | 61 | 69% | 77c | $-119.85 |
| kalshi | 6-8c | 42 | 27 | 64% | 75c | $-80.21 |
| kalshi | 8-10c | 21 | 11 | 52% | 71c | $-67.14 |
| kalshi | 10-15c | 15 | 8 | 53% | 69c | $-42.06 |
| kalshi | 15c+ | 14 | 8 | 57% | 51c | $+14.94 |
| polymarket | below fair (no discount) | 959 | 793 | 83% | 83c | $-157.36 |
| polymarket | 0-2c | 483 | 427 | 88% | 87c | $+35.02 |
| polymarket | 2-4c | 201 | 157 | 78% | 80c | $-102.81 |
| polymarket | 4-6c | 104 | 78 | 75% | 77c | $-45.28 |
| polymarket | 6-8c | 45 | 32 | 71% | 73c | $-12.45 |
| polymarket | 8-10c | 21 | 17 | 81% | 72c | $+29.39 |
| polymarket | 10-15c | 29 | 19 | 66% | 69c | $-15.52 |
| polymarket | 15c+ | 21 | 15 | 71% | 49c | $+92.55 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 61 | 47 | 14 | 0 | $+103.13 |
| kalshi | Sell if it doubles | 61 | 47 | 14 | 47 | $+87.21 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 49 | 39 | 10 | 0 | $+77.62 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 11 | 5 | 6 | 0 | $-64.79 |
| kalshi | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 7 | 6 | 1 | 0 | $+15.35 |
| polymarket | Hold to the end | 61 | 47 | 14 | 0 | $+93.05 |
| polymarket | Sell if it doubles | 61 | 47 | 14 | 45 | $+82.13 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 55 | 42 | 13 | 0 | $+61.15 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 35 | 26 | 9 | 0 | $+27.05 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 12 | 7 | 5 | 0 | $-38.50 |
| polymarket | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 7 | 6 | 1 | 0 | $+17.95 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 77 | 36 | 47% |
| polymarket | 81 | 42 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 22, hit the target: 2, busted: 0

- Today on kalshi: $10.00 after 0 trades (active); started with $10.00, you'd have added $67.49 so far
- Today on polymarket: $10.00 after 0 trades (active); started with $10.00, you'd have added $77.86 so far
