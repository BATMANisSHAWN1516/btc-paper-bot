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
| kalshi | 55 | 42 | 76% | 70¢ (fair said 80¢) | $+85.84 | $585.84 |
| polymarket | 56 | 43 | 77% | 69¢ (fair said 80¢) | $+77.58 | $577.58 |
| kalshi-6pct | 51 | 38 | 75% | 70¢ (fair said 81¢) | $+99.55 | $599.55 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 30 | 22 | 73% | 72¢ (fair said 83¢) | $+4.87 | $504.87 |
| kalshi-double | 55 | 42 | 76% | 70¢ (fair said 80¢) | $+70.21 | $570.21 |
| kalshi-fast | 3 | 3 | 100% | 77¢ (fair said 87¢) | $+12.44 | $512.44 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 10 | 5 | 50% | 76¢ (fair said 85¢) | $-51.58 | $448.42 |
| kalshi-safe | 43 | 34 | 79% | 72¢ (fair said 82¢) | $+60.98 | $560.98 |
| polymarket-6pct | 50 | 37 | 74% | 69¢ (fair said 80¢) | $+68.50 | $568.50 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 35 | 26 | 74% | 70¢ (fair said 81¢) | $+27.05 | $527.05 |
| polymarket-double | 56 | 43 | 77% | 69¢ (fair said 80¢) | $+68.02 | $568.03 |
| polymarket-fast | 3 | 3 | 100% | 77¢ (fair said 87¢) | $+12.94 | $512.94 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 11 | 7 | 64% | 75¢ (fair said 84¢) | $-31.45 | $468.55 |
| polymarket-safe | 50 | 38 | 76% | 71¢ (fair said 81¢) | $+46.59 | $546.59 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 482 | 406 | 76 | $-104.30 |
| kalshi | 1c | 297 | 235 | 62 | $-93.80 |
| kalshi | 2c | 204 | 153 | 51 | $-103.30 |
| kalshi | 3c | 148 | 107 | 41 | $-89.81 |
| kalshi | 4c | 108 | 78 | 30 | $-20.24 |
| kalshi | 5c | 81 | 56 | 25 | $-30.17 |
| kalshi | 6c | 57 | 37 | 20 | $-41.12 |
| kalshi | 7c | 44 | 28 | 16 | $-27.65 |
| kalshi | 8c | 34 | 20 | 14 | $-24.92 |
| kalshi | 9c | 28 | 15 | 13 | $-35.77 |
| kalshi | 10c | 23 | 12 | 11 | $-26.58 |
| polymarket | 0c | 506 | 430 | 76 | $+25.03 |
| polymarket | 1c | 320 | 257 | 63 | $+21.27 |
| polymarket | 2c | 236 | 181 | 55 | $-16.42 |
| polymarket | 3c | 174 | 133 | 41 | $+54.68 |
| polymarket | 4c | 129 | 96 | 33 | $+54.22 |
| polymarket | 5c | 93 | 67 | 26 | $+47.92 |
| polymarket | 6c | 71 | 53 | 18 | $+123.90 |
| polymarket | 7c | 58 | 44 | 14 | $+124.36 |
| polymarket | 8c | 52 | 38 | 14 | $+101.76 |
| polymarket | 9c | 46 | 32 | 14 | $+66.08 |
| polymarket | 10c | 42 | 28 | 14 | $+52.97 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 792 | 654 | 83% | 83c | $-149.05 |
| kalshi | 0-2c | 440 | 389 | 88% | 88c | $+5.89 |
| kalshi | 2-4c | 169 | 132 | 78% | 80c | $-97.79 |
| kalshi | 4-6c | 82 | 60 | 73% | 77c | $-64.52 |
| kalshi | 6-8c | 40 | 27 | 68% | 75c | $-56.39 |
| kalshi | 8-10c | 20 | 11 | 55% | 71c | $-54.85 |
| kalshi | 10-15c | 14 | 8 | 57% | 69c | $-30.24 |
| kalshi | 15c+ | 12 | 6 | 50% | 48c | $+4.10 |
| polymarket | below fair (no discount) | 894 | 740 | 83% | 83c | $-151.61 |
| polymarket | 0-2c | 444 | 393 | 89% | 88c | $+31.01 |
| polymarket | 2-4c | 187 | 147 | 79% | 80c | $-83.16 |
| polymarket | 4-6c | 95 | 73 | 77% | 78c | $-24.34 |
| polymarket | 6-8c | 42 | 31 | 74% | 73c | $+7.95 |
| polymarket | 8-10c | 20 | 17 | 85% | 72c | $+41.38 |
| polymarket | 10-15c | 29 | 19 | 66% | 69c | $-15.52 |
| polymarket | 15c+ | 19 | 13 | 68% | 48c | $+80.55 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 55 | 42 | 13 | 0 | $+85.84 |
| kalshi | Sell if it doubles | 55 | 42 | 13 | 42 | $+70.21 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 43 | 34 | 9 | 0 | $+60.98 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 10 | 5 | 5 | 0 | $-51.58 |
| kalshi | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 3 | 3 | 0 | 0 | $+12.44 |
| polymarket | Hold to the end | 56 | 43 | 13 | 0 | $+77.58 |
| polymarket | Sell if it doubles | 56 | 43 | 13 | 41 | $+68.02 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 50 | 38 | 12 | 0 | $+46.59 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 35 | 26 | 9 | 0 | $+27.05 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 11 | 7 | 4 | 0 | $-31.45 |
| polymarket | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 3 | 3 | 0 | 0 | $+12.94 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 71 | 33 | 46% |
| polymarket | 76 | 39 | 51% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 20, hit the target: 2, busted: 0

- Today on kalshi: $29.55 after 3 trades (active); started with $10.00, you'd have added $58.01 so far
- Today on polymarket: $20.79 after 2 trades (active); started with $10.00, you'd have added $67.94 so far
