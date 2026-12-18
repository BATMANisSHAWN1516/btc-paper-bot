# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 16 | 14 | 88% | 65¢ (fair said 77¢) | $+89.54 | $589.54 |
| polymarket | 18 | 17 | 94% | 66¢ (fair said 77¢) | $+125.40 | $625.40 |
| kalshi-6pct | 16 | 14 | 88% | 65¢ (fair said 77¢) | $+190.96 | $690.96 |
| kalshi-calib | 10 | 6 | 60% | 65¢ (fair said 73¢) | $-17.09 | $482.91 |
| kalshi-careful | 8 | 7 | 88% | 68¢ (fair said 79¢) | $+31.68 | $531.68 |
| kalshi-double | 16 | 14 | 88% | 65¢ (fair said 77¢) | $+77.03 | $577.03 |
| kalshi-mix | 13 | 9 | 69% | 69¢ (fair said 77¢) | $-8.37 | $491.63 |
| kalshi-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-safe | 10 | 9 | 90% | 68¢ (fair said 80¢) | $+45.72 | $545.72 |
| polymarket-6pct | 18 | 17 | 94% | 66¢ (fair said 77¢) | $+282.57 | $782.57 |
| polymarket-calib | 12 | 6 | 50% | 66¢ (fair said 73¢) | $-54.28 | $445.72 |
| polymarket-careful | 10 | 9 | 90% | 68¢ (fair said 78¢) | $+48.33 | $548.33 |
| polymarket-double | 18 | 17 | 94% | 66¢ (fair said 77¢) | $+121.29 | $621.29 |
| polymarket-mix | 10 | 9 | 90% | 68¢ (fair said 77¢) | $+43.43 | $543.43 |
| polymarket-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-safe | 13 | 12 | 92% | 67¢ (fair said 78¢) | $+72.42 | $572.42 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-18T21:15 | kalshi | down | 3.45 | 82¢ | 91¢ | WIN | $+3.56 |
| 12-18T20:00 | polymarket | up | 2.51 | 57¢ | 70¢ | WIN | $+13.18 |
| 12-18T20:00 | kalshi | up | 2.52 | 55¢ | 69¢ | WIN | $+13.41 |
| 12-18T13:30 | polymarket | down | 5.2 | 63¢ | 72¢ | WIN | $+9.90 |
| 12-18T13:15 | polymarket | down | 5.6 | 69¢ | 77¢ | WIN | $+7.37 |
| 12-18T13:15 | kalshi | down | 5.61 | 67¢ | 76¢ | WIN | $+7.86 |
| 12-18T07:45 | polymarket | up | 5.62 | 60¢ | 70¢ | LOSS | $-18.51 |
| 12-18T07:45 | kalshi | up | 5.63 | 61¢ | 70¢ | LOSS | $-17.55 |
| 12-17T14:45 | polymarket | up | 5.88 | 70¢ | 83¢ | WIN | $+7.13 |
| 12-17T14:45 | kalshi | up | 5.88 | 70¢ | 85¢ | WIN | $+6.84 |
| 12-17T12:45 | polymarket | down | 3.87 | 68¢ | 76¢ | WIN | $+7.92 |
| 12-17T12:45 | kalshi | down | 3.87 | 67¢ | 77¢ | WIN | $+7.86 |
| 12-17T07:15 | polymarket | up | 3.68 | 67¢ | 75¢ | WIN | $+8.17 |
| 12-17T07:15 | kalshi | up | 3.69 | 67¢ | 76¢ | WIN | $+7.86 |
| 12-16T22:45 | kalshi | up | 2.04 | 52¢ | 71¢ | WIN | $+14.33 |
| 12-16T20:45 | polymarket | down | 4.4 | 63¢ | 71¢ | WIN | $+9.54 |
| 12-16T14:45 | polymarket | up | 5.76 | 81¢ | 89¢ | WIN | $+3.76 |
| 12-16T14:45 | kalshi | up | 5.66 | 80¢ | 88¢ | WIN | $+3.77 |
| 12-15T16:00 | polymarket | up | 4.95 | 50¢ | 72¢ | WIN | $+15.92 |
| 12-15T15:45 | polymarket | up | 5.91 | 51¢ | 68¢ | WIN | $+15.12 |
| 12-15T06:45 | polymarket | down | 4.15 | 86¢ | 96¢ | WIN | $+2.36 |
| 12-15T05:15 | kalshi | up | 5.4 | 38¢ | 57¢ | WIN | $+24.14 |
| 12-15T00:45 | polymarket | up | 2.27 | 66¢ | 78¢ | WIN | $+7.78 |
| 12-15T00:45 | kalshi | up | 2.42 | 65¢ | 77¢ | WIN | $+7.68 |
| 12-15T00:30 | polymarket | down | 2.28 | 76¢ | 86¢ | WIN | $+4.54 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 237 | 201 | 36 | $-42.44 |
| kalshi | 1c | 126 | 98 | 28 | $-57.32 |
| kalshi | 2c | 83 | 60 | 23 | $-72.76 |
| kalshi | 3c | 56 | 39 | 17 | $-54.21 |
| kalshi | 4c | 38 | 29 | 9 | $+11.71 |
| kalshi | 5c | 29 | 23 | 6 | $+32.50 |
| kalshi | 6c | 17 | 13 | 4 | $+24.83 |
| kalshi | 7c | 13 | 10 | 3 | $+21.64 |
| kalshi | 8c | 12 | 9 | 3 | $+22.99 |
| kalshi | 9c | 10 | 8 | 2 | $+31.22 |
| kalshi | 10c | 7 | 6 | 1 | $+33.61 |
| polymarket | 0c | 268 | 230 | 38 | $+73.95 |
| polymarket | 1c | 158 | 126 | 32 | $+34.59 |
| polymarket | 2c | 114 | 86 | 28 | $+0.44 |
| polymarket | 3c | 82 | 62 | 20 | $+38.27 |
| polymarket | 4c | 60 | 44 | 16 | $+25.80 |
| polymarket | 5c | 44 | 32 | 12 | $+32.20 |
| polymarket | 6c | 35 | 28 | 7 | $+91.48 |
| polymarket | 7c | 32 | 28 | 4 | $+129.66 |
| polymarket | 8c | 30 | 26 | 4 | $+124.62 |
| polymarket | 9c | 24 | 20 | 4 | $+91.34 |
| polymarket | 10c | 23 | 19 | 4 | $+89.37 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 401 | 324 | 81% | 83c | $-173.83 |
| kalshi | 0-2c | 220 | 192 | 87% | 88c | $-24.71 |
| kalshi | 2-4c | 71 | 52 | 73% | 79c | $-78.33 |
| kalshi | 4-6c | 30 | 22 | 73% | 78c | $-27.93 |
| kalshi | 6-8c | 11 | 9 | 82% | 73c | $+14.34 |
| kalshi | 8-10c | 7 | 5 | 71% | 69c | $-0.83 |
| kalshi | 10-15c | 5 | 4 | 80% | 67c | $+11.06 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 494 | 403 | 82% | 83c | $-170.94 |
| polymarket | 0-2c | 235 | 208 | 89% | 87c | $+37.86 |
| polymarket | 2-4c | 88 | 69 | 78% | 78c | $-19.51 |
| polymarket | 4-6c | 44 | 33 | 75% | 76c | $-12.36 |
| polymarket | 6-8c | 19 | 15 | 79% | 74c | $+17.55 |
| polymarket | 8-10c | 11 | 11 | 100% | 71c | $+53.11 |
| polymarket | 10-15c | 16 | 13 | 81% | 67c | $+34.93 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 16 | 14 | 2 | 0 | $+89.54 |
| kalshi | Sell if it doubles | 16 | 14 | 2 | 14 | $+77.03 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 10 | 9 | 1 | 0 | $+45.72 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 8 | 7 | 1 | 0 | $+31.68 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 13 | 9 | 4 | 0 | $-8.37 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 10 | 6 | 4 | 0 | $-17.09 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Hold to the end | 18 | 17 | 1 | 0 | $+125.40 |
| polymarket | Sell if it doubles | 18 | 17 | 1 | 15 | $+121.29 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 13 | 12 | 1 | 0 | $+72.42 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 10 | 9 | 1 | 0 | $+48.33 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 10 | 9 | 1 | 0 | $+43.43 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 12 | 6 | 6 | 0 | $-54.28 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 14 | 9 | 64% |
| polymarket | 18 | 10 | 56% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 10, hit the target: 2, busted: 0

- Today on kalshi: $0.25 after 1 trades (active); started with $36.60, you'd have added $9.77 so far
- Today on polymarket: $0.09 after 1 trades (active); started with $28.47, you'd have added $19.55 so far
