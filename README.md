# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 34 | 29 | 85% | 68¢ (fair said 81¢) | $+97.55 | $497.55 |
| polymarket | 9 | 6 | 67% | 65¢ (fair said 79¢) | $-3.64 | $396.36 |
| kalshi-6pct | 34 | 29 | 85% | 68¢ (fair said 81¢) | $+216.39 | $616.39 |
| kalshi-double | 2 | 1 | 50% | 76¢ (fair said 89¢) | $-10.00 | $390.00 |
| polymarket-6pct | 9 | 6 | 67% | 65¢ (fair said 79¢) | $-10.37 | $389.63 |
| polymarket-double | 6 | 3 | 50% | 64¢ (fair said 79¢) | $-20.38 | $379.62 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-14T10:30 | polymarket | up | 3.64 | 69¢ | 81¢ | LOSS | $-11.99 |
| 12-14T10:30 | kalshi | up | 3.64 | 70¢ | 83¢ | LOSS | $-15.01 |
| 12-14T08:00 | polymarket | up | 4.47 | 51¢ | 65¢ | LOSS | $-12.66 |
| 12-14T07:00 | polymarket | up | 5.27 | 51¢ | 70¢ | LOSS | $-12.66 |
| 12-14T06:45 | polymarket | up | 5.23 | 50¢ | 74¢ | WIN | $+12.06 |
| 12-14T06:15 | polymarket | up | 5.53 | 81¢ | 90¢ | WIN | $+2.68 |
| 12-14T06:00 | polymarket | up | 3.33 | 85¢ | 94¢ | WIN | $+1.97 |
| 12-14T05:45 | polymarket | up | 4.94 | 70¢ | 79¢ | WIN | $+4.85 |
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

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 95 | 83 | 12 | $+88.77 |
| kalshi | 1c | 84 | 73 | 11 | $+105.50 |
| kalshi | 2c | 64 | 54 | 10 | $+106.84 |
| kalshi | 3c | 59 | 50 | 9 | $+118.30 |
| kalshi | 4c | 54 | 47 | 7 | $+163.50 |
| kalshi | 5c | 46 | 40 | 6 | $+154.26 |
| kalshi | 6c | 40 | 34 | 6 | $+143.71 |
| kalshi | 7c | 38 | 32 | 6 | $+134.56 |
| kalshi | 8c | 35 | 29 | 6 | $+125.25 |
| kalshi | 9c | 31 | 25 | 6 | $+112.12 |
| kalshi | 10c | 28 | 22 | 6 | $+100.20 |
| polymarket | 0c | 65 | 57 | 8 | $+49.33 |
| polymarket | 1c | 40 | 33 | 7 | $+36.32 |
| polymarket | 2c | 31 | 24 | 7 | $+19.61 |
| polymarket | 3c | 23 | 17 | 6 | $+20.16 |
| polymarket | 4c | 19 | 14 | 5 | $+23.51 |
| polymarket | 5c | 17 | 13 | 4 | $+33.18 |
| polymarket | 6c | 14 | 11 | 3 | $+41.54 |
| polymarket | 7c | 14 | 11 | 3 | $+41.54 |
| polymarket | 8c | 13 | 10 | 3 | $+39.40 |
| polymarket | 9c | 12 | 9 | 3 | $+34.55 |
| polymarket | 10c | 11 | 8 | 3 | $+32.58 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 95 | 79 | 83% | 84c | $-32.78 |
| kalshi | 0-2c | 80 | 71 | 89% | 87c | $+4.52 |
| kalshi | 2-4c | 49 | 40 | 82% | 82c | $-9.36 |
| kalshi | 4-6c | 35 | 30 | 86% | 79c | $+36.39 |
| kalshi | 6-8c | 25 | 22 | 88% | 74c | $+56.04 |
| kalshi | 8-10c | 18 | 17 | 94% | 76c | $+51.62 |
| kalshi | 10-15c | 18 | 15 | 83% | 70c | $+39.41 |
| kalshi | 15c+ | 15 | 12 | 80% | 51c | $+93.54 |
| polymarket | below fair (no discount) | 99 | 84 | 85% | 84c | $+5.68 |
| polymarket | 0-2c | 54 | 49 | 91% | 89c | $+14.66 |
| polymarket | 2-4c | 22 | 17 | 77% | 82c | $-20.70 |
| polymarket | 4-6c | 11 | 8 | 73% | 82c | $-17.31 |
| polymarket | 6-8c | 4 | 3 | 75% | 79c | $-2.34 |
| polymarket | 8-10c | 4 | 4 | 100% | 76c | $+14.33 |
| polymarket | 10-15c | 5 | 3 | 60% | 67c | $-10.29 |
| polymarket | 15c+ | 9 | 8 | 89% | 54c | $+67.80 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 2 | 1 | 1 | 0 | $-12.13 |
| kalshi | Sell if it doubles | 2 | 1 | 1 | 1 | $-10.00 |
| polymarket | Hold to the end | 6 | 3 | 3 | 0 | $-20.60 |
| polymarket | Sell if it doubles | 6 | 3 | 3 | 1 | $-20.38 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 2, hit the target: 1, busted: 0

- Today on kalshi: $4.06 after 3 trades (active); started with $20.51, you'd have added $0.00 so far
- Today on polymarket: $1.94 after 5 trades (active); started with $10.00, you'd have added $4.07 so far
