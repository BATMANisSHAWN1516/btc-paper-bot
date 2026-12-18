# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 13 | 11 | 85% | 65¢ (fair said 77¢) | $+64.71 | $564.71 |
| polymarket | 15 | 14 | 93% | 67¢ (fair said 78¢) | $+94.95 | $594.95 |
| kalshi-6pct | 13 | 11 | 85% | 65¢ (fair said 77¢) | $+134.33 | $634.33 |
| kalshi-calib | 4 | 2 | 50% | 64¢ (fair said 74¢) | $-17.57 | $482.43 |
| kalshi-careful | 6 | 5 | 83% | 66¢ (fair said 78¢) | $+21.23 | $521.23 |
| kalshi-double | 13 | 11 | 85% | 65¢ (fair said 77¢) | $+53.68 | $553.68 |
| kalshi-mix | 8 | 5 | 62% | 72¢ (fair said 79¢) | $-22.82 | $477.18 |
| kalshi-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-safe | 8 | 7 | 88% | 66¢ (fair said 78¢) | $+35.27 | $535.27 |
| polymarket-6pct | 15 | 14 | 93% | 67¢ (fair said 78¢) | $+208.06 | $708.06 |
| polymarket-calib | 6 | 3 | 50% | 65¢ (fair said 73¢) | $-27.82 | $472.18 |
| polymarket-careful | 8 | 7 | 88% | 68¢ (fair said 79¢) | $+32.71 | $532.71 |
| polymarket-double | 15 | 14 | 93% | 67¢ (fair said 78¢) | $+91.91 | $591.91 |
| polymarket-mix | 6 | 5 | 83% | 68¢ (fair said 77¢) | $+15.36 | $515.36 |
| polymarket-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-safe | 10 | 9 | 90% | 69¢ (fair said 80¢) | $+44.51 | $544.51 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-15T00:30 | kalshi | down | 2.29 | 69¢ | 84¢ | WIN | $+6.19 |
| 12-14T21:00 | polymarket | down | 4.75 | 73¢ | 84¢ | WIN | $+5.38 |
| 12-14T21:00 | kalshi | down | 4.75 | 74¢ | 82¢ | WIN | $+4.93 |
| 12-14T20:30 | polymarket | down | 4.63 | 60¢ | 68¢ | WIN | $+9.57 |
| 12-14T18:15 | polymarket | down | 3.46 | 60¢ | 72¢ | WIN | $+9.57 |
| 12-14T18:15 | kalshi | down | 2.52 | 66¢ | 75¢ | WIN | $+7.13 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 214 | 181 | 33 | $-62.54 |
| kalshi | 1c | 113 | 88 | 25 | $-65.04 |
| kalshi | 2c | 73 | 53 | 20 | $-69.11 |
| kalshi | 3c | 49 | 35 | 14 | $-33.82 |
| kalshi | 4c | 33 | 25 | 8 | $+7.81 |
| kalshi | 5c | 25 | 20 | 5 | $+29.40 |
| kalshi | 6c | 16 | 12 | 4 | $+17.17 |
| kalshi | 7c | 12 | 9 | 3 | $+16.30 |
| kalshi | 8c | 11 | 8 | 3 | $+17.65 |
| kalshi | 9c | 9 | 7 | 2 | $+25.88 |
| kalshi | 10c | 6 | 5 | 1 | $+27.60 |
| polymarket | 0c | 248 | 213 | 35 | $+69.99 |
| polymarket | 1c | 145 | 116 | 29 | $+41.96 |
| polymarket | 2c | 106 | 81 | 25 | $+17.79 |
| polymarket | 3c | 74 | 57 | 17 | $+55.45 |
| polymarket | 4c | 53 | 40 | 13 | $+44.24 |
| polymarket | 5c | 39 | 29 | 10 | $+43.53 |
| polymarket | 6c | 32 | 25 | 7 | $+72.00 |
| polymarket | 7c | 29 | 25 | 4 | $+110.18 |
| polymarket | 8c | 27 | 23 | 4 | $+104.26 |
| polymarket | 9c | 22 | 18 | 4 | $+77.36 |
| polymarket | 10c | 21 | 17 | 4 | $+75.39 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 356 | 285 | 80% | 83c | $-190.71 |
| kalshi | 0-2c | 199 | 172 | 86% | 88c | $-59.26 |
| kalshi | 2-4c | 62 | 45 | 73% | 79c | $-82.52 |
| kalshi | 4-6c | 25 | 18 | 72% | 79c | $-29.18 |
| kalshi | 6-8c | 10 | 8 | 80% | 74c | $+6.68 |
| kalshi | 8-10c | 6 | 4 | 67% | 69c | $-6.17 |
| kalshi | 10-15c | 4 | 3 | 75% | 67c | $+5.05 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 446 | 362 | 81% | 83c | $-175.86 |
| polymarket | 0-2c | 216 | 190 | 88% | 87c | $+16.81 |
| polymarket | 2-4c | 83 | 64 | 77% | 78c | $-39.93 |
| polymarket | 4-6c | 37 | 29 | 78% | 77c | $+9.67 |
| polymarket | 6-8c | 17 | 13 | 76% | 74c | $+8.46 |
| polymarket | 8-10c | 9 | 9 | 100% | 72c | $+41.39 |
| polymarket | 10-15c | 14 | 11 | 79% | 67c | $+20.95 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 13 | 11 | 2 | 0 | $+64.71 |
| kalshi | Sell if it doubles | 13 | 11 | 2 | 11 | $+53.68 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 8 | 7 | 1 | 0 | $+35.27 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 6 | 5 | 1 | 0 | $+21.23 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 8 | 5 | 3 | 0 | $-22.82 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 4 | 2 | 2 | 0 | $-17.57 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Hold to the end | 15 | 14 | 1 | 0 | $+94.95 |
| polymarket | Sell if it doubles | 15 | 14 | 1 | 12 | $+91.91 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 10 | 9 | 1 | 0 | $+44.51 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 8 | 7 | 1 | 0 | $+32.71 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 6 | 5 | 1 | 0 | $+15.36 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 6 | 3 | 3 | 0 | $-27.82 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 5 | 4 | 80% |
| polymarket | 7 | 5 | 71% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 10, hit the target: 2, busted: 0

- Today on kalshi: $0.25 after 1 trades (active); started with $36.60, you'd have added $9.77 so far
- Today on polymarket: $0.09 after 1 trades (active); started with $28.47, you'd have added $19.55 so far
