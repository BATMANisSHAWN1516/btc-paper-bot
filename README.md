# BTC 15-minute paper-trading bot

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 11 | 10 | 91% | 64¢ (fair said 81¢) | $+47.84 | $447.84 |
| polymarket | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |
| kalshi-6pct | 11 | 10 | 91% | 64¢ (fair said 81¢) | $+100.94 | $500.94 |
| polymarket-6pct | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| kalshi | 0c | 28 | 27 | 1 | $+74.23 |
| kalshi | 1c | 26 | 25 | 1 | $+71.11 |
| kalshi | 2c | 20 | 19 | 1 | $+66.52 |
| kalshi | 3c | 19 | 17 | 2 | $+49.45 |
| kalshi | 4c | 18 | 16 | 2 | $+45.51 |
| kalshi | 5c | 15 | 13 | 2 | $+36.13 |
| kalshi | 6c | 12 | 10 | 2 | $+31.35 |
| kalshi | 7c | 12 | 10 | 2 | $+30.28 |
| kalshi | 8c | 12 | 10 | 2 | $+33.48 |
| kalshi | 9c | 10 | 8 | 2 | $+29.16 |
| kalshi | 10c | 10 | 8 | 2 | $+27.07 |
| polymarket | 0c | 17 | 16 | 1 | $+10.14 |
| polymarket | 1c | 6 | 5 | 1 | $-2.10 |
| polymarket | 2c | 4 | 3 | 1 | $-3.60 |
| polymarket | 3c | 2 | 1 | 1 | $-10.17 |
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
| kalshi | below fair (no discount) | 35 | 30 | 86% | 84c | $+2.28 |
| kalshi | 0-2c | 24 | 23 | 96% | 86c | $+31.48 |
| kalshi | 2-4c | 14 | 13 | 93% | 82c | $+24.13 |
| kalshi | 4-6c | 12 | 11 | 92% | 80c | $+23.69 |
| kalshi | 6-8c | 7 | 6 | 86% | 71c | $+18.68 |
| kalshi | 8-10c | 6 | 5 | 83% | 76c | $+6.80 |
| kalshi | 10-15c | 7 | 7 | 100% | 68c | $+41.28 |
| kalshi | 15c+ | 6 | 4 | 67% | 52c | $+3.87 |
| polymarket | below fair (no discount) | 38 | 34 | 89% | 84c | $+26.55 |
| polymarket | 0-2c | 17 | 16 | 94% | 91c | $+9.03 |
| polymarket | 2-4c | 4 | 3 | 75% | 83c | $-4.51 |
| polymarket | 4-6c | 2 | 1 | 50% | 93c | $-11.26 |
| polymarket | 6-8c | 1 | 1 | 100% | 88c | $+1.51 |
| polymarket | 8-10c | 0 | 0 | - | - | $+0.00 |
| polymarket | 10-15c | 0 | 0 | - | - | $+0.00 |
| polymarket | 15c+ | 0 | 0 | - | - | $+0.00 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 0, hit the target: 0, busted: 0

- Today on kalshi: $58.21 after 5 trades (HIT); started with $10.00, you'd have added $0.00 so far
- Today on polymarket: $10.00 after 0 trades (active); started with $10.00, you'd have added $0.00 so far
