# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 12 | 11 | 92% | 65¢ (fair said 77¢) | $+82.26 | $582.26 |
| polymarket | 14 | 14 | 100% | 67¢ (fair said 79¢) | $+113.46 | $613.46 |
| kalshi-6pct | 12 | 11 | 92% | 65¢ (fair said 77¢) | $+175.69 | $675.69 |
| kalshi-calib | 3 | 2 | 67% | 66¢ (fair said 75¢) | $-2.53 | $497.47 |
| kalshi-careful | 5 | 5 | 100% | 67¢ (fair said 79¢) | $+37.53 | $537.53 |
| kalshi-double | 12 | 11 | 92% | 65¢ (fair said 77¢) | $+71.23 | $571.23 |
| kalshi-mix | 7 | 5 | 71% | 73¢ (fair said 80¢) | $-7.78 | $492.22 |
| kalshi-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-safe | 7 | 7 | 100% | 67¢ (fair said 80¢) | $+52.19 | $552.19 |
| polymarket-6pct | 14 | 14 | 100% | 67¢ (fair said 79¢) | $+254.33 | $754.33 |
| polymarket-calib | 5 | 3 | 60% | 67¢ (fair said 73¢) | $-13.01 | $486.99 |
| polymarket-careful | 7 | 7 | 100% | 69¢ (fair said 81¢) | $+49.37 | $549.37 |
| polymarket-double | 14 | 14 | 100% | 67¢ (fair said 79¢) | $+110.42 | $610.42 |
| polymarket-mix | 5 | 5 | 100% | 70¢ (fair said 79¢) | $+31.40 | $531.40 |
| polymarket-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-safe | 9 | 9 | 100% | 70¢ (fair said 81¢) | $+61.79 | $561.79 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-14T15:00 | polymarket | down | 3.82 | 68¢ | 80¢ | WIN | $+6.70 |
| 12-14T15:00 | kalshi | down | 3.83 | 68¢ | 79¢ | WIN | $+6.40 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 211 | 180 | 31 | $-39.14 |
| kalshi | 1c | 111 | 88 | 23 | $-41.53 |
| kalshi | 2c | 71 | 53 | 18 | $-45.29 |
| kalshi | 3c | 47 | 35 | 12 | $-10.00 |
| kalshi | 4c | 32 | 25 | 7 | $+19.72 |
| kalshi | 5c | 24 | 20 | 4 | $+41.31 |
| kalshi | 6c | 15 | 12 | 3 | $+29.08 |
| kalshi | 7c | 11 | 9 | 2 | $+28.21 |
| kalshi | 8c | 10 | 8 | 2 | $+29.56 |
| kalshi | 9c | 8 | 7 | 1 | $+37.79 |
| kalshi | 10c | 6 | 5 | 1 | $+27.60 |
| polymarket | 0c | 245 | 212 | 33 | $+94.13 |
| polymarket | 1c | 143 | 116 | 27 | $+66.59 |
| polymarket | 2c | 104 | 81 | 23 | $+42.42 |
| polymarket | 3c | 73 | 57 | 16 | $+67.79 |
| polymarket | 4c | 52 | 40 | 12 | $+56.58 |
| polymarket | 5c | 38 | 29 | 9 | $+55.87 |
| polymarket | 6c | 31 | 25 | 6 | $+84.34 |
| polymarket | 7c | 28 | 25 | 3 | $+122.52 |
| polymarket | 8c | 26 | 23 | 3 | $+116.60 |
| polymarket | 9c | 21 | 18 | 3 | $+89.70 |
| polymarket | 10c | 20 | 17 | 3 | $+87.73 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 352 | 283 | 80% | 83c | $-175.24 |
| kalshi | 0-2c | 197 | 171 | 87% | 88c | $-47.77 |
| kalshi | 2-4c | 61 | 45 | 74% | 80c | $-70.61 |
| kalshi | 4-6c | 25 | 18 | 72% | 79c | $-29.18 |
| kalshi | 6-8c | 10 | 8 | 80% | 74c | $+6.68 |
| kalshi | 8-10c | 5 | 4 | 80% | 70c | $+5.74 |
| kalshi | 10-15c | 4 | 3 | 75% | 67c | $+5.05 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 441 | 359 | 81% | 83c | $-166.48 |
| polymarket | 0-2c | 214 | 189 | 88% | 87c | $+28.61 |
| polymarket | 2-4c | 82 | 64 | 78% | 79c | $-27.64 |
| polymarket | 4-6c | 37 | 29 | 78% | 77c | $+9.67 |
| polymarket | 6-8c | 17 | 13 | 76% | 74c | $+8.46 |
| polymarket | 8-10c | 9 | 9 | 100% | 72c | $+41.39 |
| polymarket | 10-15c | 13 | 11 | 85% | 68c | $+33.29 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 12 | 11 | 1 | 0 | $+82.26 |
| kalshi | Sell if it doubles | 12 | 11 | 1 | 11 | $+71.23 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 7 | 7 | 0 | 0 | $+52.19 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 5 | 5 | 0 | 0 | $+37.53 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 7 | 5 | 2 | 0 | $-7.78 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 3 | 2 | 1 | 0 | $-2.53 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Hold to the end | 14 | 14 | 0 | 0 | $+113.46 |
| polymarket | Sell if it doubles | 14 | 14 | 0 | 12 | $+110.42 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 9 | 9 | 0 | 0 | $+61.79 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 7 | 7 | 0 | 0 | $+49.37 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 5 | 5 | 0 | 0 | $+31.40 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 5 | 3 | 2 | 0 | $-13.01 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 4 | 3 | 75% |
| polymarket | 6 | 4 | 67% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 10, hit the target: 2, busted: 0

- Today on kalshi: $36.60 after 0 trades (active); started with $36.60, you'd have added $9.77 so far
- Today on polymarket: $28.47 after 0 trades (active); started with $28.47, you'd have added $19.55 so far
