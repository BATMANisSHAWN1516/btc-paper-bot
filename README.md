# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 33 | 29 | 88% | 68¢ (fair said 81¢) | $+112.56 | $512.56 |
| polymarket | 5 | 5 | 100% | 73¢ (fair said 83¢) | $+21.61 | $421.61 |
| kalshi-6pct | 33 | 29 | 88% | 68¢ (fair said 81¢) | $+256.42 | $656.42 |
| kalshi-double | 1 | 1 | 100% | 83¢ (fair said 94¢) | $+2.15 | $402.15 |
| polymarket-6pct | 5 | 5 | 100% | 73¢ (fair said 83¢) | $+44.79 | $444.79 |
| polymarket-double | 2 | 2 | 100% | 83¢ (fair said 92¢) | $+4.32 | $404.32 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-13T16:15 | kalshi | up | 2.46 | 65¢ | 77¢ | WIN | $+7.01 |
| 12-13T15:45 | kalshi | up | 2.98 | 78¢ | 87¢ | WIN | $+3.53 |
| 12-13T15:30 | kalshi | down | 3.79 | 85¢ | 96¢ | WIN | $+2.25 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 82 | 72 | 10 | $+94.01 |
| kalshi | 1c | 76 | 67 | 9 | $+121.04 |
| kalshi | 2c | 60 | 51 | 9 | $+114.72 |
| kalshi | 3c | 56 | 48 | 8 | $+126.51 |
| kalshi | 4c | 51 | 45 | 6 | $+170.95 |
| kalshi | 5c | 43 | 38 | 5 | $+162.72 |
| kalshi | 6c | 38 | 33 | 5 | $+154.16 |
| kalshi | 7c | 37 | 32 | 5 | $+146.19 |
| kalshi | 8c | 34 | 29 | 5 | $+137.40 |
| kalshi | 9c | 30 | 25 | 5 | $+124.27 |
| kalshi | 10c | 27 | 22 | 5 | $+112.35 |
| polymarket | 0c | 54 | 49 | 5 | $+47.19 |
| polymarket | 1c | 30 | 26 | 4 | $+33.94 |
| polymarket | 2c | 23 | 19 | 4 | $+19.64 |
| polymarket | 3c | 16 | 13 | 3 | $+20.50 |
| polymarket | 4c | 12 | 10 | 2 | $+23.31 |
| polymarket | 5c | 10 | 9 | 1 | $+34.00 |
| polymarket | 6c | 8 | 8 | 0 | $+44.60 |
| polymarket | 7c | 8 | 8 | 0 | $+44.60 |
| polymarket | 8c | 7 | 7 | 0 | $+43.09 |
| polymarket | 9c | 6 | 6 | 0 | $+38.24 |
| polymarket | 10c | 5 | 5 | 0 | $+36.27 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 82 | 69 | 84% | 84c | $-12.26 |
| kalshi | 0-2c | 67 | 60 | 90% | 88c | $+10.39 |
| kalshi | 2-4c | 45 | 37 | 82% | 82c | $-0.71 |
| kalshi | 4-6c | 33 | 29 | 88% | 79c | $+45.02 |
| kalshi | 6-8c | 23 | 21 | 91% | 73c | $+66.49 |
| kalshi | 8-10c | 18 | 17 | 94% | 76c | $+51.62 |
| kalshi | 10-15c | 17 | 15 | 88% | 70c | $+51.56 |
| kalshi | 15c+ | 15 | 12 | 80% | 51c | $+93.54 |
| polymarket | below fair (no discount) | 88 | 75 | 85% | 84c | $+12.58 |
| polymarket | 0-2c | 47 | 43 | 91% | 89c | $+17.94 |
| polymarket | 2-4c | 19 | 15 | 79% | 81c | $-10.08 |
| polymarket | 4-6c | 8 | 6 | 75% | 84c | $-11.46 |
| polymarket | 6-8c | 3 | 3 | 100% | 79c | $+9.02 |
| polymarket | 8-10c | 4 | 4 | 100% | 76c | $+14.33 |
| polymarket | 10-15c | 3 | 3 | 100% | 71c | $+13.84 |
| polymarket | 15c+ | 4 | 4 | 100% | 58c | $+36.50 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 1 | 1 | 0 | 0 | $+2.88 |
| kalshi | Sell if it doubles | 1 | 1 | 0 | 1 | $+2.15 |
| polymarket | Hold to the end | 2 | 2 | 0 | 0 | $+4.65 |
| polymarket | Sell if it doubles | 2 | 2 | 0 | 1 | $+4.32 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 2, hit the target: 1, busted: 0

- Today on kalshi: $10.35 after 2 trades (active); started with $20.51, you'd have added $0.00 so far
- Today on polymarket: $5.74 after 3 trades (active); started with $10.00, you'd have added $4.07 so far
