# BTC 15-minute paper-trading bot

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 26 | 23 | 88% | 67¢ (fair said 81¢) | $+95.52 | $495.52 |
| polymarket | 1 | 1 | 100% | 72¢ (fair said 84¢) | $+4.25 | $404.25 |
| kalshi-6pct | 26 | 23 | 88% | 67¢ (fair said 81¢) | $+212.93 | $612.93 |
| polymarket-6pct | 1 | 1 | 100% | 72¢ (fair said 84¢) | $+8.77 | $408.77 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-13T06:30 | kalshi | up | 4.8 | 66¢ | 78¢ | WIN | $+5.83 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 62 | 55 | 7 | $+92.41 |
| kalshi | 1c | 57 | 51 | 6 | $+119.52 |
| kalshi | 2c | 45 | 39 | 6 | $+112.20 |
| kalshi | 3c | 43 | 37 | 6 | $+112.75 |
| kalshi | 4c | 39 | 35 | 4 | $+159.29 |
| kalshi | 5c | 34 | 30 | 4 | $+145.31 |
| kalshi | 6c | 31 | 27 | 4 | $+140.53 |
| kalshi | 7c | 31 | 27 | 4 | $+134.53 |
| kalshi | 8c | 28 | 24 | 4 | $+125.74 |
| kalshi | 9c | 24 | 20 | 4 | $+112.61 |
| kalshi | 10c | 23 | 19 | 4 | $+111.72 |
| polymarket | 0c | 38 | 35 | 3 | $+34.46 |
| polymarket | 1c | 18 | 16 | 2 | $+24.22 |
| polymarket | 2c | 15 | 13 | 2 | $+16.01 |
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
| kalshi | below fair (no discount) | 62 | 51 | 82% | 84c | $-23.19 |
| kalshi | 0-2c | 49 | 44 | 90% | 87c | $+13.18 |
| kalshi | 2-4c | 32 | 26 | 81% | 81c | $-1.89 |
| kalshi | 4-6c | 22 | 19 | 86% | 79c | $+26.45 |
| kalshi | 6-8c | 19 | 17 | 89% | 71c | $+55.35 |
| kalshi | 8-10c | 15 | 14 | 93% | 77c | $+38.49 |
| kalshi | 10-15c | 13 | 12 | 92% | 70c | $+50.93 |
| kalshi | 15c+ | 14 | 11 | 79% | 51c | $+84.88 |
| polymarket | below fair (no discount) | 68 | 58 | 85% | 83c | $+16.67 |
| polymarket | 0-2c | 34 | 31 | 91% | 89c | $+14.68 |
| polymarket | 2-4c | 14 | 12 | 86% | 81c | $+10.85 |
| polymarket | 4-6c | 3 | 1 | 33% | 88c | $-23.15 |
| polymarket | 6-8c | 2 | 2 | 100% | 78c | $+6.52 |
| polymarket | 8-10c | 1 | 1 | 100% | 69c | $+5.01 |
| polymarket | 10-15c | 2 | 1 | 50% | 66c | $-7.66 |
| polymarket | 15c+ | 1 | 0 | 0% | 50c | $-12.43 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 0, hit the target: 0, busted: 0

- Today on kalshi: $58.21 after 5 trades (HIT); started with $10.00, you'd have added $0.00 so far
- Today on polymarket: $5.93 after 2 trades (active); started with $10.00, you'd have added $0.00 so far
