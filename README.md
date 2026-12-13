# BTC 15-minute paper-trading bot

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 13 | 12 | 92% | 64¢ (fair said 81¢) | $+60.93 | $460.93 |
| polymarket | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |
| kalshi-6pct | 13 | 12 | 92% | 64¢ (fair said 81¢) | $+131.07 | $531.07 |
| polymarket-6pct | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| kalshi | 0c | 30 | 29 | 1 | $+84.10 |
| kalshi | 1c | 28 | 27 | 1 | $+80.98 |
| kalshi | 2c | 22 | 21 | 1 | $+76.39 |
| kalshi | 3c | 21 | 19 | 2 | $+59.32 |
| kalshi | 4c | 20 | 18 | 2 | $+55.38 |
| kalshi | 5c | 17 | 15 | 2 | $+46.00 |
| kalshi | 6c | 14 | 12 | 2 | $+41.22 |
| kalshi | 7c | 14 | 12 | 2 | $+35.22 |
| kalshi | 8c | 14 | 12 | 2 | $+38.42 |
| kalshi | 9c | 12 | 10 | 2 | $+34.10 |
| kalshi | 10c | 12 | 10 | 2 | $+34.38 |
| polymarket | 0c | 19 | 18 | 1 | $+17.73 |
| polymarket | 1c | 8 | 7 | 1 | $+4.75 |
| polymarket | 2c | 6 | 5 | 1 | $+3.25 |
| polymarket | 3c | 3 | 2 | 1 | $-3.99 |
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
| kalshi | below fair (no discount) | 37 | 32 | 86% | 84c | $+7.74 |
| kalshi | 0-2c | 26 | 25 | 96% | 86c | $+36.97 |
| kalshi | 2-4c | 16 | 15 | 94% | 81c | $+34.14 |
| kalshi | 4-6c | 13 | 12 | 92% | 80c | $+28.09 |
| kalshi | 6-8c | 9 | 8 | 89% | 70c | $+30.92 |
| kalshi | 8-10c | 8 | 7 | 88% | 78c | $+11.74 |
| kalshi | 10-15c | 8 | 8 | 100% | 70c | $+43.25 |
| kalshi | 15c+ | 7 | 5 | 71% | 54c | $+9.21 |
| polymarket | below fair (no discount) | 40 | 36 | 90% | 84c | $+33.44 |
| polymarket | 0-2c | 19 | 18 | 95% | 89c | $+16.62 |
| polymarket | 2-4c | 6 | 5 | 83% | 82c | $+2.34 |
| polymarket | 4-6c | 2 | 1 | 50% | 93c | $-11.26 |
| polymarket | 6-8c | 1 | 1 | 100% | 88c | $+1.51 |
| polymarket | 8-10c | 0 | 0 | - | - | $+0.00 |
| polymarket | 10-15c | 0 | 0 | - | - | $+0.00 |
| polymarket | 15c+ | 0 | 0 | - | - | $+0.00 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 0, hit the target: 0, busted: 0

- Today on kalshi: $58.21 after 5 trades (HIT); started with $10.00, you'd have added $0.00 so far
- Today on polymarket: $10.00 after 0 trades (active); started with $10.00, you'd have added $0.00 so far
