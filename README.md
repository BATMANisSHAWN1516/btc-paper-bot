# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 33 | 29 | 88% | 68¢ (fair said 81¢) | $+112.56 | $512.56 |
| polymarket | 8 | 6 | 75% | 65¢ (fair said 78¢) | $+8.35 | $408.35 |
| kalshi-6pct | 33 | 29 | 88% | 68¢ (fair said 81¢) | $+256.42 | $656.42 |
| kalshi-double | 1 | 1 | 100% | 83¢ (fair said 94¢) | $+2.15 | $402.15 |
| polymarket-6pct | 8 | 6 | 75% | 65¢ (fair said 78¢) | $+15.01 | $415.01 |
| polymarket-double | 5 | 3 | 60% | 64¢ (fair said 79¢) | $-8.39 | $391.61 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-14T08:00 | polymarket | up | 4.47 | 51¢ | 65¢ | LOSS | $-12.66 |
| 12-14T07:00 | polymarket | up | 5.27 | 51¢ | 70¢ | LOSS | $-12.66 |
| 12-14T06:45 | polymarket | up | 5.23 | 50¢ | 74¢ | WIN | $+12.06 |
| 12-14T06:15 | polymarket | up | 5.53 | 81¢ | 90¢ | WIN | $+2.68 |
| 12-14T06:00 | polymarket | up | 3.33 | 85¢ | 94¢ | WIN | $+1.97 |
| 12-14T05:45 | polymarket | up | 4.94 | 70¢ | 79¢ | WIN | $+4.85 |
| 12-14T06:00 | kalshi | up | 3.33 | 83¢ | 94¢ | WIN | $+2.88 |
| 12-14T05:45 | kalshi | up | 4.95 | 70¢ | 79¢ | WIN | $+5.99 |
| 12-14T04:45 | kalshi | up | 5.79 | 55¢ | 67¢ | LOSS | $-15.89 |
| 12-14T04:15 | kalshi | down | 5.62 | 64¢ | 74¢ | WIN | $+7.90 |
| 12-14T02:15 | kalshi | up | 5.12 | 64¢ | 73¢ | WIN | $+7.90 |
| 12-14T01:30 | kalshi | up | 5.98 | 76¢ | 85¢ | WIN | $+4.31 |
| 12-14T01:00 | polymarket | down | 2.82 | 59¢ | 69¢ | WIN | $+7.86 |
| 12-14T01:15 | kalshi | down | 5.98 | 78¢ | 88¢ | WIN | $+3.95 |
| 12-14T01:00 | kalshi | up | 5.68 | 48¢ | 65¢ | LOSS | $-15.43 |
| 12-14T00:15 | kalshi | up | 5.82 | 84¢ | 92¢ | WIN | $+2.71 |
| 12-13T21:30 | polymarket | down | 5.98 | 72¢ | 84¢ | WIN | $+4.25 |
| 12-13T21:45 | kalshi | down | 3.89 | 78¢ | 87¢ | WIN | $+3.95 |
| 12-13T21:30 | kalshi | down | 5.54 | 69¢ | 83¢ | WIN | $+6.19 |
| 12-13T21:15 | kalshi | up | 5.15 | 69¢ | 79¢ | LOSS | $-15.51 |
| 12-13T20:00 | kalshi | up | 3.45 | 60¢ | 80¢ | WIN | $+9.57 |
| 12-13T19:45 | kalshi | up | 5.97 | 68¢ | 76¢ | WIN | $+6.40 |
| 12-13T18:30 | kalshi | up | 5.99 | 89¢ | 98¢ | WIN | $+1.65 |
| 12-13T18:15 | kalshi | up | 5.81 | 49¢ | 68¢ | WIN | $+14.28 |
| 12-13T17:15 | kalshi | up | 3.49 | 62¢ | 71¢ | WIN | $+7.99 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 92 | 81 | 11 | $+94.14 |
| kalshi | 1c | 81 | 71 | 10 | $+110.87 |
| kalshi | 2c | 62 | 53 | 9 | $+115.47 |
| kalshi | 3c | 57 | 49 | 8 | $+126.93 |
| kalshi | 4c | 52 | 46 | 6 | $+172.13 |
| kalshi | 5c | 44 | 39 | 5 | $+163.91 |
| kalshi | 6c | 39 | 34 | 5 | $+155.34 |
| kalshi | 7c | 37 | 32 | 5 | $+146.19 |
| kalshi | 8c | 34 | 29 | 5 | $+137.40 |
| kalshi | 9c | 30 | 25 | 5 | $+124.27 |
| kalshi | 10c | 27 | 22 | 5 | $+112.35 |
| polymarket | 0c | 62 | 55 | 7 | $+55.73 |
| polymarket | 1c | 37 | 31 | 6 | $+42.72 |
| polymarket | 2c | 29 | 23 | 6 | $+28.38 |
| polymarket | 3c | 21 | 16 | 5 | $+28.80 |
| polymarket | 4c | 17 | 13 | 4 | $+31.61 |
| polymarket | 5c | 15 | 12 | 3 | $+42.30 |
| polymarket | 6c | 13 | 11 | 2 | $+52.90 |
| polymarket | 7c | 13 | 11 | 2 | $+52.90 |
| polymarket | 8c | 12 | 10 | 2 | $+51.39 |
| polymarket | 9c | 11 | 9 | 2 | $+46.54 |
| polymarket | 10c | 10 | 8 | 2 | $+44.57 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 93 | 77 | 83% | 84c | $-39.24 |
| kalshi | 0-2c | 77 | 69 | 90% | 88c | $+10.52 |
| kalshi | 2-4c | 47 | 39 | 83% | 82c | $+0.03 |
| kalshi | 4-6c | 33 | 29 | 88% | 79c | $+45.02 |
| kalshi | 6-8c | 24 | 22 | 92% | 74c | $+67.67 |
| kalshi | 8-10c | 18 | 17 | 94% | 76c | $+51.62 |
| kalshi | 10-15c | 17 | 15 | 88% | 70c | $+51.56 |
| kalshi | 15c+ | 15 | 12 | 80% | 51c | $+93.54 |
| polymarket | below fair (no discount) | 96 | 82 | 85% | 84c | $+11.25 |
| polymarket | 0-2c | 51 | 47 | 92% | 89c | $+21.28 |
| polymarket | 2-4c | 20 | 16 | 80% | 81c | $-9.64 |
| polymarket | 4-6c | 9 | 7 | 78% | 84c | $-8.35 |
| polymarket | 6-8c | 3 | 3 | 100% | 79c | $+9.02 |
| polymarket | 8-10c | 4 | 4 | 100% | 76c | $+14.33 |
| polymarket | 10-15c | 4 | 3 | 75% | 66c | $+1.70 |
| polymarket | 15c+ | 9 | 8 | 89% | 54c | $+67.80 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 1 | 1 | 0 | 0 | $+2.88 |
| kalshi | Sell if it doubles | 1 | 1 | 0 | 1 | $+2.15 |
| polymarket | Hold to the end | 5 | 3 | 2 | 0 | $-8.61 |
| polymarket | Sell if it doubles | 5 | 3 | 2 | 1 | $-8.39 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 2, hit the target: 1, busted: 0

- Today on kalshi: $10.35 after 3 trades (active); started with $20.51, you'd have added $0.00 so far
- Today on polymarket: $4.64 after 5 trades (active); started with $10.00, you'd have added $4.07 so far
