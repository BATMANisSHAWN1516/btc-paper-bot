# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 11 | 10 | 91% | 65¢ (fair said 76¢) | $+75.42 | $575.42 |
| polymarket | 13 | 13 | 100% | 67¢ (fair said 78¢) | $+106.33 | $606.33 |
| kalshi-6pct | 11 | 10 | 91% | 65¢ (fair said 76¢) | $+159.72 | $659.72 |
| kalshi-calib | 2 | 1 | 50% | 64¢ (fair said 70¢) | $-8.52 | $491.48 |
| kalshi-careful | 4 | 4 | 100% | 66¢ (fair said 78¢) | $+31.26 | $531.26 |
| kalshi-double | 11 | 10 | 91% | 65¢ (fair said 76¢) | $+64.47 | $564.47 |
| kalshi-mix | 6 | 4 | 67% | 74¢ (fair said 80¢) | $-13.48 | $486.52 |
| kalshi-safe | 6 | 6 | 100% | 67¢ (fair said 79¢) | $+45.63 | $545.63 |
| polymarket-6pct | 13 | 13 | 100% | 67¢ (fair said 78¢) | $+236.36 | $736.36 |
| polymarket-calib | 4 | 2 | 50% | 66¢ (fair said 71¢) | $-18.71 | $481.29 |
| polymarket-careful | 6 | 6 | 100% | 69¢ (fair said 80¢) | $+42.81 | $542.81 |
| polymarket-double | 13 | 13 | 100% | 67¢ (fair said 78¢) | $+103.56 | $603.56 |
| polymarket-mix | 4 | 4 | 100% | 70¢ (fair said 78¢) | $+25.13 | $525.13 |
| polymarket-safe | 8 | 8 | 100% | 70¢ (fair said 81¢) | $+55.23 | $555.23 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-15T00:30 | polymarket | down | 2.28 | 76¢ | 86¢ | WIN | $+4.54 |
| 12-15T00:30 | kalshi | down | 2.29 | 69¢ | 84¢ | WIN | $+6.19 |
| 12-14T21:00 | polymarket | down | 4.75 | 73¢ | 84¢ | WIN | $+5.38 |
| 12-14T21:00 | kalshi | down | 4.75 | 74¢ | 82¢ | WIN | $+4.93 |
| 12-14T20:30 | polymarket | down | 4.63 | 60¢ | 68¢ | WIN | $+9.57 |
| 12-14T18:15 | polymarket | down | 3.46 | 60¢ | 72¢ | WIN | $+9.57 |
| 12-14T18:15 | kalshi | down | 2.52 | 66¢ | 75¢ | WIN | $+7.13 |
| 12-14T15:00 | polymarket | down | 3.82 | 68¢ | 80¢ | WIN | $+6.70 |
| 12-14T15:00 | kalshi | down | 3.83 | 68¢ | 79¢ | WIN | $+6.40 |
| 12-14T14:45 | kalshi | up | 3.86 | 66¢ | 75¢ | LOSS | $-14.87 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 174 | 145 | 29 | $-62.51 |
| kalshi | 1c | 98 | 76 | 22 | $-68.70 |
| kalshi | 2c | 63 | 46 | 17 | $-62.96 |
| kalshi | 3c | 43 | 31 | 12 | $-26.83 |
| kalshi | 4c | 31 | 24 | 7 | $+14.87 |
| kalshi | 5c | 23 | 19 | 4 | $+36.46 |
| kalshi | 6c | 14 | 11 | 3 | $+24.23 |
| kalshi | 7c | 10 | 8 | 2 | $+23.36 |
| kalshi | 8c | 9 | 7 | 2 | $+24.71 |
| kalshi | 9c | 7 | 6 | 1 | $+32.94 |
| kalshi | 10c | 5 | 4 | 1 | $+22.75 |
| polymarket | 0c | 208 | 179 | 29 | $+100.13 |
| polymarket | 1c | 128 | 104 | 24 | $+70.54 |
| polymarket | 2c | 94 | 73 | 21 | $+35.42 |
| polymarket | 3c | 67 | 52 | 15 | $+57.80 |
| polymarket | 4c | 49 | 38 | 11 | $+61.54 |
| polymarket | 5c | 37 | 28 | 9 | $+51.02 |
| polymarket | 6c | 30 | 24 | 6 | $+79.49 |
| polymarket | 7c | 27 | 24 | 3 | $+117.67 |
| polymarket | 8c | 25 | 22 | 3 | $+111.75 |
| polymarket | 9c | 20 | 17 | 3 | $+84.85 |
| polymarket | 10c | 19 | 16 | 3 | $+82.88 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 293 | 234 | 80% | 83c | $-165.20 |
| kalshi | 0-2c | 163 | 139 | 85% | 87c | $-50.97 |
| kalshi | 2-4c | 53 | 38 | 72% | 81c | $-88.28 |
| kalshi | 4-6c | 24 | 17 | 71% | 78c | $-30.76 |
| kalshi | 6-8c | 9 | 7 | 78% | 74c | $+2.74 |
| kalshi | 8-10c | 4 | 3 | 75% | 69c | $+1.96 |
| kalshi | 10-15c | 3 | 2 | 67% | 68c | $-0.96 |
| kalshi | 15c+ | 3 | 3 | 100% | 57c | $+29.89 |
| polymarket | below fair (no discount) | 381 | 310 | 81% | 83c | $-138.30 |
| polymarket | 0-2c | 181 | 159 | 88% | 86c | $+38.58 |
| polymarket | 2-4c | 74 | 57 | 77% | 79c | $-41.98 |
| polymarket | 4-6c | 34 | 27 | 79% | 78c | $+13.65 |
| polymarket | 6-8c | 16 | 12 | 75% | 74c | $+4.68 |
| polymarket | 8-10c | 8 | 8 | 100% | 72c | $+36.38 |
| polymarket | 10-15c | 12 | 10 | 83% | 68c | $+28.44 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 11 | 10 | 1 | 0 | $+75.42 |
| kalshi | Sell if it doubles | 11 | 10 | 1 | 10 | $+64.47 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 6 | 6 | 0 | 0 | $+45.63 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 4 | 4 | 0 | 0 | $+31.26 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 6 | 4 | 2 | 0 | $-13.48 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 2 | 1 | 1 | 0 | $-8.52 |
| polymarket | Hold to the end | 13 | 13 | 0 | 0 | $+106.33 |
| polymarket | Sell if it doubles | 13 | 13 | 0 | 11 | $+103.56 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 8 | 8 | 0 | 0 | $+55.23 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 6 | 6 | 0 | 0 | $+42.81 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 4 | 4 | 0 | 0 | $+25.13 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 4 | 2 | 2 | 0 | $-18.71 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 3 | 2 | 67% |
| polymarket | 5 | 3 | 60% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 8, hit the target: 2, busted: 0

- Today on kalshi: $26.33 after 2 trades (active); started with $12.50, you'd have added $9.77 so far
- Today on polymarket: $20.49 after 2 trades (active); started with $10.00, you'd have added $19.55 so far
