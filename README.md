# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 27 | 23 | 85% | 68¢ (fair said 79¢) | $+122.63 | $622.63 |
| polymarket | 25 | 22 | 88% | 69¢ (fair said 80¢) | $+115.12 | $615.12 |
| kalshi-6pct | 27 | 23 | 85% | 68¢ (fair said 79¢) | $+268.20 | $768.20 |
| kalshi-calib | 24 | 17 | 71% | 68¢ (fair said 76¢) | $+6.41 | $506.41 |
| kalshi-careful | 18 | 15 | 83% | 71¢ (fair said 82¢) | $+46.82 | $546.82 |
| kalshi-double | 27 | 23 | 85% | 68¢ (fair said 79¢) | $+108.40 | $608.40 |
| kalshi-mix | 28 | 21 | 75% | 71¢ (fair said 79¢) | $+16.18 | $516.18 |
| kalshi-real | 5 | 3 | 60% | 77¢ (fair said 87¢) | $-17.61 | $482.39 |
| kalshi-safe | 20 | 17 | 85% | 71¢ (fair said 82¢) | $+61.09 | $561.09 |
| polymarket-6pct | 25 | 22 | 88% | 69¢ (fair said 80¢) | $+254.90 | $754.90 |
| polymarket-calib | 22 | 14 | 64% | 69¢ (fair said 76¢) | $-40.54 | $459.46 |
| polymarket-careful | 17 | 14 | 82% | 71¢ (fair said 81¢) | $+39.31 | $539.31 |
| polymarket-double | 25 | 22 | 88% | 69¢ (fair said 80¢) | $+109.36 | $609.36 |
| polymarket-mix | 17 | 14 | 82% | 71¢ (fair said 81¢) | $+34.30 | $534.30 |
| polymarket-real | 2 | 2 | 100% | 86¢ (fair said 95¢) | $+4.56 | $504.56 |
| polymarket-safe | 20 | 17 | 85% | 70¢ (fair said 81¢) | $+62.94 | $562.94 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-19T22:45 | polymarket | down | 2.64 | 81¢ | 96¢ | LOSS | $-18.88 |
| 12-19T22:45 | kalshi | down | 2.64 | 86¢ | 95¢ | LOSS | $-19.11 |
| 12-19T16:15 | polymarket | down | 3.24 | 84¢ | 94¢ | WIN | $+3.29 |
| 12-19T16:15 | kalshi | down | 3.15 | 82¢ | 94¢ | WIN | $+3.90 |
| 12-19T15:45 | polymarket | up | 5.78 | 69¢ | 79¢ | WIN | $+7.96 |
| 12-19T15:45 | kalshi | up | 5.78 | 69¢ | 82¢ | WIN | $+7.96 |
| 12-19T15:30 | polymarket | up | 5.13 | 68¢ | 77¢ | WIN | $+8.22 |
| 12-19T15:30 | kalshi | up | 5.13 | 68¢ | 80¢ | WIN | $+8.22 |
| 12-19T15:15 | polymarket | up | 3.76 | 74¢ | 84¢ | WIN | $+5.91 |
| 12-19T15:15 | kalshi | up | 4.97 | 79¢ | 88¢ | WIN | $+4.56 |
| 12-19T08:15 | polymarket | up | 4.34 | 88¢ | 98¢ | WIN | $+2.25 |
| 12-19T08:15 | kalshi | up | 4.34 | 89¢ | 98¢ | WIN | $+2.06 |
| 12-19T07:45 | polymarket | up | 5.97 | 64¢ | 73¢ | LOSS | $-19.03 |
| 12-19T07:45 | kalshi | up | 5.93 | 69¢ | 80¢ | LOSS | $-19.04 |
| 12-19T07:30 | kalshi | up | 4.99 | 68¢ | 77¢ | WIN | $+8.22 |
| 12-19T06:30 | kalshi | down | 3.32 | 64¢ | 73¢ | WIN | $+9.62 |
| 12-19T01:15 | kalshi | up | 3.69 | 51¢ | 59¢ | WIN | $+16.53 |
| 12-18T21:30 | kalshi | up | 5.97 | 62¢ | 74¢ | WIN | $+10.17 |
| 12-18T21:15 | kalshi | down | 3.45 | 82¢ | 91¢ | WIN | $+3.56 |
| 12-18T20:00 | polymarket | up | 2.51 | 57¢ | 70¢ | WIN | $+13.18 |
| 12-18T20:00 | kalshi | up | 2.52 | 55¢ | 69¢ | WIN | $+13.41 |
| 12-18T13:30 | polymarket | down | 5.2 | 63¢ | 72¢ | WIN | $+9.90 |
| 12-18T13:15 | polymarket | down | 5.6 | 69¢ | 77¢ | WIN | $+7.37 |
| 12-18T13:15 | kalshi | down | 5.61 | 67¢ | 76¢ | WIN | $+7.86 |
| 12-18T07:45 | polymarket | up | 5.62 | 60¢ | 70¢ | LOSS | $-18.51 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 292 | 245 | 47 | $-47.28 |
| kalshi | 1c | 166 | 129 | 37 | $-41.94 |
| kalshi | 2c | 114 | 83 | 31 | $-57.68 |
| kalshi | 3c | 80 | 57 | 23 | $-25.84 |
| kalshi | 4c | 59 | 44 | 15 | $+33.46 |
| kalshi | 5c | 47 | 35 | 12 | $+42.61 |
| kalshi | 6c | 33 | 23 | 10 | $+26.87 |
| kalshi | 7c | 28 | 20 | 8 | $+34.30 |
| kalshi | 8c | 24 | 16 | 8 | $+27.89 |
| kalshi | 9c | 19 | 12 | 7 | $+20.51 |
| kalshi | 10c | 16 | 10 | 6 | $+22.90 |
| polymarket | 0c | 317 | 270 | 47 | $+74.34 |
| polymarket | 1c | 191 | 151 | 40 | $+38.85 |
| polymarket | 2c | 142 | 107 | 35 | $+12.30 |
| polymarket | 3c | 104 | 78 | 26 | $+57.42 |
| polymarket | 4c | 77 | 56 | 21 | $+45.00 |
| polymarket | 5c | 59 | 42 | 17 | $+47.37 |
| polymarket | 6c | 49 | 37 | 12 | $+104.62 |
| polymarket | 7c | 43 | 34 | 9 | $+123.44 |
| polymarket | 8c | 41 | 32 | 9 | $+118.39 |
| polymarket | 9c | 35 | 26 | 9 | $+85.33 |
| polymarket | 10c | 31 | 22 | 9 | $+72.23 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 489 | 396 | 81% | 83c | $-211.03 |
| kalshi | 0-2c | 267 | 233 | 87% | 87c | $-22.08 |
| kalshi | 2-4c | 91 | 69 | 76% | 79c | $-67.52 |
| kalshi | 4-6c | 42 | 32 | 76% | 77c | $-14.29 |
| kalshi | 6-8c | 19 | 15 | 79% | 75c | $+10.24 |
| kalshi | 8-10c | 13 | 9 | 69% | 70c | $-3.27 |
| kalshi | 10-15c | 9 | 7 | 78% | 68c | $+13.41 |
| kalshi | 15c+ | 9 | 5 | 56% | 41c | $+21.68 |
| polymarket | below fair (no discount) | 582 | 475 | 82% | 83c | $-195.89 |
| polymarket | 0-2c | 274 | 244 | 89% | 87c | $+60.70 |
| polymarket | 2-4c | 109 | 86 | 79% | 78c | $-18.55 |
| polymarket | 4-6c | 53 | 41 | 77% | 77c | $-4.29 |
| polymarket | 6-8c | 25 | 20 | 80% | 74c | $+27.75 |
| polymarket | 8-10c | 16 | 15 | 94% | 72c | $+54.21 |
| polymarket | 10-15c | 20 | 15 | 75% | 69c | $+18.62 |
| polymarket | 15c+ | 16 | 11 | 69% | 45c | $+77.49 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 27 | 23 | 4 | 0 | $+122.63 |
| kalshi | Sell if it doubles | 27 | 23 | 4 | 23 | $+108.40 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 20 | 17 | 3 | 0 | $+61.09 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 18 | 15 | 3 | 0 | $+46.82 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 28 | 21 | 7 | 0 | $+16.18 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 24 | 17 | 7 | 0 | $+6.41 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 5 | 3 | 2 | 0 | $-17.61 |
| polymarket | Hold to the end | 25 | 22 | 3 | 0 | $+115.12 |
| polymarket | Sell if it doubles | 25 | 22 | 3 | 20 | $+109.36 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 20 | 17 | 3 | 0 | $+62.94 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 17 | 14 | 3 | 0 | $+39.31 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 17 | 14 | 3 | 0 | $+34.30 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 22 | 14 | 8 | 0 | $-40.54 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 2 | 2 | 0 | 0 | $+4.56 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 38 | 20 | 53% |
| polymarket | 30 | 15 | 50% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 12, hit the target: 2, busted: 0

- Today on kalshi: $0.40 after 3 trades (active); started with $10.00, you'd have added $19.52 so far
- Today on polymarket: $0.15 after 1 trades (active); started with $10.00, you'd have added $29.46 so far
