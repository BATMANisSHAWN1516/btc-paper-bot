# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 14 | 12 | 86% | 65¢ (fair said 77¢) | $+72.57 | $572.57 |
| polymarket | 16 | 15 | 94% | 67¢ (fair said 78¢) | $+102.32 | $602.32 |
| kalshi-6pct | 14 | 12 | 86% | 65¢ (fair said 77¢) | $+151.94 | $651.94 |
| kalshi-calib | 7 | 3 | 43% | 63¢ (fair said 71¢) | $-37.59 | $462.41 |
| kalshi-careful | 7 | 6 | 86% | 66¢ (fair said 78¢) | $+28.46 | $528.46 |
| kalshi-double | 14 | 12 | 86% | 65¢ (fair said 77¢) | $+61.01 | $561.01 |
| kalshi-mix | 10 | 6 | 60% | 70¢ (fair said 77¢) | $-28.65 | $471.35 |
| kalshi-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-safe | 9 | 8 | 89% | 66¢ (fair said 78¢) | $+42.50 | $542.50 |
| polymarket-6pct | 16 | 15 | 94% | 67¢ (fair said 78¢) | $+226.05 | $726.05 |
| polymarket-calib | 9 | 4 | 44% | 64¢ (fair said 71¢) | $-49.38 | $450.62 |
| polymarket-careful | 9 | 8 | 89% | 68¢ (fair said 79¢) | $+39.49 | $539.49 |
| polymarket-double | 16 | 15 | 94% | 67¢ (fair said 78¢) | $+99.06 | $599.06 |
| polymarket-mix | 7 | 6 | 86% | 68¢ (fair said 77¢) | $+21.85 | $521.85 |
| polymarket-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-safe | 11 | 10 | 91% | 69¢ (fair said 80¢) | $+51.29 | $551.29 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-15T00:30 | polymarket | down | 2.28 | 76¢ | 86¢ | WIN | $+4.54 |
| 12-15T00:30 | kalshi | down | 2.29 | 69¢ | 84¢ | WIN | $+6.19 |
| 12-14T21:00 | polymarket | down | 4.75 | 73¢ | 84¢ | WIN | $+5.38 |
| 12-14T21:00 | kalshi | down | 4.75 | 74¢ | 82¢ | WIN | $+4.93 |
| 12-14T20:30 | polymarket | down | 4.63 | 60¢ | 68¢ | WIN | $+9.57 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 224 | 189 | 35 | $-71.28 |
| kalshi | 1c | 118 | 91 | 27 | $-75.12 |
| kalshi | 2c | 78 | 56 | 22 | $-79.19 |
| kalshi | 3c | 53 | 37 | 16 | $-48.91 |
| kalshi | 4c | 36 | 27 | 9 | $+4.54 |
| kalshi | 5c | 27 | 21 | 6 | $+24.96 |
| kalshi | 6c | 17 | 13 | 4 | $+24.83 |
| kalshi | 7c | 13 | 10 | 3 | $+21.64 |
| kalshi | 8c | 12 | 9 | 3 | $+22.99 |
| kalshi | 9c | 10 | 8 | 2 | $+31.22 |
| kalshi | 10c | 7 | 6 | 1 | $+33.61 |
| polymarket | 0c | 258 | 221 | 37 | $+59.84 |
| polymarket | 1c | 151 | 120 | 31 | $+30.50 |
| polymarket | 2c | 111 | 84 | 27 | $+6.11 |
| polymarket | 3c | 79 | 60 | 19 | $+43.77 |
| polymarket | 4c | 57 | 42 | 15 | $+30.42 |
| polymarket | 5c | 41 | 30 | 11 | $+36.63 |
| polymarket | 6c | 33 | 26 | 7 | $+77.01 |
| polymarket | 7c | 30 | 26 | 4 | $+115.19 |
| polymarket | 8c | 28 | 24 | 4 | $+109.27 |
| polymarket | 9c | 23 | 19 | 4 | $+82.70 |
| polymarket | 10c | 22 | 18 | 4 | $+80.73 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 372 | 300 | 81% | 83c | $-161.64 |
| kalshi | 0-2c | 207 | 180 | 87% | 88c | $-50.89 |
| kalshi | 2-4c | 66 | 48 | 73% | 79c | $-83.02 |
| kalshi | 4-6c | 28 | 20 | 71% | 78c | $-35.10 |
| kalshi | 6-8c | 11 | 9 | 82% | 73c | $+14.34 |
| kalshi | 8-10c | 7 | 5 | 71% | 69c | $-0.83 |
| kalshi | 10-15c | 5 | 4 | 80% | 67c | $+11.06 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 462 | 377 | 82% | 83c | $-150.59 |
| polymarket | 0-2c | 225 | 199 | 88% | 87c | $+28.97 |
| polymarket | 2-4c | 86 | 67 | 78% | 78c | $-27.77 |
| polymarket | 4-6c | 41 | 31 | 76% | 76c | $-4.15 |
| polymarket | 6-8c | 18 | 14 | 78% | 74c | $+11.72 |
| polymarket | 8-10c | 10 | 10 | 100% | 72c | $+46.40 |
| polymarket | 10-15c | 15 | 12 | 80% | 67c | $+26.29 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 14 | 12 | 2 | 0 | $+72.57 |
| kalshi | Sell if it doubles | 14 | 12 | 2 | 12 | $+61.01 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 9 | 8 | 1 | 0 | $+42.50 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 7 | 6 | 1 | 0 | $+28.46 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 10 | 6 | 4 | 0 | $-28.65 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 7 | 3 | 4 | 0 | $-37.59 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Hold to the end | 16 | 15 | 1 | 0 | $+102.32 |
| polymarket | Sell if it doubles | 16 | 15 | 1 | 13 | $+99.06 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 11 | 10 | 1 | 0 | $+51.29 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 9 | 8 | 1 | 0 | $+39.49 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 7 | 6 | 1 | 0 | $+21.85 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 9 | 4 | 5 | 0 | $-49.38 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 9 | 7 | 78% |
| polymarket | 11 | 7 | 64% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 10, hit the target: 2, busted: 0

- Today on kalshi: $0.25 after 1 trades (active); started with $36.60, you'd have added $9.77 so far
- Today on polymarket: $0.09 after 1 trades (active); started with $28.47, you'd have added $19.55 so far
