# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 2 | 1 | 50% | 67¢ (fair said 77¢) | $-8.47 | $491.53 |
| polymarket | 1 | 1 | 100% | 68¢ (fair said 80¢) | $+6.70 | $506.70 |
| kalshi-6pct | 2 | 1 | 50% | 67¢ (fair said 77¢) | $-17.92 | $482.08 |
| kalshi-double | 2 | 1 | 50% | 67¢ (fair said 77¢) | $-8.68 | $491.32 |
| polymarket-6pct | 1 | 1 | 100% | 68¢ (fair said 80¢) | $+13.40 | $513.40 |
| polymarket-double | 1 | 1 | 100% | 68¢ (fair said 80¢) | $+6.46 | $506.46 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-14T15:00 | polymarket | down | 3.82 | 68¢ | 80¢ | WIN | $+6.70 |
| 12-14T15:00 | kalshi | down | 3.83 | 68¢ | 79¢ | WIN | $+6.40 |
| 12-14T14:45 | kalshi | up | 3.86 | 66¢ | 75¢ | LOSS | $-14.87 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 38 | 30 | 8 | $-42.18 |
| kalshi | 1c | 24 | 16 | 8 | $-70.95 |
| kalshi | 2c | 16 | 10 | 6 | $-49.90 |
| kalshi | 3c | 12 | 7 | 5 | $-41.60 |
| kalshi | 4c | 10 | 6 | 4 | $-26.40 |
| kalshi | 5c | 7 | 5 | 2 | $-7.48 |
| kalshi | 6c | 5 | 3 | 2 | $-12.59 |
| kalshi | 7c | 4 | 2 | 2 | $-16.98 |
| kalshi | 8c | 4 | 2 | 2 | $-14.29 |
| kalshi | 9c | 3 | 2 | 1 | $-2.12 |
| kalshi | 10c | 2 | 1 | 1 | $-6.97 |
| polymarket | 0c | 81 | 68 | 13 | $+6.70 |
| polymarket | 1c | 49 | 38 | 11 | $+0.23 |
| polymarket | 2c | 37 | 27 | 10 | $-10.19 |
| polymarket | 3c | 26 | 18 | 8 | $-0.84 |
| polymarket | 4c | 22 | 15 | 7 | $+2.51 |
| polymarket | 5c | 20 | 14 | 6 | $+12.18 |
| polymarket | 6c | 16 | 12 | 4 | $+32.76 |
| polymarket | 7c | 15 | 12 | 3 | $+44.18 |
| polymarket | 8c | 14 | 11 | 3 | $+44.58 |
| polymarket | 9c | 13 | 10 | 3 | $+39.73 |
| polymarket | 10c | 12 | 9 | 3 | $+37.76 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 47 | 37 | 79% | 84c | $-46.10 |
| kalshi | 0-2c | 38 | 30 | 79% | 86c | $-43.36 |
| kalshi | 2-4c | 15 | 9 | 60% | 84c | $-54.80 |
| kalshi | 4-6c | 9 | 5 | 56% | 76c | $-28.50 |
| kalshi | 6-8c | 4 | 3 | 75% | 78c | $-0.42 |
| kalshi | 8-10c | 2 | 1 | 50% | 68c | $-7.32 |
| kalshi | 10-15c | 2 | 1 | 50% | 69c | $-6.97 |
| kalshi | 15c+ | 0 | 0 | - | - | $+0.00 |
| polymarket | below fair (no discount) | 127 | 106 | 83% | 84c | $-18.56 |
| polymarket | 0-2c | 70 | 60 | 86% | 88c | $-25.48 |
| polymarket | 2-4c | 28 | 20 | 71% | 83c | $-50.41 |
| polymarket | 4-6c | 14 | 9 | 64% | 81c | $-36.79 |
| polymarket | 6-8c | 6 | 4 | 67% | 81c | $-11.12 |
| polymarket | 8-10c | 4 | 4 | 100% | 76c | $+14.33 |
| polymarket | 10-15c | 6 | 4 | 67% | 67c | $-5.11 |
| polymarket | 15c+ | 9 | 8 | 89% | 54c | $+67.80 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 2 | 1 | 1 | 0 | $-8.47 |
| kalshi | Sell if it doubles | 2 | 1 | 1 | 1 | $-8.68 |
| polymarket | Hold to the end | 1 | 1 | 0 | 0 | $+6.70 |
| polymarket | Sell if it doubles | 1 | 1 | 0 | 1 | $+6.46 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 2, hit the target: 1, busted: 0

- Today on kalshi: $0.23 after 4 trades (active); started with $20.51, you'd have added $0.00 so far
- Today on polymarket: $2.54 after 6 trades (active); started with $10.00, you'd have added $4.07 so far
