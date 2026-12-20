# BTC 15-minute paper-trading bot
> **PAUSED: kalshi-mix** since 2026-12-20T05:00:22Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 29 | 24 | 83% | 68¢ (fair said 79¢) | $+111.20 | $611.20 |
| polymarket | 27 | 23 | 85% | 69¢ (fair said 80¢) | $+102.00 | $602.00 |
| kalshi-6pct | 29 | 24 | 83% | 68¢ (fair said 79¢) | $+238.92 | $738.92 |
| kalshi-calib | 28 | 19 | 68% | 69¢ (fair said 76¢) | $-13.06 | $486.94 |
| kalshi-careful | 20 | 16 | 80% | 71¢ (fair said 82¢) | $+36.71 | $536.71 |
| kalshi-double | 29 | 24 | 83% | 68¢ (fair said 79¢) | $+96.86 | $596.86 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 5 | 3 | 60% | 77¢ (fair said 87¢) | $-17.61 | $482.39 |
| kalshi-safe | 22 | 18 | 82% | 71¢ (fair said 82¢) | $+51.26 | $551.26 |
| polymarket-6pct | 27 | 23 | 85% | 69¢ (fair said 80¢) | $+222.68 | $722.68 |
| polymarket-calib | 26 | 17 | 65% | 70¢ (fair said 77¢) | $-40.42 | $459.58 |
| polymarket-careful | 19 | 15 | 79% | 71¢ (fair said 81¢) | $+28.07 | $528.07 |
| polymarket-double | 27 | 23 | 85% | 69¢ (fair said 80¢) | $+96.63 | $596.63 |
| polymarket-mix | 20 | 16 | 80% | 71¢ (fair said 81¢) | $+29.82 | $529.82 |
| polymarket-real | 2 | 2 | 100% | 86¢ (fair said 95¢) | $+4.56 | $504.56 |
| polymarket-safe | 22 | 18 | 82% | 70¢ (fair said 81¢) | $+51.30 | $551.30 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-20T05:00 | polymarket | up | 5.53 | 64¢ | 78¢ | LOSS | $-19.03 |
| 12-20T05:00 | kalshi | up | 5.73 | 71¢ | 80¢ | LOSS | $-18.84 |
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

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 306 | 256 | 50 | $-68.81 |
| kalshi | 1c | 176 | 137 | 39 | $-52.11 |
| kalshi | 2c | 120 | 87 | 33 | $-70.76 |
| kalshi | 3c | 86 | 61 | 25 | $-38.84 |
| kalshi | 4c | 63 | 46 | 17 | $+18.74 |
| kalshi | 5c | 50 | 36 | 14 | $+23.04 |
| kalshi | 6c | 36 | 24 | 12 | $+6.61 |
| kalshi | 7c | 31 | 22 | 9 | $+29.52 |
| kalshi | 8c | 26 | 18 | 8 | $+35.54 |
| kalshi | 9c | 20 | 13 | 7 | $+24.76 |
| kalshi | 10c | 16 | 10 | 6 | $+22.90 |
| polymarket | 0c | 332 | 282 | 50 | $+53.28 |
| polymarket | 1c | 203 | 160 | 43 | $+17.09 |
| polymarket | 2c | 149 | 111 | 38 | $-12.03 |
| polymarket | 3c | 110 | 83 | 27 | $+62.74 |
| polymarket | 4c | 83 | 61 | 22 | $+50.96 |
| polymarket | 5c | 63 | 46 | 17 | $+63.79 |
| polymarket | 6c | 52 | 40 | 12 | $+117.65 |
| polymarket | 7c | 46 | 37 | 9 | $+136.47 |
| polymarket | 8c | 42 | 33 | 9 | $+122.48 |
| polymarket | 9c | 36 | 27 | 9 | $+89.42 |
| polymarket | 10c | 32 | 23 | 9 | $+76.32 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 513 | 417 | 81% | 83c | $-201.67 |
| kalshi | 0-2c | 280 | 244 | 87% | 88c | $-34.50 |
| kalshi | 2-4c | 97 | 73 | 75% | 79c | $-81.17 |
| kalshi | 4-6c | 46 | 34 | 74% | 77c | $-29.84 |
| kalshi | 6-8c | 22 | 16 | 73% | 74c | $-10.02 |
| kalshi | 8-10c | 15 | 11 | 73% | 71c | $+4.38 |
| kalshi | 10-15c | 9 | 7 | 78% | 68c | $+13.41 |
| kalshi | 15c+ | 9 | 5 | 56% | 41c | $+21.68 |
| polymarket | below fair (no discount) | 608 | 498 | 82% | 83c | $-184.37 |
| polymarket | 0-2c | 288 | 256 | 89% | 87c | $+51.76 |
| polymarket | 2-4c | 114 | 88 | 77% | 78c | $-50.81 |
| polymarket | 4-6c | 58 | 45 | 78% | 78c | $-4.99 |
| polymarket | 6-8c | 28 | 23 | 82% | 74c | $+40.78 |
| polymarket | 8-10c | 17 | 16 | 94% | 72c | $+58.30 |
| polymarket | 10-15c | 21 | 16 | 76% | 69c | $+22.71 |
| polymarket | 15c+ | 16 | 11 | 69% | 45c | $+77.49 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 29 | 24 | 5 | 0 | $+111.20 |
| kalshi | Sell if it doubles | 29 | 24 | 5 | 24 | $+96.86 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 22 | 18 | 4 | 0 | $+51.26 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 20 | 16 | 4 | 0 | $+36.71 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 28 | 19 | 9 | 0 | $-13.06 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 5 | 3 | 2 | 0 | $-17.61 |
| polymarket | Hold to the end | 27 | 23 | 4 | 0 | $+102.00 |
| polymarket | Sell if it doubles | 27 | 23 | 4 | 21 | $+96.63 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 22 | 18 | 4 | 0 | $+51.30 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 19 | 15 | 4 | 0 | $+28.07 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 20 | 16 | 4 | 0 | $+29.82 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 26 | 17 | 9 | 0 | $-40.42 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 2 | 2 | 0 | 0 | $+4.56 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 44 | 23 | 52% |
| polymarket | 37 | 18 | 49% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 14, hit the target: 2, busted: 0

- Today on kalshi: $10.00 after 0 trades (active); started with $10.00, you'd have added $29.12 so far
- Today on polymarket: $10.00 after 0 trades (active); started with $10.00, you'd have added $39.31 so far
