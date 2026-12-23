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
| kalshi | 51 | 38 | 75% | 69¢ (fair said 80¢) | $+61.82 | $561.82 |
| polymarket | 53 | 40 | 75% | 69¢ (fair said 80¢) | $+62.70 | $562.70 |
| kalshi-6pct | 47 | 34 | 72% | 70¢ (fair said 80¢) | $+51.22 | $551.22 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 30 | 22 | 73% | 72¢ (fair said 83¢) | $+4.87 | $504.87 |
| kalshi-double | 51 | 38 | 75% | 69¢ (fair said 80¢) | $+47.02 | $547.02 |
| kalshi-fast | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 10 | 5 | 50% | 76¢ (fair said 85¢) | $-51.58 | $448.42 |
| kalshi-safe | 39 | 30 | 77% | 72¢ (fair said 82¢) | $+37.98 | $537.98 |
| polymarket-6pct | 47 | 34 | 72% | 69¢ (fair said 80¢) | $+39.34 | $539.34 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 35 | 26 | 74% | 70¢ (fair said 81¢) | $+27.05 | $527.05 |
| polymarket-double | 53 | 40 | 75% | 69¢ (fair said 80¢) | $+54.04 | $554.05 |
| polymarket-fast | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 11 | 7 | 64% | 75¢ (fair said 84¢) | $-31.45 | $468.55 |
| polymarket-safe | 47 | 35 | 74% | 70¢ (fair said 81¢) | $+32.54 | $532.54 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-22T13:30 | kalshi | down | 5.64 | 72¢ | 81¢ | LOSS | $-16.89 |
| 12-22T11:45 | kalshi | up | 5.27 | 59¢ | 68¢ | LOSS | $-17.61 |
| 12-21T11:30 | kalshi | up | 3.32 | 90¢ | 98¢ | LOSS | $-17.22 |
| 12-21T08:45 | polymarket | up | 4.49 | 82¢ | 93¢ | WIN | $+3.56 |
| 12-21T08:45 | kalshi | up | 4.5 | 79¢ | 92¢ | WIN | $+4.36 |
| 12-21T08:00 | polymarket | down | 5.97 | 65¢ | 73¢ | WIN | $+8.68 |
| 12-21T07:45 | polymarket | up | 2.42 | 70¢ | 84¢ | LOSS | $-17.87 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 468 | 392 | 76 | $-123.33 |
| kalshi | 1c | 289 | 227 | 62 | $-112.11 |
| kalshi | 2c | 198 | 147 | 51 | $-119.37 |
| kalshi | 3c | 145 | 104 | 41 | $-97.39 |
| kalshi | 4c | 106 | 76 | 30 | $-26.70 |
| kalshi | 5c | 80 | 55 | 25 | $-32.54 |
| kalshi | 6c | 56 | 36 | 20 | $-43.49 |
| kalshi | 7c | 43 | 27 | 16 | $-30.02 |
| kalshi | 8c | 34 | 20 | 14 | $-24.92 |
| kalshi | 9c | 28 | 15 | 13 | $-35.77 |
| kalshi | 10c | 23 | 12 | 11 | $-26.58 |
| polymarket | 0c | 493 | 417 | 76 | $+4.56 |
| polymarket | 1c | 312 | 249 | 63 | $+2.78 |
| polymarket | 2c | 229 | 174 | 55 | $-34.29 |
| polymarket | 3c | 168 | 127 | 41 | $+40.54 |
| polymarket | 4c | 124 | 91 | 33 | $+40.90 |
| polymarket | 5c | 92 | 66 | 26 | $+43.52 |
| polymarket | 6c | 70 | 52 | 18 | $+119.50 |
| polymarket | 7c | 57 | 43 | 14 | $+119.96 |
| polymarket | 8c | 52 | 38 | 14 | $+101.76 |
| polymarket | 9c | 46 | 32 | 14 | $+66.08 |
| polymarket | 10c | 42 | 28 | 14 | $+52.97 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 770 | 633 | 82% | 83c | $-179.16 |
| kalshi | 0-2c | 428 | 377 | 88% | 88c | $-4.43 |
| kalshi | 2-4c | 164 | 127 | 77% | 80c | $-111.49 |
| kalshi | 4-6c | 81 | 59 | 73% | 77c | $-68.61 |
| kalshi | 6-8c | 39 | 26 | 67% | 75c | $-58.76 |
| kalshi | 8-10c | 20 | 11 | 55% | 71c | $-54.85 |
| kalshi | 10-15c | 14 | 8 | 57% | 69c | $-30.24 |
| kalshi | 15c+ | 12 | 6 | 50% | 48c | $+4.10 |
| polymarket | below fair (no discount) | 872 | 719 | 82% | 83c | $-183.99 |
| polymarket | 0-2c | 433 | 382 | 88% | 87c | $+19.09 |
| polymarket | 2-4c | 184 | 144 | 78% | 80c | $-90.08 |
| polymarket | 4-6c | 90 | 68 | 76% | 78c | $-37.66 |
| polymarket | 6-8c | 41 | 30 | 73% | 73c | $+3.55 |
| polymarket | 8-10c | 20 | 17 | 85% | 72c | $+41.38 |
| polymarket | 10-15c | 29 | 19 | 66% | 69c | $-15.52 |
| polymarket | 15c+ | 19 | 13 | 68% | 48c | $+80.55 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 51 | 38 | 13 | 0 | $+61.82 |
| kalshi | Sell if it doubles | 51 | 38 | 13 | 38 | $+47.02 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 39 | 30 | 9 | 0 | $+37.98 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 10 | 5 | 5 | 0 | $-51.58 |
| kalshi | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Hold to the end | 53 | 40 | 13 | 0 | $+62.70 |
| polymarket | Sell if it doubles | 53 | 40 | 13 | 38 | $+54.04 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 47 | 35 | 12 | 0 | $+32.54 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 35 | 26 | 9 | 0 | $+27.05 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 11 | 7 | 4 | 0 | $-31.45 |
| polymarket | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 0 | 0 | 0 | 0 | $+0.00 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 67 | 32 | 48% |
| polymarket | 73 | 38 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 20, hit the target: 2, busted: 0

- Today on kalshi: $10.00 after 0 trades (active); started with $10.00, you'd have added $58.01 so far
- Today on polymarket: $10.00 after 0 trades (active); started with $10.00, you'd have added $67.94 so far
