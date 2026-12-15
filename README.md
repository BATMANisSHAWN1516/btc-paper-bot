# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 4 | 3 | 75% | 68¢ (fair said 78¢) | $+3.59 | $503.59 |
| polymarket | 4 | 4 | 100% | 65¢ (fair said 76¢) | $+31.22 | $531.22 |
| kalshi-6pct | 4 | 3 | 75% | 68¢ (fair said 78¢) | $+5.88 | $505.88 |
| kalshi-double | 4 | 3 | 75% | 68¢ (fair said 78¢) | $+3.19 | $503.19 |
| kalshi-safe | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-6pct | 4 | 4 | 100% | 65¢ (fair said 76¢) | $+64.76 | $564.76 |
| polymarket-double | 4 | 4 | 100% | 65¢ (fair said 76¢) | $+30.21 | $530.21 |
| polymarket-safe | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| kalshi | 0c | 53 | 43 | 10 | $-45.57 |
| kalshi | 1c | 34 | 24 | 10 | $-74.66 |
| kalshi | 2c | 24 | 16 | 8 | $-54.43 |
| kalshi | 3c | 17 | 11 | 6 | $-40.80 |
| kalshi | 4c | 14 | 10 | 4 | $-13.43 |
| kalshi | 5c | 10 | 8 | 2 | $+0.68 |
| kalshi | 6c | 7 | 5 | 2 | $-6.01 |
| kalshi | 7c | 5 | 3 | 2 | $-13.04 |
| kalshi | 8c | 5 | 3 | 2 | $-10.35 |
| kalshi | 9c | 3 | 2 | 1 | $-2.12 |
| kalshi | 10c | 2 | 1 | 1 | $-6.97 |
| polymarket | 0c | 93 | 79 | 14 | $+21.79 |
| polymarket | 1c | 58 | 46 | 12 | $+15.11 |
| polymarket | 2c | 45 | 34 | 11 | $+4.53 |
| polymarket | 3c | 34 | 25 | 9 | $+15.00 |
| polymarket | 4c | 28 | 21 | 7 | $+25.02 |
| polymarket | 5c | 24 | 18 | 6 | $+34.09 |
| polymarket | 6c | 19 | 15 | 4 | $+52.17 |
| polymarket | 7c | 18 | 15 | 3 | $+63.59 |
| polymarket | 8c | 17 | 14 | 3 | $+63.99 |
| polymarket | 9c | 15 | 12 | 3 | $+51.48 |
| polymarket | 10c | 14 | 11 | 3 | $+49.51 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 70 | 55 | 79% | 84c | $-65.02 |
| kalshi | 0-2c | 49 | 41 | 84% | 87c | $-28.70 |
| kalshi | 2-4c | 20 | 12 | 60% | 82c | $-70.72 |
| kalshi | 4-6c | 11 | 7 | 64% | 76c | $-22.11 |
| kalshi | 6-8c | 5 | 4 | 80% | 78c | $+2.22 |
| kalshi | 8-10c | 3 | 2 | 67% | 70c | $-3.38 |
| kalshi | 10-15c | 2 | 1 | 50% | 69c | $-6.97 |
| kalshi | 15c+ | 0 | 0 | - | - | $+0.00 |
| polymarket | below fair (no discount) | 151 | 125 | 83% | 83c | $-30.18 |
| polymarket | 0-2c | 78 | 68 | 87% | 88c | $-11.49 |
| polymarket | 2-4c | 34 | 25 | 74% | 81c | $-40.06 |
| polymarket | 4-6c | 18 | 13 | 72% | 81c | $-26.03 |
| polymarket | 6-8c | 8 | 6 | 75% | 79c | $-2.49 |
| polymarket | 8-10c | 5 | 5 | 100% | 73c | $+21.99 |
| polymarket | 10-15c | 8 | 6 | 75% | 67c | $+6.64 |
| polymarket | 15c+ | 9 | 8 | 89% | 54c | $+67.80 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 4 | 3 | 1 | 0 | $+3.59 |
| kalshi | Sell if it doubles | 4 | 3 | 1 | 3 | $+3.19 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Hold to the end | 4 | 4 | 0 | 0 | $+31.22 |
| polymarket | Sell if it doubles | 4 | 4 | 0 | 4 | $+30.21 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 0 | 0 | 0 | 0 | $+0.00 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 2, hit the target: 1, busted: 0

- Today on kalshi: $0.23 after 4 trades (active); started with $20.51, you'd have added $0.00 so far
- Today on polymarket: $8.40 after 9 trades (active); started with $10.00, you'd have added $4.07 so far
