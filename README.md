# BTC 15-minute paper-trading bot

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 27 | 24 | 89% | 67¢ (fair said 81¢) | $+99.47 | $499.47 |
| polymarket | 1 | 1 | 100% | 72¢ (fair said 84¢) | $+4.25 | $404.25 |
| kalshi-6pct | 27 | 24 | 89% | 67¢ (fair said 81¢) | $+222.70 | $622.70 |
| polymarket-6pct | 1 | 1 | 100% | 72¢ (fair said 84¢) | $+8.77 | $408.77 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-13T14:00 | kalshi | down | 5.73 | 63¢ | 74¢ | WIN | $+7.07 |
| 12-13T12:30 | kalshi | down | 4.98 | 50¢ | 63¢ | WIN | $+12.06 |
| 12-13T12:15 | kalshi | up | 3.31 | 15¢ | 81¢ | LOSS | $-13.67 |
| 12-13T10:30 | kalshi | down | 5.98 | 81¢ | 89¢ | WIN | $+2.68 |
| 12-13T09:00 | kalshi | down | 2.47 | 86¢ | 97¢ | WIN | $+1.84 |
| 12-13T08:15 | kalshi | down | 5.97 | 78¢ | 86¢ | WIN | $+3.32 |
| 12-13T08:00 | kalshi | up | 3.64 | 55¢ | 79¢ | WIN | $+9.51 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 63 | 56 | 7 | $+95.52 |
| kalshi | 1c | 58 | 52 | 6 | $+122.63 |
| kalshi | 2c | 46 | 40 | 6 | $+115.31 |
| kalshi | 3c | 44 | 38 | 6 | $+115.86 |
| kalshi | 4c | 40 | 36 | 4 | $+162.40 |
| kalshi | 5c | 35 | 31 | 4 | $+148.42 |
| kalshi | 6c | 32 | 28 | 4 | $+143.64 |
| kalshi | 7c | 32 | 28 | 4 | $+137.64 |
| kalshi | 8c | 29 | 25 | 4 | $+128.85 |
| kalshi | 9c | 25 | 21 | 4 | $+115.72 |
| kalshi | 10c | 24 | 20 | 4 | $+114.83 |
| polymarket | 0c | 39 | 36 | 3 | $+36.43 |
| polymarket | 1c | 19 | 17 | 2 | $+26.19 |
| polymarket | 2c | 16 | 14 | 2 | $+17.98 |
| polymarket | 3c | 9 | 7 | 2 | $+5.11 |
| polymarket | 4c | 5 | 2 | 3 | $-30.08 |
| polymarket | 5c | 4 | 2 | 2 | $-17.81 |
| polymarket | 6c | 3 | 2 | 1 | $-6.15 |
| polymarket | 7c | 3 | 2 | 1 | $-6.15 |
| polymarket | 8c | 2 | 1 | 1 | $-7.66 |
| polymarket | 9c | 2 | 1 | 1 | $-7.66 |
| polymarket | 10c | 2 | 1 | 1 | $-7.66 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 63 | 52 | 83% | 84c | $-21.48 |
| kalshi | 0-2c | 50 | 45 | 90% | 87c | $+15.15 |
| kalshi | 2-4c | 33 | 27 | 82% | 81c | $+0.08 |
| kalshi | 4-6c | 23 | 20 | 87% | 80c | $+27.15 |
| kalshi | 6-8c | 20 | 18 | 90% | 72c | $+58.46 |
| kalshi | 8-10c | 15 | 14 | 93% | 77c | $+38.49 |
| kalshi | 10-15c | 14 | 13 | 93% | 71c | $+54.04 |
| kalshi | 15c+ | 14 | 11 | 79% | 51c | $+84.88 |
| polymarket | below fair (no discount) | 69 | 59 | 86% | 83c | $+18.01 |
| polymarket | 0-2c | 35 | 32 | 91% | 89c | $+15.01 |
| polymarket | 2-4c | 15 | 13 | 87% | 81c | $+12.82 |
| polymarket | 4-6c | 3 | 1 | 33% | 88c | $-23.15 |
| polymarket | 6-8c | 2 | 2 | 100% | 78c | $+6.52 |
| polymarket | 8-10c | 1 | 1 | 100% | 69c | $+5.01 |
| polymarket | 10-15c | 2 | 1 | 50% | 66c | $-7.66 |
| polymarket | 15c+ | 1 | 0 | 0% | 50c | $-12.43 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 0, hit the target: 0, busted: 0

- Today on kalshi: $58.21 after 5 trades (HIT); started with $10.00, you'd have added $0.00 so far
- Today on polymarket: $5.93 after 2 trades (active); started with $10.00, you'd have added $0.00 so far
