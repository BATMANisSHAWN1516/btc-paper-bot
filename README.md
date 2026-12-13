# BTC 15-minute paper-trading bot

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 19 | 18 | 95% | 66¢ (fair said 81¢) | $+97.64 | $497.64 |
| polymarket | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |
| kalshi-6pct | 19 | 18 | 95% | 66¢ (fair said 81¢) | $+220.30 | $620.30 |
| polymarket-6pct | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| kalshi | 0c | 42 | 40 | 2 | $+103.35 |
| kalshi | 1c | 38 | 36 | 2 | $+99.20 |
| kalshi | 2c | 30 | 28 | 2 | $+92.80 |
| kalshi | 3c | 28 | 26 | 2 | $+93.35 |
| kalshi | 4c | 26 | 24 | 2 | $+88.96 |
| kalshi | 5c | 23 | 21 | 2 | $+79.58 |
| kalshi | 6c | 20 | 18 | 2 | $+74.80 |
| kalshi | 7c | 20 | 18 | 2 | $+68.80 |
| kalshi | 8c | 19 | 17 | 2 | $+67.60 |
| kalshi | 9c | 16 | 14 | 2 | $+60.17 |
| kalshi | 10c | 15 | 13 | 2 | $+59.11 |
| polymarket | 0c | 23 | 22 | 1 | $+23.80 |
| polymarket | 1c | 10 | 9 | 1 | $+5.64 |
| polymarket | 2c | 8 | 7 | 1 | $+4.14 |
| polymarket | 3c | 4 | 3 | 1 | $-3.43 |
| polymarket | 4c | 2 | 1 | 1 | $-10.53 |
| polymarket | 5c | 2 | 1 | 1 | $-10.15 |
| polymarket | 6c | 1 | 1 | 0 | $+1.51 |
| polymarket | 7c | 1 | 1 | 0 | $+1.51 |
| polymarket | 8c | 0 | 0 | 0 | $+0.00 |
| polymarket | 9c | 0 | 0 | 0 | $+0.00 |
| polymarket | 10c | 0 | 0 | 0 | $+0.00 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 47 | 41 | 87% | 84c | $+9.57 |
| kalshi | 0-2c | 35 | 33 | 94% | 87c | $+31.85 |
| kalshi | 2-4c | 22 | 20 | 91% | 82c | $+31.02 |
| kalshi | 4-6c | 14 | 13 | 93% | 79c | $+32.49 |
| kalshi | 6-8c | 10 | 9 | 90% | 70c | $+35.32 |
| kalshi | 8-10c | 11 | 10 | 91% | 77c | $+23.09 |
| kalshi | 10-15c | 10 | 10 | 100% | 69c | $+56.16 |
| kalshi | 15c+ | 9 | 7 | 78% | 55c | $+27.04 |
| polymarket | below fair (no discount) | 50 | 45 | 90% | 84c | $+39.49 |
| polymarket | 0-2c | 23 | 22 | 96% | 89c | $+22.24 |
| polymarket | 2-4c | 8 | 7 | 88% | 85c | $+3.23 |
| polymarket | 4-6c | 2 | 1 | 50% | 93c | $-11.26 |
| polymarket | 6-8c | 1 | 1 | 100% | 88c | $+1.51 |
| polymarket | 8-10c | 0 | 0 | - | - | $+0.00 |
| polymarket | 10-15c | 0 | 0 | - | - | $+0.00 |
| polymarket | 15c+ | 0 | 0 | - | - | $+0.00 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 0, hit the target: 0, busted: 0

- Today on kalshi: $58.21 after 5 trades (HIT); started with $10.00, you'd have added $0.00 so far
- Today on polymarket: $10.00 after 0 trades (active); started with $10.00, you'd have added $0.00 so far
