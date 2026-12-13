# BTC 15-minute paper-trading bot

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 22 | 20 | 91% | 66¢ (fair said 81¢) | $+98.10 | $498.10 |
| polymarket | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |
| kalshi-6pct | 22 | 20 | 91% | 66¢ (fair said 81¢) | $+220.70 | $620.70 |
| polymarket-6pct | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| kalshi | 0c | 48 | 44 | 4 | $+93.81 |
| kalshi | 1c | 44 | 40 | 4 | $+89.67 |
| kalshi | 2c | 35 | 31 | 4 | $+83.13 |
| kalshi | 3c | 33 | 29 | 4 | $+83.68 |
| kalshi | 4c | 31 | 28 | 3 | $+119.46 |
| kalshi | 5c | 27 | 24 | 3 | $+108.94 |
| kalshi | 6c | 24 | 21 | 3 | $+104.16 |
| kalshi | 7c | 24 | 21 | 3 | $+98.16 |
| kalshi | 8c | 23 | 20 | 3 | $+96.96 |
| kalshi | 9c | 19 | 16 | 3 | $+84.35 |
| kalshi | 10c | 18 | 15 | 3 | $+83.29 |
| polymarket | 0c | 28 | 26 | 2 | $+21.83 |
| polymarket | 1c | 12 | 10 | 2 | $-0.76 |
| polymarket | 2c | 10 | 8 | 2 | $-2.26 |
| polymarket | 3c | 6 | 4 | 2 | $-9.98 |
| polymarket | 4c | 3 | 1 | 2 | $-22.42 |
| polymarket | 5c | 2 | 1 | 1 | $-10.15 |
| polymarket | 6c | 1 | 1 | 0 | $+1.51 |
| polymarket | 7c | 1 | 1 | 0 | $+1.51 |
| polymarket | 8c | 0 | 0 | 0 | $+0.00 |
| polymarket | 9c | 0 | 0 | 0 | $+0.00 |
| polymarket | 10c | 0 | 0 | 0 | $+0.00 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 50 | 42 | 84% | 84c | $-12.82 |
| kalshi | 0-2c | 38 | 35 | 92% | 88c | $+21.83 |
| kalshi | 2-4c | 25 | 21 | 84% | 82c | $+8.02 |
| kalshi | 4-6c | 16 | 14 | 88% | 80c | $+22.34 |
| kalshi | 6-8c | 12 | 11 | 92% | 69c | $+46.33 |
| kalshi | 8-10c | 12 | 11 | 92% | 77c | $+28.27 |
| kalshi | 10-15c | 11 | 10 | 91% | 69c | $+44.17 |
| kalshi | 15c+ | 11 | 9 | 82% | 53c | $+63.21 |
| polymarket | below fair (no discount) | 56 | 48 | 86% | 84c | $+11.33 |
| polymarket | 0-2c | 27 | 25 | 93% | 89c | $+15.17 |
| polymarket | 2-4c | 10 | 8 | 80% | 83c | $-3.17 |
| polymarket | 4-6c | 3 | 1 | 33% | 88c | $-23.15 |
| polymarket | 6-8c | 1 | 1 | 100% | 88c | $+1.51 |
| polymarket | 8-10c | 0 | 0 | - | - | $+0.00 |
| polymarket | 10-15c | 0 | 0 | - | - | $+0.00 |
| polymarket | 15c+ | 0 | 0 | - | - | $+0.00 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 0, hit the target: 0, busted: 0

- Today on kalshi: $58.21 after 5 trades (HIT); started with $10.00, you'd have added $0.00 so far
- Today on polymarket: $10.00 after 0 trades (active); started with $10.00, you'd have added $0.00 so far
