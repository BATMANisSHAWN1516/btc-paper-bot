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
| kalshi | 53 | 40 | 75% | 69¢ (fair said 80¢) | $+75.99 | $575.99 |
| polymarket | 54 | 41 | 76% | 69¢ (fair said 80¢) | $+67.69 | $567.69 |
| kalshi-6pct | 49 | 36 | 73% | 70¢ (fair said 80¢) | $+79.21 | $579.21 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 30 | 22 | 73% | 72¢ (fair said 83¢) | $+4.87 | $504.87 |
| kalshi-double | 53 | 40 | 75% | 69¢ (fair said 80¢) | $+60.53 | $560.53 |
| kalshi-fast | 1 | 1 | 100% | 77¢ (fair said 89¢) | $+4.13 | $504.13 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 10 | 5 | 50% | 76¢ (fair said 85¢) | $-51.58 | $448.42 |
| kalshi-safe | 41 | 32 | 78% | 71¢ (fair said 82¢) | $+51.58 | $551.58 |
| polymarket-6pct | 48 | 35 | 73% | 69¢ (fair said 80¢) | $+48.88 | $548.88 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 35 | 26 | 74% | 70¢ (fair said 81¢) | $+27.05 | $527.05 |
| polymarket-double | 54 | 41 | 76% | 69¢ (fair said 80¢) | $+58.58 | $558.59 |
| polymarket-fast | 1 | 1 | 100% | 76¢ (fair said 89¢) | $+4.31 | $504.31 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 11 | 7 | 64% | 75¢ (fair said 84¢) | $-31.45 | $468.55 |
| polymarket-safe | 48 | 36 | 75% | 71¢ (fair said 81¢) | $+37.31 | $537.31 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-22T13:30 | kalshi | down | 5.64 | 72¢ | 81¢ | LOSS | $-16.89 |
| 12-22T11:45 | kalshi | up | 5.27 | 59¢ | 68¢ | LOSS | $-17.61 |
| 12-21T11:30 | kalshi | up | 3.32 | 90¢ | 98¢ | LOSS | $-17.22 |
| 12-21T08:45 | polymarket | up | 4.49 | 82¢ | 93¢ | WIN | $+3.56 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 478 | 402 | 76 | $-113.05 |
| kalshi | 1c | 294 | 232 | 62 | $-102.50 |
| kalshi | 2c | 201 | 150 | 51 | $-112.41 |
| kalshi | 3c | 146 | 105 | 41 | $-95.02 |
| kalshi | 4c | 107 | 77 | 30 | $-24.33 |
| kalshi | 5c | 81 | 56 | 25 | $-30.17 |
| kalshi | 6c | 57 | 37 | 20 | $-41.12 |
| kalshi | 7c | 44 | 28 | 16 | $-27.65 |
| kalshi | 8c | 34 | 20 | 14 | $-24.92 |
| kalshi | 9c | 28 | 15 | 13 | $-35.77 |
| kalshi | 10c | 23 | 12 | 11 | $-26.58 |
| polymarket | 0c | 502 | 426 | 76 | $+14.17 |
| polymarket | 1c | 317 | 254 | 63 | $+12.52 |
| polymarket | 2c | 233 | 178 | 55 | $-25.22 |
| polymarket | 3c | 171 | 130 | 41 | $+48.52 |
| polymarket | 4c | 127 | 94 | 33 | $+48.88 |
| polymarket | 5c | 92 | 66 | 26 | $+43.52 |
| polymarket | 6c | 70 | 52 | 18 | $+119.50 |
| polymarket | 7c | 57 | 43 | 14 | $+119.96 |
| polymarket | 8c | 52 | 38 | 14 | $+101.76 |
| polymarket | 9c | 46 | 32 | 14 | $+66.08 |
| polymarket | 10c | 42 | 28 | 14 | $+52.97 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 788 | 650 | 82% | 83c | $-158.58 |
| kalshi | 0-2c | 437 | 386 | 88% | 88c | $+3.48 |
| kalshi | 2-4c | 166 | 129 | 78% | 80c | $-106.89 |
| kalshi | 4-6c | 81 | 59 | 73% | 77c | $-68.61 |
| kalshi | 6-8c | 40 | 27 | 68% | 75c | $-56.39 |
| kalshi | 8-10c | 20 | 11 | 55% | 71c | $-54.85 |
| kalshi | 10-15c | 14 | 8 | 57% | 69c | $-30.24 |
| kalshi | 15c+ | 12 | 6 | 50% | 48c | $+4.10 |
| polymarket | below fair (no discount) | 890 | 736 | 83% | 83c | $-160.96 |
| polymarket | 0-2c | 440 | 389 | 88% | 88c | $+24.63 |
| polymarket | 2-4c | 185 | 145 | 78% | 80c | $-88.99 |
| polymarket | 4-6c | 93 | 71 | 76% | 78c | $-29.68 |
| polymarket | 6-8c | 41 | 30 | 73% | 73c | $+3.55 |
| polymarket | 8-10c | 20 | 17 | 85% | 72c | $+41.38 |
| polymarket | 10-15c | 29 | 19 | 66% | 69c | $-15.52 |
| polymarket | 15c+ | 19 | 13 | 68% | 48c | $+80.55 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 53 | 40 | 13 | 0 | $+75.99 |
| kalshi | Sell if it doubles | 53 | 40 | 13 | 40 | $+60.53 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 41 | 32 | 9 | 0 | $+51.58 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 10 | 5 | 5 | 0 | $-51.58 |
| kalshi | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 1 | 1 | 0 | 0 | $+4.13 |
| polymarket | Hold to the end | 54 | 41 | 13 | 0 | $+67.69 |
| polymarket | Sell if it doubles | 54 | 41 | 13 | 39 | $+58.58 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 48 | 36 | 12 | 0 | $+37.31 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 35 | 26 | 9 | 0 | $+27.05 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 11 | 7 | 4 | 0 | $-31.45 |
| polymarket | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 1 | 1 | 0 | 0 | $+4.31 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 69 | 33 | 48% |
| polymarket | 74 | 38 | 51% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 20, hit the target: 2, busted: 0

- Today on kalshi: $17.94 after 1 trades (active); started with $10.00, you'd have added $58.01 so far
- Today on polymarket: $12.72 after 0 trades (active); started with $10.00, you'd have added $67.94 so far
