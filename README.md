# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 17 | 15 | 88% | 65¢ (fair said 77¢) | $+99.71 | $599.71 |
| polymarket | 18 | 17 | 94% | 66¢ (fair said 77¢) | $+125.40 | $625.40 |
| kalshi-6pct | 17 | 15 | 88% | 65¢ (fair said 77¢) | $+214.95 | $714.95 |
| kalshi-calib | 11 | 7 | 64% | 64¢ (fair said 73¢) | $-8.73 | $491.27 |
| kalshi-careful | 9 | 8 | 89% | 68¢ (fair said 79¢) | $+40.76 | $540.76 |
| kalshi-double | 17 | 15 | 88% | 65¢ (fair said 77¢) | $+86.80 | $586.80 |
| kalshi-mix | 15 | 11 | 73% | 70¢ (fair said 78¢) | $+2.22 | $502.22 |
| kalshi-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-safe | 11 | 10 | 91% | 67¢ (fair said 79¢) | $+55.17 | $555.17 |
| polymarket-6pct | 18 | 17 | 94% | 66¢ (fair said 77¢) | $+282.57 | $782.57 |
| polymarket-calib | 13 | 7 | 54% | 67¢ (fair said 73¢) | $-48.68 | $451.32 |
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
| 12-15T00:45 | kalshi | up | 2.42 | 65¢ | 77¢ | WIN | $+7.68 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 244 | 207 | 37 | $-43.08 |
| kalshi | 1c | 132 | 103 | 29 | $-58.03 |
| kalshi | 2c | 87 | 64 | 23 | $-60.55 |
| kalshi | 3c | 60 | 43 | 17 | $-40.99 |
| kalshi | 4c | 41 | 32 | 9 | $+22.29 |
| kalshi | 5c | 32 | 26 | 6 | $+43.08 |
| kalshi | 6c | 19 | 15 | 4 | $+33.70 |
| kalshi | 7c | 15 | 12 | 3 | $+30.51 |
| kalshi | 8c | 13 | 10 | 3 | $+29.89 |
| kalshi | 9c | 11 | 9 | 2 | $+38.12 |
| kalshi | 10c | 8 | 7 | 1 | $+40.51 |
| polymarket | 0c | 275 | 236 | 39 | $+74.47 |
| polymarket | 1c | 163 | 130 | 33 | $+31.11 |
| polymarket | 2c | 118 | 90 | 28 | $+11.06 |
| polymarket | 3c | 86 | 66 | 20 | $+46.71 |
| polymarket | 4c | 62 | 46 | 16 | $+32.34 |
| polymarket | 5c | 46 | 34 | 12 | $+38.74 |
| polymarket | 6c | 36 | 29 | 7 | $+96.49 |
| polymarket | 7c | 32 | 28 | 4 | $+129.66 |
| polymarket | 8c | 30 | 26 | 4 | $+124.62 |
| polymarket | 9c | 24 | 20 | 4 | $+91.34 |
| polymarket | 10c | 23 | 19 | 4 | $+89.37 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 413 | 333 | 81% | 83c | $-191.12 |
| kalshi | 0-2c | 227 | 198 | 87% | 88c | $-27.61 |
| kalshi | 2-4c | 73 | 54 | 74% | 79c | $-74.98 |
| kalshi | 4-6c | 31 | 23 | 74% | 78c | $-26.22 |
| kalshi | 6-8c | 12 | 10 | 83% | 74c | $+16.31 |
| kalshi | 8-10c | 7 | 5 | 71% | 69c | $-0.83 |
| kalshi | 10-15c | 6 | 5 | 83% | 66c | $+17.96 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 506 | 412 | 81% | 83c | $-186.71 |
| polymarket | 0-2c | 242 | 214 | 88% | 87c | $+38.23 |
| polymarket | 2-4c | 90 | 71 | 79% | 78c | $-15.43 |
| polymarket | 4-6c | 45 | 34 | 76% | 76c | $-10.83 |
| polymarket | 6-8c | 20 | 16 | 80% | 74c | $+22.56 |
| polymarket | 8-10c | 11 | 11 | 100% | 71c | $+53.11 |
| polymarket | 10-15c | 16 | 13 | 81% | 67c | $+34.93 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 17 | 15 | 2 | 0 | $+99.71 |
| kalshi | Sell if it doubles | 17 | 15 | 2 | 15 | $+86.80 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 11 | 10 | 1 | 0 | $+55.17 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 9 | 8 | 1 | 0 | $+40.76 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 15 | 11 | 4 | 0 | $+2.22 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 11 | 7 | 4 | 0 | $-8.73 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Hold to the end | 18 | 17 | 1 | 0 | $+125.40 |
| polymarket | Sell if it doubles | 18 | 17 | 1 | 15 | $+121.29 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 13 | 12 | 1 | 0 | $+72.42 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 10 | 9 | 1 | 0 | $+48.33 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 10 | 9 | 1 | 0 | $+43.43 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 13 | 7 | 6 | 0 | $-48.68 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 16 | 10 | 62% |
| polymarket | 18 | 10 | 56% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 10, hit the target: 2, busted: 0

- Today on kalshi: $0.25 after 1 trades (active); started with $36.60, you'd have added $9.77 so far
- Today on polymarket: $0.09 after 1 trades (active); started with $28.47, you'd have added $19.55 so far
