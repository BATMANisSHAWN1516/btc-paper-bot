# BTC 15-minute paper-trading bot

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 24 | 22 | 92% | 67¢ (fair said 81¢) | $+108.24 | $508.24 |
| polymarket | 1 | 1 | 100% | 72¢ (fair said 84¢) | $+4.25 | $404.25 |
| kalshi-6pct | 24 | 22 | 92% | 67¢ (fair said 81¢) | $+246.31 | $646.31 |
| polymarket-6pct | 1 | 1 | 100% | 72¢ (fair said 84¢) | $+8.77 | $408.77 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-13T06:30 | kalshi | up | 4.8 | 66¢ | 78¢ | WIN | $+5.83 |
| 12-13T06:15 | kalshi | up | 5.13 | 64¢ | 73¢ | WIN | $+6.18 |
| 12-13T05:00 | kalshi | up | 5.8 | 90¢ | 98¢ | WIN | $+1.21 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 58 | 52 | 6 | $+102.44 |
| kalshi | 1c | 53 | 48 | 5 | $+129.56 |
| kalshi | 2c | 43 | 38 | 5 | $+122.54 |
| kalshi | 3c | 41 | 36 | 5 | $+123.09 |
| kalshi | 4c | 37 | 34 | 3 | $+169.63 |
| kalshi | 5c | 32 | 29 | 3 | $+155.65 |
| kalshi | 6c | 29 | 26 | 3 | $+150.87 |
| kalshi | 7c | 29 | 26 | 3 | $+144.87 |
| kalshi | 8c | 26 | 23 | 3 | $+136.08 |
| kalshi | 9c | 22 | 19 | 3 | $+123.47 |
| kalshi | 10c | 21 | 18 | 3 | $+122.58 |
| polymarket | 0c | 34 | 31 | 3 | $+26.13 |
| polymarket | 1c | 16 | 14 | 2 | $+16.11 |
| polymarket | 2c | 13 | 11 | 2 | $+7.90 |
| polymarket | 3c | 8 | 6 | 2 | $-1.79 |
| polymarket | 4c | 4 | 2 | 2 | $-18.17 |
| polymarket | 5c | 3 | 2 | 1 | $-5.90 |
| polymarket | 6c | 2 | 2 | 0 | $+5.76 |
| polymarket | 7c | 2 | 2 | 0 | $+5.76 |
| polymarket | 8c | 1 | 1 | 0 | $+4.25 |
| polymarket | 9c | 1 | 1 | 0 | $+4.25 |
| polymarket | 10c | 1 | 1 | 0 | $+4.25 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 60 | 50 | 83% | 84c | $-12.34 |
| kalshi | 0-2c | 46 | 41 | 89% | 87c | $+10.90 |
| kalshi | 2-4c | 30 | 25 | 83% | 81c | $+9.69 |
| kalshi | 4-6c | 20 | 18 | 90% | 80c | $+36.17 |
| kalshi | 6-8c | 17 | 16 | 94% | 71c | $+65.24 |
| kalshi | 8-10c | 14 | 13 | 93% | 76c | $+36.39 |
| kalshi | 10-15c | 12 | 11 | 92% | 69c | $+49.35 |
| kalshi | 15c+ | 13 | 11 | 85% | 51c | $+97.32 |
| polymarket | below fair (no discount) | 66 | 56 | 85% | 83c | $+9.78 |
| polymarket | 0-2c | 31 | 28 | 90% | 88c | $+13.25 |
| polymarket | 2-4c | 12 | 10 | 83% | 82c | $+2.74 |
| polymarket | 4-6c | 3 | 1 | 33% | 88c | $-23.15 |
| polymarket | 6-8c | 2 | 2 | 100% | 78c | $+6.52 |
| polymarket | 8-10c | 1 | 1 | 100% | 69c | $+5.01 |
| polymarket | 10-15c | 1 | 1 | 100% | 72c | $+4.25 |
| polymarket | 15c+ | 0 | 0 | - | - | $+0.00 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 0, hit the target: 0, busted: 0

- Today on kalshi: $58.21 after 5 trades (HIT); started with $10.00, you'd have added $0.00 so far
- Today on polymarket: $13.45 after 1 trades (active); started with $10.00, you'd have added $0.00 so far
