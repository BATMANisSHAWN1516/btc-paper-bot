# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 28 | 24 | 86% | 68¢ (fair said 79¢) | $+130.04 | $630.04 |
| polymarket | 26 | 23 | 88% | 69¢ (fair said 80¢) | $+121.03 | $621.03 |
| kalshi-6pct | 28 | 24 | 86% | 68¢ (fair said 79¢) | $+286.74 | $786.74 |
| kalshi-calib | 25 | 18 | 72% | 69¢ (fair said 76¢) | $+11.53 | $511.53 |
| kalshi-careful | 19 | 16 | 84% | 71¢ (fair said 82¢) | $+53.38 | $553.38 |
| kalshi-double | 28 | 24 | 86% | 68¢ (fair said 79¢) | $+115.70 | $615.70 |
| kalshi-mix | 29 | 22 | 76% | 71¢ (fair said 79¢) | $+21.56 | $521.56 |
| kalshi-real | 5 | 3 | 60% | 77¢ (fair said 87¢) | $-17.61 | $482.39 |
| kalshi-safe | 21 | 18 | 86% | 71¢ (fair said 82¢) | $+67.93 | $567.93 |
| polymarket-6pct | 26 | 23 | 88% | 69¢ (fair said 80¢) | $+269.93 | $769.93 |
| polymarket-calib | 23 | 15 | 65% | 69¢ (fair said 76¢) | $-35.49 | $464.51 |
| polymarket-careful | 18 | 15 | 83% | 71¢ (fair said 81¢) | $+44.48 | $544.48 |
| polymarket-double | 26 | 23 | 88% | 69¢ (fair said 80¢) | $+115.01 | $615.01 |
| polymarket-mix | 18 | 15 | 83% | 72¢ (fair said 81¢) | $+38.45 | $538.45 |
| polymarket-real | 2 | 2 | 100% | 86¢ (fair said 95¢) | $+4.56 | $504.56 |
| polymarket-safe | 21 | 18 | 86% | 70¢ (fair said 81¢) | $+68.36 | $568.36 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-20T01:15 | polymarket | up | 3.03 | 74¢ | 82¢ | WIN | $+5.91 |
| 12-20T01:15 | kalshi | up | 5.49 | 70¢ | 79¢ | WIN | $+7.41 |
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

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 297 | 250 | 47 | $-40.47 |
| kalshi | 1c | 170 | 133 | 37 | $-35.55 |
| kalshi | 2c | 116 | 85 | 31 | $-51.85 |
| kalshi | 3c | 82 | 59 | 23 | $-20.53 |
| kalshi | 4c | 60 | 45 | 15 | $+37.55 |
| kalshi | 5c | 48 | 36 | 12 | $+46.70 |
| kalshi | 6c | 34 | 24 | 10 | $+30.96 |
| kalshi | 7c | 29 | 21 | 8 | $+37.56 |
| kalshi | 8c | 25 | 17 | 8 | $+31.29 |
| kalshi | 9c | 19 | 12 | 7 | $+20.51 |
| kalshi | 10c | 16 | 10 | 6 | $+22.90 |
| polymarket | 0c | 321 | 274 | 47 | $+79.72 |
| polymarket | 1c | 195 | 155 | 40 | $+43.36 |
| polymarket | 2c | 143 | 108 | 35 | $+15.70 |
| polymarket | 3c | 105 | 79 | 26 | $+61.82 |
| polymarket | 4c | 78 | 57 | 21 | $+49.40 |
| polymarket | 5c | 60 | 43 | 17 | $+51.77 |
| polymarket | 6c | 50 | 38 | 12 | $+107.73 |
| polymarket | 7c | 44 | 35 | 9 | $+126.55 |
| polymarket | 8c | 41 | 32 | 9 | $+118.39 |
| polymarket | 9c | 35 | 26 | 9 | $+85.33 |
| polymarket | 10c | 31 | 22 | 9 | $+72.23 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 496 | 403 | 81% | 83c | $-198.30 |
| kalshi | 0-2c | 272 | 238 | 88% | 88c | $-17.66 |
| kalshi | 2-4c | 93 | 71 | 76% | 79c | $-61.69 |
| kalshi | 4-6c | 43 | 33 | 77% | 77c | $-11.03 |
| kalshi | 6-8c | 20 | 16 | 80% | 75c | $+14.33 |
| kalshi | 8-10c | 14 | 10 | 71% | 71c | $+0.13 |
| kalshi | 10-15c | 9 | 7 | 78% | 68c | $+13.41 |
| kalshi | 15c+ | 9 | 5 | 56% | 41c | $+21.68 |
| polymarket | below fair (no discount) | 591 | 484 | 82% | 83c | $-180.63 |
| polymarket | 0-2c | 278 | 248 | 89% | 87c | $+66.08 |
| polymarket | 2-4c | 110 | 87 | 79% | 78c | $-15.15 |
| polymarket | 4-6c | 54 | 42 | 78% | 77c | $+0.11 |
| polymarket | 6-8c | 26 | 21 | 81% | 74c | $+30.86 |
| polymarket | 8-10c | 16 | 15 | 94% | 72c | $+54.21 |
| polymarket | 10-15c | 20 | 15 | 75% | 69c | $+18.62 |
| polymarket | 15c+ | 16 | 11 | 69% | 45c | $+77.49 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 28 | 24 | 4 | 0 | $+130.04 |
| kalshi | Sell if it doubles | 28 | 24 | 4 | 24 | $+115.70 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 21 | 18 | 3 | 0 | $+67.93 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 19 | 16 | 3 | 0 | $+53.38 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 29 | 22 | 7 | 0 | $+21.56 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 25 | 18 | 7 | 0 | $+11.53 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 5 | 3 | 2 | 0 | $-17.61 |
| polymarket | Hold to the end | 26 | 23 | 3 | 0 | $+121.03 |
| polymarket | Sell if it doubles | 26 | 23 | 3 | 21 | $+115.01 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 21 | 18 | 3 | 0 | $+68.36 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 18 | 15 | 3 | 0 | $+44.48 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 18 | 15 | 3 | 0 | $+38.45 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 23 | 15 | 8 | 0 | $-35.49 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 2 | 2 | 0 | 0 | $+4.56 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 40 | 21 | 52% |
| polymarket | 33 | 17 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 12, hit the target: 2, busted: 0

- Today on kalshi: $0.40 after 3 trades (active); started with $10.00, you'd have added $19.52 so far
- Today on polymarket: $0.15 after 1 trades (active); started with $10.00, you'd have added $29.46 so far
