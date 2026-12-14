# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 33 | 29 | 88% | 68¢ (fair said 81¢) | $+112.56 | $512.56 |
| polymarket | 2 | 2 | 100% | 66¢ (fair said 77¢) | $+12.11 | $412.11 |
| kalshi-6pct | 33 | 29 | 88% | 68¢ (fair said 81¢) | $+256.42 | $656.42 |
| kalshi-double | 1 | 1 | 100% | 83¢ (fair said 94¢) | $+2.15 | $402.15 |
| polymarket-6pct | 2 | 2 | 100% | 66¢ (fair said 77¢) | $+24.88 | $424.88 |
| polymarket-double | 1 | 1 | 100% | 85¢ (fair said 94¢) | $+1.82 | $401.82 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-13T15:15 | kalshi | up | 5.98 | 79¢ | 88¢ | WIN | $+3.37 |
| 12-13T15:00 | kalshi | up | 5.14 | 56¢ | 66¢ | WIN | $+9.72 |
| 12-13T14:15 | kalshi | up | 2.29 | 51¢ | 74¢ | WIN | $+11.81 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 80 | 70 | 10 | $+91.39 |
| kalshi | 1c | 74 | 65 | 9 | $+118.42 |
| kalshi | 2c | 59 | 50 | 9 | $+112.62 |
| kalshi | 3c | 55 | 47 | 8 | $+124.41 |
| kalshi | 4c | 51 | 45 | 6 | $+170.95 |
| kalshi | 5c | 43 | 38 | 5 | $+162.72 |
| kalshi | 6c | 38 | 33 | 5 | $+154.16 |
| kalshi | 7c | 37 | 32 | 5 | $+146.19 |
| kalshi | 8c | 34 | 29 | 5 | $+137.40 |
| kalshi | 9c | 30 | 25 | 5 | $+124.27 |
| kalshi | 10c | 27 | 22 | 5 | $+112.35 |
| polymarket | 0c | 51 | 45 | 6 | $+6.26 |
| polymarket | 1c | 27 | 22 | 5 | $-6.99 |
| polymarket | 2c | 20 | 15 | 5 | $-21.29 |
| polymarket | 3c | 13 | 9 | 4 | $-20.43 |
| polymarket | 4c | 9 | 6 | 3 | $-17.62 |
| polymarket | 5c | 7 | 5 | 2 | $-6.93 |
| polymarket | 6c | 5 | 4 | 1 | $+2.67 |
| polymarket | 7c | 5 | 4 | 1 | $+2.67 |
| polymarket | 8c | 4 | 3 | 1 | $+1.16 |
| polymarket | 9c | 3 | 3 | 0 | $+13.31 |
| polymarket | 10c | 2 | 2 | 0 | $+11.34 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 79 | 66 | 84% | 84c | $-16.88 |
| kalshi | 0-2c | 65 | 58 | 89% | 88c | $+7.78 |
| kalshi | 2-4c | 44 | 36 | 82% | 82c | $-2.81 |
| kalshi | 4-6c | 33 | 29 | 88% | 79c | $+45.02 |
| kalshi | 6-8c | 23 | 21 | 91% | 73c | $+66.49 |
| kalshi | 8-10c | 18 | 17 | 94% | 76c | $+51.62 |
| kalshi | 10-15c | 17 | 15 | 88% | 70c | $+51.56 |
| kalshi | 15c+ | 15 | 12 | 80% | 51c | $+93.54 |
| polymarket | below fair (no discount) | 88 | 74 | 84% | 84c | $-3.42 |
| polymarket | 0-2c | 47 | 42 | 89% | 89c | $+1.94 |
| polymarket | 2-4c | 18 | 13 | 72% | 81c | $-28.58 |
| polymarket | 4-6c | 7 | 4 | 57% | 85c | $-29.96 |
| polymarket | 6-8c | 2 | 2 | 100% | 78c | $+6.52 |
| polymarket | 8-10c | 3 | 2 | 67% | 75c | $-5.17 |
| polymarket | 10-15c | 2 | 2 | 100% | 66c | $+11.34 |
| polymarket | 15c+ | 1 | 1 | 100% | 50c | $+11.57 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 2, hit the target: 1, busted: 0

- Today on kalshi: $10.35 after 2 trades (active); started with $20.51, you'd have added $0.00 so far
- Today on polymarket: $5.04 after 2 trades (active); started with $10.00, you'd have added $4.07 so far
