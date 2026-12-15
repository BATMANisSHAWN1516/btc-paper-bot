# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 5 | 4 | 80% | 69¢ (fair said 79¢) | $+9.78 | $509.78 |
| polymarket | 5 | 5 | 100% | 67¢ (fair said 78¢) | $+35.76 | $535.76 |
| kalshi-6pct | 5 | 4 | 80% | 69¢ (fair said 79¢) | $+18.56 | $518.56 |
| kalshi-double | 5 | 4 | 80% | 69¢ (fair said 79¢) | $+9.31 | $509.31 |
| kalshi-safe | 1 | 1 | 100% | 69¢ (fair said 84¢) | $+6.19 | $506.19 |
| polymarket-6pct | 5 | 5 | 100% | 67¢ (fair said 78¢) | $+74.75 | $574.75 |
| polymarket-double | 5 | 5 | 100% | 67¢ (fair said 78¢) | $+34.53 | $534.53 |
| polymarket-safe | 1 | 1 | 100% | 76¢ (fair said 86¢) | $+4.31 | $504.31 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-15T00:30 | polymarket | down | 2.28 | 76¢ | 86¢ | WIN | $+4.54 |
| 12-15T00:30 | kalshi | down | 2.29 | 69¢ | 84¢ | WIN | $+6.19 |
| 12-14T21:00 | polymarket | down | 4.75 | 73¢ | 84¢ | WIN | $+5.38 |
| 12-14T21:00 | kalshi | down | 4.75 | 74¢ | 82¢ | WIN | $+4.93 |
| 12-14T20:30 | polymarket | down | 4.63 | 60¢ | 68¢ | WIN | $+9.57 |
| 12-14T18:15 | polymarket | down | 3.46 | 60¢ | 72¢ | WIN | $+9.57 |
| 12-14T18:15 | kalshi | down | 2.52 | 66¢ | 75¢ | WIN | $+7.13 |
| 12-14T15:00 | polymarket | down | 3.82 | 68¢ | 80¢ | WIN | $+6.70 |
| 12-14T15:00 | kalshi | down | 3.83 | 68¢ | 79¢ | WIN | $+6.40 |
| 12-14T14:45 | kalshi | up | 3.86 | 66¢ | 75¢ | LOSS | $-14.87 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 54 | 44 | 10 | $-38.67 |
| kalshi | 1c | 35 | 25 | 10 | $-67.76 |
| kalshi | 2c | 25 | 17 | 8 | $-51.93 |
| kalshi | 3c | 18 | 12 | 6 | $-35.79 |
| kalshi | 4c | 15 | 11 | 4 | $-8.42 |
| kalshi | 5c | 11 | 9 | 2 | $+5.69 |
| kalshi | 6c | 8 | 6 | 2 | $-1.00 |
| kalshi | 7c | 6 | 4 | 2 | $-8.03 |
| kalshi | 8c | 6 | 4 | 2 | $-5.34 |
| kalshi | 9c | 4 | 3 | 1 | $+2.89 |
| kalshi | 10c | 3 | 2 | 1 | $-1.96 |
| polymarket | 0c | 94 | 80 | 14 | $+27.62 |
| polymarket | 1c | 59 | 47 | 12 | $+17.21 |
| polymarket | 2c | 46 | 35 | 11 | $+7.93 |
| polymarket | 3c | 35 | 26 | 9 | $+18.40 |
| polymarket | 4c | 29 | 22 | 7 | $+28.42 |
| polymarket | 5c | 25 | 19 | 6 | $+37.49 |
| polymarket | 6c | 20 | 16 | 4 | $+55.57 |
| polymarket | 7c | 19 | 16 | 3 | $+66.99 |
| polymarket | 8c | 18 | 15 | 3 | $+67.39 |
| polymarket | 9c | 16 | 13 | 3 | $+54.88 |
| polymarket | 10c | 15 | 12 | 3 | $+52.91 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 71 | 56 | 79% | 84c | $-60.62 |
| kalshi | 0-2c | 50 | 42 | 84% | 87c | $-21.80 |
| kalshi | 2-4c | 21 | 13 | 62% | 82c | $-68.22 |
| kalshi | 4-6c | 11 | 7 | 64% | 76c | $-22.11 |
| kalshi | 6-8c | 5 | 4 | 80% | 78c | $+2.22 |
| kalshi | 8-10c | 3 | 2 | 67% | 70c | $-3.38 |
| kalshi | 10-15c | 2 | 1 | 50% | 69c | $-6.97 |
| kalshi | 15c+ | 1 | 1 | 100% | 69c | $+5.01 |
| polymarket | below fair (no discount) | 152 | 126 | 83% | 83c | $-26.40 |
| polymarket | 0-2c | 79 | 69 | 87% | 88c | $-5.66 |
| polymarket | 2-4c | 34 | 25 | 74% | 81c | $-40.06 |
| polymarket | 4-6c | 18 | 13 | 72% | 81c | $-26.03 |
| polymarket | 6-8c | 8 | 6 | 75% | 79c | $-2.49 |
| polymarket | 8-10c | 5 | 5 | 100% | 73c | $+21.99 |
| polymarket | 10-15c | 9 | 7 | 78% | 68c | $+10.04 |
| polymarket | 15c+ | 9 | 8 | 89% | 54c | $+67.80 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 5 | 4 | 1 | 0 | $+9.78 |
| kalshi | Sell if it doubles | 5 | 4 | 1 | 4 | $+9.31 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 1 | 1 | 0 | 0 | $+6.19 |
| polymarket | Hold to the end | 5 | 5 | 0 | 0 | $+35.76 |
| polymarket | Sell if it doubles | 5 | 5 | 0 | 5 | $+34.53 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 1 | 1 | 0 | 0 | $+4.31 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 2, hit the target: 1, busted: 0

- Today on kalshi: $0.23 after 4 trades (active); started with $20.51, you'd have added $0.00 so far
- Today on polymarket: $4.20 after 10 trades (active); started with $10.00, you'd have added $4.07 so far
