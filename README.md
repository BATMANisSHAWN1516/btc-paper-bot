# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 18 | 16 | 89% | 64¢ (fair said 76¢) | $+116.24 | $616.24 |
| polymarket | 18 | 17 | 94% | 66¢ (fair said 77¢) | $+125.40 | $625.40 |
| kalshi-6pct | 18 | 16 | 89% | 64¢ (fair said 76¢) | $+254.64 | $754.64 |
| kalshi-calib | 12 | 8 | 67% | 64¢ (fair said 72¢) | $+0.23 | $500.23 |
| kalshi-careful | 9 | 8 | 89% | 68¢ (fair said 79¢) | $+40.76 | $540.76 |
| kalshi-double | 18 | 16 | 89% | 64¢ (fair said 76¢) | $+102.75 | $602.75 |
| kalshi-mix | 17 | 13 | 76% | 70¢ (fair said 78¢) | $+16.29 | $516.29 |
| kalshi-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-safe | 11 | 10 | 91% | 67¢ (fair said 79¢) | $+55.17 | $555.17 |
| polymarket-6pct | 18 | 17 | 94% | 66¢ (fair said 77¢) | $+282.57 | $782.57 |
| polymarket-calib | 14 | 8 | 57% | 66¢ (fair said 72¢) | $-38.30 | $461.70 |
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
| 12-15T05:15 | kalshi | up | 5.4 | 38¢ | 57¢ | WIN | $+24.14 |
| 12-15T00:45 | polymarket | up | 2.27 | 66¢ | 78¢ | WIN | $+7.78 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 255 | 216 | 39 | $-44.91 |
| kalshi | 1c | 139 | 108 | 31 | $-60.84 |
| kalshi | 2c | 92 | 67 | 25 | $-71.01 |
| kalshi | 3c | 63 | 46 | 17 | $-26.08 |
| kalshi | 4c | 42 | 33 | 9 | $+29.38 |
| kalshi | 5c | 32 | 26 | 6 | $+43.08 |
| kalshi | 6c | 19 | 15 | 4 | $+33.70 |
| kalshi | 7c | 15 | 12 | 3 | $+30.51 |
| kalshi | 8c | 13 | 10 | 3 | $+29.89 |
| kalshi | 9c | 11 | 9 | 2 | $+38.12 |
| kalshi | 10c | 8 | 7 | 1 | $+40.51 |
| polymarket | 0c | 284 | 243 | 41 | $+65.13 |
| polymarket | 1c | 167 | 133 | 34 | $+32.36 |
| polymarket | 2c | 122 | 93 | 29 | $+12.31 |
| polymarket | 3c | 88 | 68 | 20 | $+60.91 |
| polymarket | 4c | 63 | 47 | 16 | $+42.29 |
| polymarket | 5c | 47 | 35 | 12 | $+48.69 |
| polymarket | 6c | 37 | 30 | 7 | $+106.44 |
| polymarket | 7c | 32 | 28 | 4 | $+129.66 |
| polymarket | 8c | 30 | 26 | 4 | $+124.62 |
| polymarket | 9c | 24 | 20 | 4 | $+91.34 |
| polymarket | 10c | 23 | 19 | 4 | $+89.37 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 431 | 347 | 81% | 83c | $-193.74 |
| kalshi | 0-2c | 237 | 207 | 87% | 88c | $-16.83 |
| kalshi | 2-4c | 77 | 56 | 73% | 78c | $-92.53 |
| kalshi | 4-6c | 32 | 24 | 75% | 78c | $-19.13 |
| kalshi | 6-8c | 12 | 10 | 83% | 74c | $+16.31 |
| kalshi | 8-10c | 7 | 5 | 71% | 69c | $-0.83 |
| kalshi | 10-15c | 6 | 5 | 83% | 66c | $+17.96 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 524 | 426 | 81% | 83c | $-186.63 |
| polymarket | 0-2c | 249 | 220 | 88% | 87c | $+36.13 |
| polymarket | 2-4c | 94 | 74 | 79% | 78c | $-14.18 |
| polymarket | 4-6c | 45 | 34 | 76% | 76c | $-10.83 |
| polymarket | 6-8c | 21 | 17 | 81% | 73c | $+32.51 |
| polymarket | 8-10c | 11 | 11 | 100% | 71c | $+53.11 |
| polymarket | 10-15c | 16 | 13 | 81% | 67c | $+34.93 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 18 | 16 | 2 | 0 | $+116.24 |
| kalshi | Sell if it doubles | 18 | 16 | 2 | 16 | $+102.75 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 11 | 10 | 1 | 0 | $+55.17 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 9 | 8 | 1 | 0 | $+40.76 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 17 | 13 | 4 | 0 | $+16.29 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 12 | 8 | 4 | 0 | $+0.23 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Hold to the end | 18 | 17 | 1 | 0 | $+125.40 |
| polymarket | Sell if it doubles | 18 | 17 | 1 | 15 | $+121.29 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 13 | 12 | 1 | 0 | $+72.42 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 10 | 9 | 1 | 0 | $+48.33 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 10 | 9 | 1 | 0 | $+43.43 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 14 | 8 | 6 | 0 | $-38.30 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 19 | 13 | 68% |
| polymarket | 19 | 11 | 58% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 12, hit the target: 2, busted: 0

- Today on kalshi: $10.00 after 0 trades (active); started with $10.00, you'd have added $19.52 so far
- Today on polymarket: $10.00 after 0 trades (active); started with $10.00, you'd have added $29.46 so far
