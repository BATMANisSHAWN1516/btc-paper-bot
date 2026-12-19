# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 21 | 18 | 86% | 65¢ (fair said 76¢) | $+115.04 | $615.04 |
| polymarket | 19 | 17 | 89% | 66¢ (fair said 77¢) | $+106.37 | $606.37 |
| kalshi-6pct | 21 | 18 | 86% | 65¢ (fair said 76¢) | $+250.78 | $750.78 |
| kalshi-calib | 15 | 10 | 67% | 65¢ (fair said 73¢) | $-0.94 | $499.06 |
| kalshi-careful | 12 | 10 | 83% | 67¢ (fair said 78¢) | $+39.74 | $539.74 |
| kalshi-double | 21 | 18 | 86% | 65¢ (fair said 76¢) | $+101.75 | $601.75 |
| kalshi-mix | 20 | 15 | 75% | 69¢ (fair said 77¢) | $+14.75 | $514.75 |
| kalshi-real | 1 | 0 | 0% | 68¢ (fair said 74¢) | $-15.30 | $484.70 |
| kalshi-safe | 14 | 12 | 86% | 67¢ (fair said 79¢) | $+54.50 | $554.50 |
| polymarket-6pct | 19 | 17 | 89% | 66¢ (fair said 77¢) | $+234.67 | $734.67 |
| polymarket-calib | 16 | 9 | 56% | 66¢ (fair said 72¢) | $-46.85 | $453.15 |
| polymarket-careful | 11 | 9 | 82% | 67¢ (fair said 78¢) | $+31.92 | $531.92 |
| polymarket-double | 19 | 17 | 89% | 66¢ (fair said 77¢) | $+102.26 | $602.26 |
| polymarket-mix | 11 | 9 | 82% | 68¢ (fair said 77¢) | $+27.02 | $527.02 |
| polymarket-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-safe | 14 | 12 | 86% | 67¢ (fair said 78¢) | $+55.36 | $555.36 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-15T16:00 | polymarket | up | 4.95 | 50¢ | 72¢ | WIN | $+15.92 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 260 | 219 | 41 | $-63.17 |
| kalshi | 1c | 142 | 110 | 32 | $-64.90 |
| kalshi | 2c | 95 | 69 | 26 | $-75.07 |
| kalshi | 3c | 66 | 48 | 18 | $-30.14 |
| kalshi | 4c | 45 | 35 | 10 | $+28.40 |
| kalshi | 5c | 35 | 28 | 7 | $+42.10 |
| kalshi | 6c | 22 | 17 | 5 | $+33.24 |
| kalshi | 7c | 18 | 14 | 4 | $+30.27 |
| kalshi | 8c | 16 | 12 | 4 | $+29.65 |
| kalshi | 9c | 12 | 9 | 3 | $+26.46 |
| kalshi | 10c | 9 | 7 | 2 | $+28.85 |
| polymarket | 0c | 288 | 246 | 42 | $+59.81 |
| polymarket | 1c | 170 | 135 | 35 | $+26.97 |
| polymarket | 2c | 125 | 95 | 30 | $+7.31 |
| polymarket | 3c | 91 | 70 | 21 | $+58.34 |
| polymarket | 4c | 66 | 49 | 17 | $+39.72 |
| polymarket | 5c | 49 | 36 | 13 | $+41.27 |
| polymarket | 6c | 39 | 31 | 8 | $+99.02 |
| polymarket | 7c | 33 | 28 | 5 | $+117.84 |
| polymarket | 8c | 31 | 26 | 5 | $+112.80 |
| polymarket | 9c | 25 | 20 | 5 | $+79.74 |
| polymarket | 10c | 24 | 19 | 5 | $+77.31 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 440 | 354 | 80% | 83c | $-205.56 |
| kalshi | 0-2c | 242 | 210 | 87% | 87c | $-34.95 |
| kalshi | 2-4c | 79 | 57 | 72% | 79c | $-101.93 |
| kalshi | 4-6c | 34 | 25 | 74% | 77c | $-25.29 |
| kalshi | 6-8c | 13 | 10 | 77% | 74c | $+4.49 |
| kalshi | 8-10c | 10 | 7 | 70% | 68c | $-1.07 |
| kalshi | 10-15c | 7 | 5 | 71% | 66c | $+6.30 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 532 | 432 | 81% | 83c | $-198.63 |
| polymarket | 0-2c | 252 | 223 | 88% | 87c | $+41.72 |
| polymarket | 2-4c | 97 | 76 | 78% | 78c | $-18.96 |
| polymarket | 4-6c | 47 | 35 | 74% | 77c | $-18.01 |
| polymarket | 6-8c | 23 | 18 | 78% | 72c | $+25.09 |
| polymarket | 8-10c | 12 | 11 | 92% | 70c | $+41.29 |
| polymarket | 10-15c | 17 | 13 | 76% | 67c | $+22.87 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 21 | 18 | 3 | 0 | $+115.04 |
| kalshi | Sell if it doubles | 21 | 18 | 3 | 18 | $+101.75 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 14 | 12 | 2 | 0 | $+54.50 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 12 | 10 | 2 | 0 | $+39.74 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 20 | 15 | 5 | 0 | $+14.75 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 15 | 10 | 5 | 0 | $-0.94 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 1 | 0 | 1 | 0 | $-15.30 |
| polymarket | Hold to the end | 19 | 17 | 2 | 0 | $+106.37 |
| polymarket | Sell if it doubles | 19 | 17 | 2 | 15 | $+102.26 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 14 | 12 | 2 | 0 | $+55.36 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 11 | 9 | 2 | 0 | $+31.92 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 11 | 9 | 2 | 0 | $+27.02 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 16 | 9 | 7 | 0 | $-46.85 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 24 | 13 | 54% |
| polymarket | 21 | 11 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 12, hit the target: 2, busted: 0

- Today on kalshi: $0.40 after 3 trades (active); started with $10.00, you'd have added $19.52 so far
- Today on polymarket: $0.15 after 1 trades (active); started with $10.00, you'd have added $29.46 so far
