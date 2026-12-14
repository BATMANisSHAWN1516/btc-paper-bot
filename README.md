# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 32 | 28 | 88% | 67¢ (fair said 80¢) | $+109.68 | $509.68 |
| polymarket | 2 | 2 | 100% | 66¢ (fair said 77¢) | $+12.11 | $412.11 |
| kalshi-6pct | 32 | 28 | 88% | 67¢ (fair said 80¢) | $+249.06 | $649.06 |
| polymarket-6pct | 2 | 2 | 100% | 66¢ (fair said 77¢) | $+24.88 | $424.88 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-13T14:00 | kalshi | down | 5.73 | 63¢ | 74¢ | WIN | $+7.07 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 79 | 70 | 9 | $+103.21 |
| kalshi | 1c | 73 | 65 | 8 | $+130.24 |
| kalshi | 2c | 58 | 50 | 8 | $+124.28 |
| kalshi | 3c | 54 | 47 | 7 | $+136.07 |
| kalshi | 4c | 50 | 45 | 5 | $+182.61 |
| kalshi | 5c | 43 | 38 | 5 | $+162.72 |
| kalshi | 6c | 38 | 33 | 5 | $+154.16 |
| kalshi | 7c | 37 | 32 | 5 | $+146.19 |
| kalshi | 8c | 34 | 29 | 5 | $+137.40 |
| kalshi | 9c | 30 | 25 | 5 | $+124.27 |
| kalshi | 10c | 27 | 22 | 5 | $+112.35 |
| polymarket | 0c | 50 | 45 | 5 | $+18.41 |
| polymarket | 1c | 26 | 22 | 4 | $+5.16 |
| polymarket | 2c | 19 | 15 | 4 | $-9.14 |
| polymarket | 3c | 12 | 8 | 4 | $-22.40 |
| polymarket | 4c | 8 | 5 | 3 | $-19.59 |
| polymarket | 5c | 6 | 4 | 2 | $-8.90 |
| polymarket | 6c | 4 | 3 | 1 | $+0.70 |
| polymarket | 7c | 4 | 3 | 1 | $+0.70 |
| polymarket | 8c | 3 | 2 | 1 | $-0.81 |
| polymarket | 9c | 2 | 2 | 0 | $+11.34 |
| polymarket | 10c | 2 | 2 | 0 | $+11.34 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 78 | 66 | 85% | 84c | $-4.73 |
| kalshi | 0-2c | 64 | 58 | 91% | 88c | $+19.60 |
| kalshi | 2-4c | 43 | 36 | 84% | 82c | $+8.85 |
| kalshi | 4-6c | 32 | 29 | 91% | 80c | $+56.84 |
| kalshi | 6-8c | 23 | 21 | 91% | 73c | $+66.49 |
| kalshi | 8-10c | 18 | 17 | 94% | 76c | $+51.62 |
| kalshi | 10-15c | 17 | 15 | 88% | 70c | $+51.56 |
| kalshi | 15c+ | 15 | 12 | 80% | 51c | $+93.54 |
| polymarket | below fair (no discount) | 87 | 74 | 85% | 84c | $+8.73 |
| polymarket | 0-2c | 46 | 42 | 91% | 89c | $+14.09 |
| polymarket | 2-4c | 17 | 13 | 76% | 81c | $-16.43 |
| polymarket | 4-6c | 6 | 3 | 50% | 85c | $-31.67 |
| polymarket | 6-8c | 2 | 2 | 100% | 78c | $+6.52 |
| polymarket | 8-10c | 2 | 1 | 50% | 70c | $-7.14 |
| polymarket | 10-15c | 2 | 2 | 100% | 66c | $+11.34 |
| polymarket | 15c+ | 1 | 1 | 100% | 50c | $+11.57 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 2, hit the target: 1, busted: 0

- Today on kalshi: $8.75 after 1 trades (active); started with $20.51, you'd have added $0.00 so far
- Today on polymarket: $5.04 after 1 trades (active); started with $10.00, you'd have added $4.07 so far
