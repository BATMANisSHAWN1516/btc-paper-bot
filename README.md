# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 3 | 2 | 67% | 67¢ (fair said 76¢) | $-1.34 | $498.66 |
| polymarket | 2 | 2 | 100% | 64¢ (fair said 76¢) | $+16.27 | $516.27 |
| kalshi-6pct | 3 | 2 | 67% | 67¢ (fair said 76¢) | $-3.98 | $496.02 |
| kalshi-double | 3 | 2 | 67% | 67¢ (fair said 76¢) | $-1.69 | $498.31 |
| polymarket-6pct | 2 | 2 | 100% | 64¢ (fair said 76¢) | $+32.94 | $532.94 |
| polymarket-double | 2 | 2 | 100% | 64¢ (fair said 76¢) | $+15.76 | $515.76 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-14T18:15 | polymarket | down | 3.46 | 60¢ | 72¢ | WIN | $+9.57 |
| 12-14T18:15 | kalshi | down | 2.52 | 66¢ | 75¢ | WIN | $+7.13 |
| 12-14T15:00 | polymarket | down | 3.82 | 68¢ | 80¢ | WIN | $+6.70 |
| 12-14T15:00 | kalshi | down | 3.83 | 68¢ | 79¢ | WIN | $+6.40 |
| 12-14T14:45 | kalshi | up | 3.86 | 66¢ | 75¢ | LOSS | $-14.87 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 41 | 33 | 8 | $-36.84 |
| kalshi | 1c | 25 | 17 | 8 | $-65.77 |
| kalshi | 2c | 17 | 11 | 6 | $-44.72 |
| kalshi | 3c | 13 | 8 | 5 | $-36.42 |
| kalshi | 4c | 11 | 7 | 4 | $-21.22 |
| kalshi | 5c | 7 | 5 | 2 | $-7.48 |
| kalshi | 6c | 5 | 3 | 2 | $-12.59 |
| kalshi | 7c | 4 | 2 | 2 | $-16.98 |
| kalshi | 8c | 4 | 2 | 2 | $-14.29 |
| kalshi | 9c | 3 | 2 | 1 | $-2.12 |
| kalshi | 10c | 2 | 1 | 1 | $-6.97 |
| polymarket | 0c | 82 | 69 | 13 | $+13.79 |
| polymarket | 1c | 50 | 39 | 11 | $+7.32 |
| polymarket | 2c | 38 | 28 | 10 | $-3.10 |
| polymarket | 3c | 27 | 19 | 8 | $+6.25 |
| polymarket | 4c | 23 | 16 | 7 | $+10.17 |
| polymarket | 5c | 21 | 15 | 6 | $+19.84 |
| polymarket | 6c | 17 | 13 | 4 | $+40.42 |
| polymarket | 7c | 16 | 13 | 3 | $+51.84 |
| polymarket | 8c | 15 | 12 | 3 | $+52.24 |
| polymarket | 9c | 14 | 11 | 3 | $+47.39 |
| polymarket | 10c | 13 | 10 | 3 | $+45.42 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 50 | 39 | 78% | 84c | $-57.52 |
| kalshi | 0-2c | 41 | 33 | 80% | 86c | $-38.35 |
| kalshi | 2-4c | 15 | 9 | 60% | 84c | $-54.80 |
| kalshi | 4-6c | 10 | 6 | 60% | 75c | $-23.32 |
| kalshi | 6-8c | 4 | 3 | 75% | 78c | $-0.42 |
| kalshi | 8-10c | 2 | 1 | 50% | 68c | $-7.32 |
| kalshi | 10-15c | 2 | 1 | 50% | 69c | $-6.97 |
| kalshi | 15c+ | 0 | 0 | - | - | $+0.00 |
| polymarket | below fair (no discount) | 130 | 108 | 83% | 84c | $-30.07 |
| polymarket | 0-2c | 71 | 61 | 86% | 88c | $-21.39 |
| polymarket | 2-4c | 29 | 21 | 72% | 82c | $-43.32 |
| polymarket | 4-6c | 14 | 9 | 64% | 81c | $-36.79 |
| polymarket | 6-8c | 7 | 5 | 71% | 79c | $-6.27 |
| polymarket | 8-10c | 4 | 4 | 100% | 76c | $+14.33 |
| polymarket | 10-15c | 7 | 5 | 71% | 66c | $+2.55 |
| polymarket | 15c+ | 9 | 8 | 89% | 54c | $+67.80 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 3 | 2 | 1 | 0 | $-1.34 |
| kalshi | Sell if it doubles | 3 | 2 | 1 | 2 | $-1.69 |
| polymarket | Hold to the end | 2 | 2 | 0 | 0 | $+16.27 |
| polymarket | Sell if it doubles | 2 | 2 | 0 | 2 | $+15.76 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 2, hit the target: 1, busted: 0

- Today on kalshi: $0.23 after 4 trades (active); started with $20.51, you'd have added $0.00 so far
- Today on polymarket: $4.07 after 7 trades (active); started with $10.00, you'd have added $4.07 so far
