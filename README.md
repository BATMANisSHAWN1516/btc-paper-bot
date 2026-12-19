# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 24 | 21 | 88% | 67¢ (fair said 78¢) | $+129.88 | $629.88 |
| polymarket | 22 | 20 | 91% | 67¢ (fair said 78¢) | $+122.75 | $622.75 |
| kalshi-6pct | 24 | 21 | 88% | 67¢ (fair said 78¢) | $+287.64 | $787.64 |
| kalshi-calib | 19 | 13 | 68% | 66¢ (fair said 74¢) | $+0.72 | $500.72 |
| kalshi-careful | 15 | 13 | 87% | 70¢ (fair said 80¢) | $+52.86 | $552.86 |
| kalshi-double | 25 | 22 | 88% | 67¢ (fair said 78¢) | $+123.01 | $623.01 |
| kalshi-mix | 24 | 18 | 75% | 70¢ (fair said 77¢) | $+16.88 | $516.88 |
| kalshi-real | 3 | 2 | 67% | 74¢ (fair said 81¢) | $-6.22 | $493.78 |
| kalshi-safe | 17 | 15 | 88% | 69¢ (fair said 80¢) | $+67.82 | $567.82 |
| polymarket-6pct | 22 | 20 | 91% | 67¢ (fair said 78¢) | $+275.20 | $775.20 |
| polymarket-calib | 19 | 12 | 63% | 67¢ (fair said 74¢) | $-34.02 | $465.98 |
| polymarket-careful | 14 | 12 | 86% | 69¢ (fair said 80¢) | $+46.11 | $546.11 |
| polymarket-double | 23 | 21 | 91% | 67¢ (fair said 78¢) | $+125.12 | $625.12 |
| polymarket-mix | 14 | 12 | 86% | 70¢ (fair said 79¢) | $+41.10 | $541.10 |
| polymarket-real | 1 | 1 | 100% | 86¢ (fair said 96¢) | $+2.23 | $502.23 |
| polymarket-safe | 17 | 15 | 88% | 69¢ (fair said 79¢) | $+70.11 | $570.11 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-18T07:45 | kalshi | up | 5.63 | 61¢ | 70¢ | LOSS | $-17.55 |
| 12-17T14:45 | polymarket | up | 5.88 | 70¢ | 83¢ | WIN | $+7.13 |
| 12-17T14:45 | kalshi | up | 5.88 | 70¢ | 85¢ | WIN | $+6.84 |
| 12-17T12:45 | polymarket | down | 3.87 | 68¢ | 76¢ | WIN | $+7.92 |
| 12-17T12:45 | kalshi | down | 3.87 | 67¢ | 77¢ | WIN | $+7.86 |
| 12-17T07:15 | polymarket | up | 3.68 | 67¢ | 75¢ | WIN | $+8.17 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 275 | 233 | 42 | $-51.40 |
| kalshi | 1c | 154 | 121 | 33 | $-52.91 |
| kalshi | 2c | 105 | 78 | 27 | $-61.33 |
| kalshi | 3c | 72 | 53 | 19 | $-24.49 |
| kalshi | 4c | 51 | 40 | 11 | $+34.22 |
| kalshi | 5c | 40 | 32 | 8 | $+47.84 |
| kalshi | 6c | 27 | 21 | 6 | $+37.28 |
| kalshi | 7c | 22 | 18 | 4 | $+44.71 |
| kalshi | 8c | 18 | 14 | 4 | $+37.92 |
| kalshi | 9c | 13 | 10 | 3 | $+31.47 |
| kalshi | 10c | 10 | 8 | 2 | $+33.86 |
| polymarket | 0c | 303 | 260 | 43 | $+70.14 |
| polymarket | 1c | 181 | 145 | 36 | $+35.78 |
| polymarket | 2c | 134 | 103 | 31 | $+13.92 |
| polymarket | 3c | 97 | 75 | 22 | $+63.40 |
| polymarket | 4c | 71 | 54 | 17 | $+55.99 |
| polymarket | 5c | 53 | 40 | 13 | $+57.61 |
| polymarket | 6c | 43 | 35 | 8 | $+114.86 |
| polymarket | 7c | 37 | 32 | 5 | $+133.68 |
| polymarket | 8c | 35 | 30 | 5 | $+128.64 |
| polymarket | 9c | 29 | 24 | 5 | $+95.58 |
| polymarket | 10c | 25 | 20 | 5 | $+82.32 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 468 | 379 | 81% | 83c | $-201.61 |
| kalshi | 0-2c | 256 | 223 | 87% | 88c | $-32.62 |
| kalshi | 2-4c | 88 | 66 | 75% | 79c | $-81.96 |
| kalshi | 4-6c | 39 | 29 | 74% | 78c | $-25.66 |
| kalshi | 6-8c | 18 | 14 | 78% | 74c | $+8.53 |
| kalshi | 8-10c | 12 | 9 | 75% | 69c | $+8.02 |
| kalshi | 10-15c | 8 | 6 | 75% | 66c | $+11.31 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 561 | 458 | 82% | 83c | $-188.77 |
| polymarket | 0-2c | 266 | 236 | 89% | 87c | $+45.94 |
| polymarket | 2-4c | 105 | 83 | 79% | 79c | $-17.09 |
| polymarket | 4-6c | 52 | 40 | 77% | 77c | $-5.63 |
| polymarket | 6-8c | 24 | 19 | 79% | 73c | $+26.55 |
| polymarket | 8-10c | 15 | 14 | 93% | 71c | $+52.12 |
| polymarket | 10-15c | 18 | 14 | 78% | 67c | $+27.88 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 24 | 21 | 3 | 0 | $+129.88 |
| kalshi | Sell if it doubles | 25 | 22 | 3 | 22 | $+123.01 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 17 | 15 | 2 | 0 | $+67.82 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 15 | 13 | 2 | 0 | $+52.86 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 24 | 18 | 6 | 0 | $+16.88 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 19 | 13 | 6 | 0 | $+0.72 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 3 | 2 | 1 | 0 | $-6.22 |
| polymarket | Hold to the end | 22 | 20 | 2 | 0 | $+122.75 |
| polymarket | Sell if it doubles | 23 | 21 | 2 | 19 | $+125.12 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 17 | 15 | 2 | 0 | $+70.11 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 14 | 12 | 2 | 0 | $+46.11 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 14 | 12 | 2 | 0 | $+41.10 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 19 | 12 | 7 | 0 | $-34.02 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 1 | 1 | 0 | 0 | $+2.23 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 33 | 17 | 52% |
| polymarket | 28 | 14 | 50% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 12, hit the target: 2, busted: 0

- Today on kalshi: $0.40 after 3 trades (active); started with $10.00, you'd have added $19.52 so far
- Today on polymarket: $0.15 after 1 trades (active); started with $10.00, you'd have added $29.46 so far
