# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 22 | 19 | 86% | 66¢ (fair said 77¢) | $+117.10 | $617.10 |
| polymarket | 19 | 17 | 89% | 66¢ (fair said 77¢) | $+106.37 | $606.37 |
| kalshi-6pct | 22 | 19 | 86% | 66¢ (fair said 77¢) | $+255.93 | $755.93 |
| kalshi-calib | 16 | 11 | 69% | 65¢ (fair said 73¢) | $+3.19 | $503.19 |
| kalshi-careful | 13 | 11 | 85% | 69¢ (fair said 80¢) | $+41.59 | $541.59 |
| kalshi-double | 22 | 19 | 86% | 66¢ (fair said 77¢) | $+103.68 | $603.68 |
| kalshi-mix | 21 | 16 | 76% | 70¢ (fair said 77¢) | $+19.10 | $519.10 |
| kalshi-real | 2 | 1 | 50% | 78¢ (fair said 85¢) | $-13.35 | $486.65 |
| kalshi-safe | 15 | 13 | 87% | 69¢ (fair said 80¢) | $+56.35 | $556.35 |
| polymarket-6pct | 19 | 17 | 89% | 66¢ (fair said 77¢) | $+234.67 | $734.67 |
| polymarket-calib | 16 | 9 | 56% | 66¢ (fair said 72¢) | $-46.85 | $453.15 |
| polymarket-careful | 11 | 9 | 82% | 67¢ (fair said 78¢) | $+31.92 | $531.92 |
| polymarket-double | 20 | 18 | 90% | 67¢ (fair said 78¢) | $+104.44 | $604.44 |
| polymarket-mix | 11 | 9 | 82% | 68¢ (fair said 77¢) | $+27.02 | $527.02 |
| polymarket-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-safe | 14 | 12 | 86% | 67¢ (fair said 78¢) | $+55.36 | $555.36 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-16T20:45 | polymarket | down | 4.4 | 63¢ | 71¢ | WIN | $+9.54 |
| 12-16T14:45 | polymarket | up | 5.76 | 81¢ | 89¢ | WIN | $+3.76 |
| 12-16T14:45 | kalshi | up | 5.66 | 80¢ | 88¢ | WIN | $+3.77 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 262 | 221 | 41 | $-60.62 |
| kalshi | 1c | 144 | 112 | 32 | $-62.35 |
| kalshi | 2c | 97 | 71 | 26 | $-72.43 |
| kalshi | 3c | 68 | 50 | 18 | $-27.36 |
| kalshi | 4c | 47 | 37 | 10 | $+31.34 |
| kalshi | 5c | 36 | 29 | 7 | $+45.36 |
| kalshi | 6c | 23 | 18 | 5 | $+36.50 |
| kalshi | 7c | 19 | 15 | 4 | $+31.37 |
| kalshi | 8c | 16 | 12 | 4 | $+29.65 |
| kalshi | 9c | 12 | 9 | 3 | $+26.46 |
| kalshi | 10c | 9 | 7 | 2 | $+28.85 |
| polymarket | 0c | 290 | 248 | 42 | $+62.17 |
| polymarket | 1c | 172 | 137 | 35 | $+29.34 |
| polymarket | 2c | 127 | 97 | 30 | $+9.88 |
| polymarket | 3c | 93 | 72 | 21 | $+61.24 |
| polymarket | 4c | 68 | 51 | 17 | $+42.62 |
| polymarket | 5c | 50 | 37 | 13 | $+44.24 |
| polymarket | 6c | 40 | 32 | 8 | $+100.73 |
| polymarket | 7c | 34 | 29 | 5 | $+119.55 |
| polymarket | 8c | 32 | 27 | 5 | $+114.51 |
| polymarket | 9c | 26 | 21 | 5 | $+81.45 |
| polymarket | 10c | 24 | 19 | 5 | $+77.31 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 441 | 355 | 80% | 83c | $-204.10 |
| kalshi | 0-2c | 244 | 212 | 87% | 87c | $-33.30 |
| kalshi | 2-4c | 81 | 59 | 73% | 79c | $-99.95 |
| kalshi | 4-6c | 36 | 27 | 75% | 78c | $-22.35 |
| kalshi | 6-8c | 14 | 11 | 79% | 74c | $+7.75 |
| kalshi | 8-10c | 10 | 7 | 70% | 68c | $-1.07 |
| kalshi | 10-15c | 7 | 5 | 71% | 66c | $+6.30 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 533 | 433 | 81% | 83c | $-197.85 |
| polymarket | 0-2c | 254 | 225 | 89% | 87c | $+43.31 |
| polymarket | 2-4c | 99 | 78 | 79% | 78c | $-17.05 |
| polymarket | 4-6c | 49 | 37 | 76% | 77c | $-15.11 |
| polymarket | 6-8c | 24 | 19 | 79% | 73c | $+26.55 |
| polymarket | 8-10c | 13 | 12 | 92% | 71c | $+43.00 |
| polymarket | 10-15c | 17 | 13 | 76% | 67c | $+22.87 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 22 | 19 | 3 | 0 | $+117.10 |
| kalshi | Sell if it doubles | 22 | 19 | 3 | 19 | $+103.68 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 15 | 13 | 2 | 0 | $+56.35 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 13 | 11 | 2 | 0 | $+41.59 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 21 | 16 | 5 | 0 | $+19.10 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 16 | 11 | 5 | 0 | $+3.19 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 2 | 1 | 1 | 0 | $-13.35 |
| polymarket | Hold to the end | 19 | 17 | 2 | 0 | $+106.37 |
| polymarket | Sell if it doubles | 20 | 18 | 2 | 16 | $+104.44 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 14 | 12 | 2 | 0 | $+55.36 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 11 | 9 | 2 | 0 | $+31.92 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 11 | 9 | 2 | 0 | $+27.02 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 16 | 9 | 7 | 0 | $-46.85 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 26 | 14 | 54% |
| polymarket | 23 | 12 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 12, hit the target: 2, busted: 0

- Today on kalshi: $0.40 after 3 trades (active); started with $10.00, you'd have added $19.52 so far
- Today on polymarket: $0.15 after 1 trades (active); started with $10.00, you'd have added $29.46 so far
