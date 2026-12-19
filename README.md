# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 23 | 20 | 87% | 66¢ (fair said 77¢) | $+121.66 | $621.66 |
| polymarket | 21 | 19 | 90% | 67¢ (fair said 78¢) | $+114.53 | $614.53 |
| kalshi-6pct | 23 | 20 | 87% | 66¢ (fair said 77¢) | $+267.23 | $767.23 |
| kalshi-calib | 18 | 12 | 67% | 67¢ (fair said 74¢) | $-7.18 | $492.82 |
| kalshi-careful | 14 | 12 | 86% | 70¢ (fair said 80¢) | $+45.55 | $545.55 |
| kalshi-double | 24 | 21 | 88% | 67¢ (fair said 78¢) | $+115.54 | $615.54 |
| kalshi-mix | 23 | 17 | 74% | 70¢ (fair said 78¢) | $+8.98 | $508.98 |
| kalshi-real | 2 | 1 | 50% | 78¢ (fair said 85¢) | $-13.35 | $486.65 |
| kalshi-safe | 16 | 14 | 88% | 69¢ (fair said 80¢) | $+60.51 | $560.51 |
| polymarket-6pct | 21 | 19 | 90% | 67¢ (fair said 78¢) | $+255.09 | $755.09 |
| polymarket-calib | 18 | 11 | 61% | 67¢ (fair said 74¢) | $-40.11 | $459.89 |
| polymarket-careful | 13 | 11 | 85% | 69¢ (fair said 80¢) | $+39.11 | $539.11 |
| polymarket-double | 22 | 20 | 91% | 67¢ (fair said 78¢) | $+117.73 | $617.73 |
| polymarket-mix | 13 | 11 | 85% | 70¢ (fair said 79¢) | $+34.10 | $534.10 |
| polymarket-real | 1 | 1 | 100% | 86¢ (fair said 96¢) | $+2.23 | $502.23 |
| polymarket-safe | 16 | 14 | 88% | 69¢ (fair said 79¢) | $+62.80 | $562.80 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-18T07:45 | kalshi | up | 5.63 | 61¢ | 70¢ | LOSS | $-17.55 |
| 12-17T14:45 | polymarket | up | 5.88 | 70¢ | 83¢ | WIN | $+7.13 |
| 12-17T14:45 | kalshi | up | 5.88 | 70¢ | 85¢ | WIN | $+6.84 |
| 12-17T12:45 | polymarket | down | 3.87 | 68¢ | 76¢ | WIN | $+7.92 |
| 12-17T12:45 | kalshi | down | 3.87 | 67¢ | 77¢ | WIN | $+7.86 |
| 12-17T07:15 | polymarket | up | 3.68 | 67¢ | 75¢ | WIN | $+8.17 |
| 12-17T07:15 | kalshi | up | 3.69 | 67¢ | 76¢ | WIN | $+7.86 |
| 12-16T22:45 | kalshi | up | 2.04 | 52¢ | 71¢ | WIN | $+14.33 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 274 | 232 | 42 | $-55.65 |
| kalshi | 1c | 153 | 120 | 33 | $-57.16 |
| kalshi | 2c | 104 | 77 | 27 | $-65.58 |
| kalshi | 3c | 71 | 52 | 19 | $-28.74 |
| kalshi | 4c | 50 | 39 | 11 | $+29.96 |
| kalshi | 5c | 39 | 31 | 8 | $+43.59 |
| kalshi | 6c | 26 | 20 | 6 | $+33.03 |
| kalshi | 7c | 21 | 17 | 4 | $+40.46 |
| kalshi | 8c | 17 | 13 | 4 | $+32.91 |
| kalshi | 9c | 12 | 9 | 3 | $+26.46 |
| kalshi | 10c | 9 | 7 | 2 | $+28.85 |
| polymarket | 0c | 302 | 259 | 43 | $+65.89 |
| polymarket | 1c | 180 | 144 | 36 | $+31.53 |
| polymarket | 2c | 133 | 102 | 31 | $+9.67 |
| polymarket | 3c | 96 | 74 | 22 | $+59.15 |
| polymarket | 4c | 70 | 53 | 17 | $+51.74 |
| polymarket | 5c | 52 | 39 | 13 | $+53.36 |
| polymarket | 6c | 42 | 34 | 8 | $+109.85 |
| polymarket | 7c | 36 | 31 | 5 | $+128.67 |
| polymarket | 8c | 34 | 29 | 5 | $+123.63 |
| polymarket | 9c | 28 | 23 | 5 | $+90.57 |
| polymarket | 10c | 24 | 19 | 5 | $+77.31 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 468 | 379 | 81% | 83c | $-201.61 |
| kalshi | 0-2c | 256 | 223 | 87% | 88c | $-32.62 |
| kalshi | 2-4c | 87 | 65 | 75% | 79c | $-86.36 |
| kalshi | 4-6c | 39 | 29 | 74% | 78c | $-25.66 |
| kalshi | 6-8c | 17 | 13 | 76% | 74c | $+4.28 |
| kalshi | 8-10c | 11 | 8 | 73% | 69c | $+2.19 |
| kalshi | 10-15c | 7 | 5 | 71% | 66c | $+6.30 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 560 | 457 | 82% | 83c | $-193.17 |
| polymarket | 0-2c | 266 | 236 | 89% | 87c | $+45.94 |
| polymarket | 2-4c | 104 | 82 | 79% | 79c | $-22.43 |
| polymarket | 4-6c | 51 | 39 | 76% | 77c | $-9.88 |
| polymarket | 6-8c | 24 | 19 | 79% | 73c | $+26.55 |
| polymarket | 8-10c | 15 | 14 | 93% | 71c | $+52.12 |
| polymarket | 10-15c | 17 | 13 | 76% | 67c | $+22.87 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 23 | 20 | 3 | 0 | $+121.66 |
| kalshi | Sell if it doubles | 24 | 21 | 3 | 21 | $+115.54 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 16 | 14 | 2 | 0 | $+60.51 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 14 | 12 | 2 | 0 | $+45.55 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 23 | 17 | 6 | 0 | $+8.98 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 18 | 12 | 6 | 0 | $-7.18 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 2 | 1 | 1 | 0 | $-13.35 |
| polymarket | Hold to the end | 21 | 19 | 2 | 0 | $+114.53 |
| polymarket | Sell if it doubles | 22 | 20 | 2 | 18 | $+117.73 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 16 | 14 | 2 | 0 | $+62.80 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 13 | 11 | 2 | 0 | $+39.11 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 13 | 11 | 2 | 0 | $+34.10 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 18 | 11 | 7 | 0 | $-40.11 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 1 | 1 | 0 | 0 | $+2.23 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 31 | 16 | 52% |
| polymarket | 26 | 13 | 50% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 12, hit the target: 2, busted: 0

- Today on kalshi: $0.40 after 3 trades (active); started with $10.00, you'd have added $19.52 so far
- Today on polymarket: $0.15 after 1 trades (active); started with $10.00, you'd have added $29.46 so far
