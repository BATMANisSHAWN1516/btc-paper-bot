# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 26 | 23 | 88% | 67¢ (fair said 78¢) | $+141.74 | $641.74 |
| polymarket | 24 | 22 | 92% | 68¢ (fair said 79¢) | $+134.00 | $634.00 |
| kalshi-6pct | 26 | 23 | 88% | 67¢ (fair said 78¢) | $+317.71 | $817.71 |
| kalshi-calib | 21 | 15 | 71% | 67¢ (fair said 75¢) | $+9.08 | $509.08 |
| kalshi-careful | 17 | 15 | 88% | 70¢ (fair said 81¢) | $+63.33 | $563.33 |
| kalshi-double | 26 | 23 | 88% | 67¢ (fair said 78¢) | $+126.64 | $626.64 |
| kalshi-mix | 26 | 20 | 77% | 71¢ (fair said 78¢) | $+24.82 | $524.82 |
| kalshi-real | 4 | 3 | 75% | 76¢ (fair said 84¢) | $-3.00 | $497.00 |
| kalshi-safe | 19 | 17 | 89% | 70¢ (fair said 81¢) | $+78.46 | $578.46 |
| polymarket-6pct | 24 | 22 | 92% | 68¢ (fair said 79¢) | $+303.33 | $803.33 |
| polymarket-calib | 21 | 14 | 67% | 68¢ (fair said 75¢) | $-26.58 | $473.42 |
| polymarket-careful | 16 | 14 | 88% | 70¢ (fair said 81¢) | $+55.73 | $555.73 |
| polymarket-double | 24 | 22 | 92% | 68¢ (fair said 79¢) | $+128.24 | $628.24 |
| polymarket-mix | 16 | 14 | 88% | 71¢ (fair said 80¢) | $+50.72 | $550.72 |
| polymarket-real | 2 | 2 | 100% | 86¢ (fair said 95¢) | $+4.56 | $504.56 |
| polymarket-safe | 19 | 17 | 89% | 70¢ (fair said 80¢) | $+80.18 | $580.18 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-18T07:45 | kalshi | up | 5.63 | 61¢ | 70¢ | LOSS | $-17.55 |
| 12-17T14:45 | polymarket | up | 5.88 | 70¢ | 83¢ | WIN | $+7.13 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 280 | 236 | 44 | $-38.03 |
| kalshi | 1c | 158 | 123 | 35 | $-39.65 |
| kalshi | 2c | 109 | 80 | 29 | $-48.07 |
| kalshi | 3c | 76 | 55 | 21 | $-11.23 |
| kalshi | 4c | 55 | 42 | 13 | $+47.47 |
| kalshi | 5c | 44 | 34 | 10 | $+61.47 |
| kalshi | 6c | 31 | 23 | 8 | $+50.91 |
| kalshi | 7c | 26 | 20 | 6 | $+58.34 |
| kalshi | 8c | 22 | 16 | 6 | $+51.94 |
| kalshi | 9c | 17 | 12 | 5 | $+45.49 |
| kalshi | 10c | 14 | 10 | 4 | $+47.88 |
| polymarket | 0c | 308 | 263 | 45 | $+83.42 |
| polymarket | 1c | 185 | 147 | 38 | $+49.04 |
| polymarket | 2c | 138 | 105 | 33 | $+27.18 |
| polymarket | 3c | 101 | 77 | 24 | $+76.66 |
| polymarket | 4c | 75 | 56 | 19 | $+69.25 |
| polymarket | 5c | 57 | 42 | 15 | $+71.62 |
| polymarket | 6c | 47 | 37 | 10 | $+128.87 |
| polymarket | 7c | 41 | 34 | 7 | $+147.69 |
| polymarket | 8c | 39 | 32 | 7 | $+142.64 |
| polymarket | 9c | 33 | 26 | 7 | $+109.58 |
| polymarket | 10c | 29 | 22 | 7 | $+96.48 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 470 | 381 | 81% | 83c | $-197.30 |
| kalshi | 0-2c | 258 | 225 | 87% | 88c | $-31.86 |
| kalshi | 2-4c | 88 | 66 | 75% | 79c | $-81.96 |
| kalshi | 4-6c | 40 | 30 | 75% | 78c | $-24.32 |
| kalshi | 6-8c | 19 | 15 | 79% | 75c | $+10.24 |
| kalshi | 8-10c | 12 | 9 | 75% | 69c | $+8.02 |
| kalshi | 10-15c | 9 | 7 | 78% | 68c | $+13.41 |
| kalshi | 15c+ | 7 | 5 | 71% | 41c | $+46.66 |
| polymarket | below fair (no discount) | 563 | 460 | 82% | 83c | $-184.79 |
| polymarket | 0-2c | 267 | 237 | 89% | 87c | $+45.95 |
| polymarket | 2-4c | 106 | 84 | 79% | 79c | $-16.42 |
| polymarket | 4-6c | 53 | 41 | 77% | 77c | $-4.29 |
| polymarket | 6-8c | 25 | 20 | 80% | 74c | $+27.75 |
| polymarket | 8-10c | 16 | 15 | 94% | 72c | $+54.21 |
| polymarket | 10-15c | 19 | 15 | 79% | 68c | $+30.12 |
| polymarket | 15c+ | 14 | 11 | 79% | 45c | $+102.15 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 26 | 23 | 3 | 0 | $+141.74 |
| kalshi | Sell if it doubles | 26 | 23 | 3 | 23 | $+126.64 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 19 | 17 | 2 | 0 | $+78.46 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 17 | 15 | 2 | 0 | $+63.33 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 26 | 20 | 6 | 0 | $+24.82 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 21 | 15 | 6 | 0 | $+9.08 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 4 | 3 | 1 | 0 | $-3.00 |
| polymarket | Hold to the end | 24 | 22 | 2 | 0 | $+134.00 |
| polymarket | Sell if it doubles | 24 | 22 | 2 | 20 | $+128.24 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 19 | 17 | 2 | 0 | $+80.18 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 16 | 14 | 2 | 0 | $+55.73 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 16 | 14 | 2 | 0 | $+50.72 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 21 | 14 | 7 | 0 | $-26.58 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 2 | 2 | 0 | 0 | $+4.56 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 35 | 18 | 51% |
| polymarket | 29 | 15 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 12, hit the target: 2, busted: 0

- Today on kalshi: $0.40 after 3 trades (active); started with $10.00, you'd have added $19.52 so far
- Today on polymarket: $0.15 after 1 trades (active); started with $10.00, you'd have added $29.46 so far
