# BTC 15-minute paper-trading bot

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 28 | 25 | 89% | 68¢ (fair said 81¢) | $+103.78 | $503.78 |
| polymarket | 2 | 2 | 100% | 66¢ (fair said 77¢) | $+12.11 | $412.11 |
| kalshi-6pct | 28 | 25 | 89% | 68¢ (fair said 81¢) | $+233.83 | $633.83 |
| polymarket-6pct | 2 | 2 | 100% | 66¢ (fair said 77¢) | $+24.88 | $424.88 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-13T14:00 | kalshi | down | 5.73 | 63¢ | 74¢ | WIN | $+7.07 |
| 12-13T12:30 | kalshi | down | 4.98 | 50¢ | 63¢ | WIN | $+12.06 |
| 12-13T12:15 | kalshi | up | 3.31 | 15¢ | 81¢ | LOSS | $-13.67 |
| 12-13T10:30 | kalshi | down | 5.98 | 81¢ | 89¢ | WIN | $+2.68 |
| 12-13T09:00 | kalshi | down | 2.47 | 86¢ | 97¢ | WIN | $+1.84 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 64 | 57 | 7 | $+98.78 |
| kalshi | 1c | 59 | 53 | 6 | $+125.89 |
| kalshi | 2c | 47 | 41 | 6 | $+118.57 |
| kalshi | 3c | 45 | 39 | 6 | $+119.12 |
| kalshi | 4c | 41 | 37 | 4 | $+165.66 |
| kalshi | 5c | 36 | 32 | 4 | $+151.68 |
| kalshi | 6c | 33 | 29 | 4 | $+146.90 |
| kalshi | 7c | 33 | 29 | 4 | $+140.90 |
| kalshi | 8c | 30 | 26 | 4 | $+132.11 |
| kalshi | 9c | 26 | 22 | 4 | $+118.98 |
| kalshi | 10c | 25 | 21 | 4 | $+118.09 |
| polymarket | 0c | 40 | 36 | 4 | $+19.40 |
| polymarket | 1c | 20 | 17 | 3 | $+9.16 |
| polymarket | 2c | 17 | 14 | 3 | $+0.95 |
| polymarket | 3c | 10 | 7 | 3 | $-12.31 |
| polymarket | 4c | 6 | 4 | 2 | $-9.50 |
| polymarket | 5c | 4 | 3 | 1 | $+1.19 |
| polymarket | 6c | 3 | 3 | 0 | $+12.85 |
| polymarket | 7c | 3 | 3 | 0 | $+12.85 |
| polymarket | 8c | 2 | 2 | 0 | $+11.34 |
| polymarket | 9c | 2 | 2 | 0 | $+11.34 |
| polymarket | 10c | 2 | 2 | 0 | $+11.34 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 64 | 53 | 83% | 84c | $-20.97 |
| kalshi | 0-2c | 50 | 45 | 90% | 87c | $+15.15 |
| kalshi | 2-4c | 34 | 28 | 82% | 81c | $+2.05 |
| kalshi | 4-6c | 24 | 21 | 88% | 80c | $+29.12 |
| kalshi | 6-8c | 21 | 19 | 90% | 73c | $+59.67 |
| kalshi | 8-10c | 16 | 15 | 94% | 77c | $+40.59 |
| kalshi | 10-15c | 15 | 14 | 93% | 71c | $+57.30 |
| kalshi | 15c+ | 14 | 11 | 79% | 51c | $+84.88 |
| polymarket | below fair (no discount) | 70 | 59 | 84% | 83c | $+1.68 |
| polymarket | 0-2c | 36 | 33 | 92% | 89c | $+16.72 |
| polymarket | 2-4c | 16 | 13 | 81% | 82c | $-4.21 |
| polymarket | 4-6c | 4 | 2 | 50% | 88c | $-21.57 |
| polymarket | 6-8c | 2 | 2 | 100% | 78c | $+6.52 |
| polymarket | 8-10c | 1 | 1 | 100% | 69c | $+5.01 |
| polymarket | 10-15c | 2 | 2 | 100% | 66c | $+11.34 |
| polymarket | 15c+ | 1 | 1 | 100% | 50c | $+11.57 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 0, hit the target: 0, busted: 0

- Today on kalshi: $58.21 after 5 trades (HIT); started with $10.00, you'd have added $0.00 so far
- Today on polymarket: $5.93 after 2 trades (active); started with $10.00, you'd have added $0.00 so far
