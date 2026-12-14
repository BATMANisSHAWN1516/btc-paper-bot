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
| kalshi | 0c | 33 | 26 | 7 | $-30.25 |
| kalshi | 1c | 23 | 16 | 7 | $-58.73 |
| kalshi | 2c | 15 | 10 | 5 | $-37.68 |
| kalshi | 3c | 11 | 7 | 4 | $-29.38 |
| kalshi | 4c | 9 | 6 | 3 | $-14.18 |
| kalshi | 5c | 7 | 5 | 2 | $-7.48 |
| kalshi | 6c | 5 | 3 | 2 | $-12.59 |
| kalshi | 7c | 4 | 2 | 2 | $-16.98 |
| kalshi | 8c | 4 | 2 | 2 | $-14.29 |
| kalshi | 9c | 3 | 2 | 1 | $-2.12 |
| kalshi | 10c | 2 | 1 | 1 | $-6.97 |
| polymarket | 0c | 76 | 64 | 12 | $+14.38 |
| polymarket | 1c | 48 | 38 | 10 | $+11.73 |
| polymarket | 2c | 36 | 27 | 9 | $+1.31 |
| polymarket | 3c | 25 | 18 | 7 | $+11.38 |
| polymarket | 4c | 21 | 15 | 6 | $+14.73 |
| polymarket | 5c | 19 | 14 | 5 | $+24.40 |
| polymarket | 6c | 16 | 12 | 4 | $+32.76 |
| polymarket | 7c | 15 | 12 | 3 | $+44.18 |
| polymarket | 8c | 14 | 11 | 3 | $+44.58 |
| polymarket | 9c | 13 | 10 | 3 | $+39.73 |
| polymarket | 10c | 12 | 9 | 3 | $+37.76 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 41 | 33 | 80% | 84c | $-26.20 |
| kalshi | 0-2c | 33 | 26 | 79% | 85c | $-31.51 |
| kalshi | 2-4c | 14 | 9 | 64% | 86c | $-42.81 |
| kalshi | 4-6c | 8 | 5 | 62% | 76c | $-16.28 |
| kalshi | 6-8c | 4 | 3 | 75% | 78c | $-0.42 |
| kalshi | 8-10c | 2 | 1 | 50% | 68c | $-7.32 |
| kalshi | 10-15c | 2 | 1 | 50% | 69c | $-6.97 |
| kalshi | 15c+ | 0 | 0 | - | - | $+0.00 |
| polymarket | below fair (no discount) | 121 | 102 | 84% | 83c | $+1.44 |
| polymarket | 0-2c | 65 | 56 | 86% | 88c | $-17.64 |
| polymarket | 2-4c | 27 | 20 | 74% | 83c | $-38.91 |
| polymarket | 4-6c | 13 | 9 | 69% | 82c | $-24.57 |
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
