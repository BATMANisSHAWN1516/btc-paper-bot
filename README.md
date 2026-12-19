# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 20 | 18 | 90% | 65¢ (fair said 76¢) | $+134.08 | $634.08 |
| polymarket | 18 | 17 | 94% | 66¢ (fair said 77¢) | $+125.40 | $625.40 |
| kalshi-6pct | 20 | 18 | 90% | 65¢ (fair said 76¢) | $+299.43 | $799.43 |
| kalshi-calib | 14 | 10 | 71% | 64¢ (fair said 73¢) | $+14.61 | $514.61 |
| kalshi-careful | 11 | 10 | 91% | 67¢ (fair said 78¢) | $+56.66 | $556.66 |
| kalshi-double | 20 | 18 | 90% | 65¢ (fair said 76¢) | $+120.08 | $620.08 |
| kalshi-mix | 19 | 15 | 79% | 70¢ (fair said 77¢) | $+30.97 | $530.97 |
| kalshi-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-safe | 13 | 12 | 92% | 67¢ (fair said 78¢) | $+71.42 | $571.42 |
| polymarket-6pct | 18 | 17 | 94% | 66¢ (fair said 77¢) | $+282.57 | $782.57 |
| polymarket-calib | 15 | 9 | 60% | 66¢ (fair said 72¢) | $-33.07 | $466.93 |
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

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 259 | 219 | 40 | $-51.00 |
| kalshi | 1c | 141 | 110 | 31 | $-52.73 |
| kalshi | 2c | 94 | 69 | 25 | $-62.90 |
| kalshi | 3c | 65 | 48 | 17 | $-17.97 |
| kalshi | 4c | 44 | 35 | 9 | $+40.57 |
| kalshi | 5c | 34 | 28 | 6 | $+54.27 |
| kalshi | 6c | 21 | 17 | 4 | $+45.06 |
| kalshi | 7c | 17 | 14 | 3 | $+41.87 |
| kalshi | 8c | 15 | 12 | 3 | $+41.25 |
| kalshi | 9c | 11 | 9 | 2 | $+38.12 |
| kalshi | 10c | 8 | 7 | 1 | $+40.51 |
| polymarket | 0c | 287 | 246 | 41 | $+71.63 |
| polymarket | 1c | 169 | 135 | 34 | $+38.79 |
| polymarket | 2c | 124 | 95 | 29 | $+19.13 |
| polymarket | 3c | 90 | 70 | 20 | $+70.16 |
| polymarket | 4c | 65 | 49 | 16 | $+51.54 |
| polymarket | 5c | 48 | 36 | 12 | $+53.09 |
| polymarket | 6c | 38 | 31 | 7 | $+110.84 |
| polymarket | 7c | 32 | 28 | 4 | $+129.66 |
| polymarket | 8c | 30 | 26 | 4 | $+124.62 |
| polymarket | 9c | 24 | 20 | 4 | $+91.34 |
| polymarket | 10c | 23 | 19 | 4 | $+89.37 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 440 | 354 | 80% | 83c | $-205.56 |
| kalshi | 0-2c | 241 | 210 | 87% | 87c | $-22.92 |
| kalshi | 2-4c | 78 | 57 | 73% | 78c | $-90.43 |
| kalshi | 4-6c | 33 | 25 | 76% | 77c | $-13.12 |
| kalshi | 6-8c | 12 | 10 | 83% | 74c | $+16.31 |
| kalshi | 8-10c | 9 | 7 | 78% | 68c | $+10.53 |
| kalshi | 10-15c | 6 | 5 | 83% | 66c | $+17.96 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 532 | 432 | 81% | 83c | $-198.63 |
| polymarket | 0-2c | 252 | 223 | 88% | 87c | $+41.72 |
| polymarket | 2-4c | 96 | 76 | 79% | 78c | $-7.36 |
| polymarket | 4-6c | 46 | 35 | 76% | 76c | $-5.98 |
| polymarket | 6-8c | 22 | 18 | 82% | 73c | $+36.91 |
| polymarket | 8-10c | 11 | 11 | 100% | 71c | $+53.11 |
| polymarket | 10-15c | 16 | 13 | 81% | 67c | $+34.93 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 20 | 18 | 2 | 0 | $+134.08 |
| kalshi | Sell if it doubles | 20 | 18 | 2 | 18 | $+120.08 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 13 | 12 | 1 | 0 | $+71.42 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 11 | 10 | 1 | 0 | $+56.66 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 19 | 15 | 4 | 0 | $+30.97 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 14 | 10 | 4 | 0 | $+14.61 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Hold to the end | 18 | 17 | 1 | 0 | $+125.40 |
| polymarket | Sell if it doubles | 18 | 17 | 1 | 15 | $+121.29 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 13 | 12 | 1 | 0 | $+72.42 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 10 | 9 | 1 | 0 | $+48.33 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 10 | 9 | 1 | 0 | $+43.43 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 15 | 9 | 6 | 0 | $-33.07 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 22 | 13 | 59% |
| polymarket | 20 | 11 | 55% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 12, hit the target: 2, busted: 0

- Today on kalshi: $21.55 after 2 trades (active); started with $10.00, you'd have added $19.52 so far
- Today on polymarket: $10.00 after 0 trades (active); started with $10.00, you'd have added $29.46 so far
