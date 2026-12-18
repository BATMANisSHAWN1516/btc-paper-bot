# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 14 | 12 | 86% | 65¢ (fair said 77¢) | $+72.57 | $572.57 |
| polymarket | 17 | 16 | 94% | 67¢ (fair said 78¢) | $+112.22 | $612.22 |
| kalshi-6pct | 14 | 12 | 86% | 65¢ (fair said 77¢) | $+151.94 | $651.94 |
| kalshi-calib | 8 | 4 | 50% | 64¢ (fair said 71¢) | $-30.78 | $469.22 |
| kalshi-careful | 7 | 6 | 86% | 66¢ (fair said 78¢) | $+28.46 | $528.46 |
| kalshi-double | 14 | 12 | 86% | 65¢ (fair said 77¢) | $+61.01 | $561.01 |
| kalshi-mix | 11 | 7 | 64% | 69¢ (fair said 76¢) | $-21.84 | $478.16 |
| kalshi-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-safe | 9 | 8 | 89% | 66¢ (fair said 78¢) | $+42.50 | $542.50 |
| polymarket-6pct | 17 | 16 | 94% | 67¢ (fair said 78¢) | $+250.45 | $750.45 |
| polymarket-calib | 10 | 5 | 50% | 65¢ (fair said 71¢) | $-42.90 | $457.10 |
| polymarket-careful | 10 | 9 | 90% | 68¢ (fair said 78¢) | $+48.33 | $548.33 |
| polymarket-double | 17 | 16 | 94% | 67¢ (fair said 78¢) | $+108.66 | $608.66 |
| polymarket-mix | 8 | 7 | 88% | 68¢ (fair said 77¢) | $+29.30 | $529.30 |
| polymarket-real | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-safe | 12 | 11 | 92% | 68¢ (fair said 79¢) | $+60.48 | $560.48 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-15T00:30 | polymarket | down | 2.28 | 76¢ | 86¢ | WIN | $+4.54 |
| 12-15T00:30 | kalshi | down | 2.29 | 69¢ | 84¢ | WIN | $+6.19 |
| 12-14T21:00 | polymarket | down | 4.75 | 73¢ | 84¢ | WIN | $+5.38 |
| 12-14T21:00 | kalshi | down | 4.75 | 74¢ | 82¢ | WIN | $+4.93 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 227 | 192 | 35 | $-62.16 |
| kalshi | 1c | 120 | 93 | 27 | $-67.19 |
| kalshi | 2c | 80 | 58 | 22 | $-71.39 |
| kalshi | 3c | 54 | 38 | 16 | $-43.08 |
| kalshi | 4c | 37 | 28 | 9 | $+10.37 |
| kalshi | 5c | 28 | 22 | 6 | $+30.79 |
| kalshi | 6c | 17 | 13 | 4 | $+24.83 |
| kalshi | 7c | 13 | 10 | 3 | $+21.64 |
| kalshi | 8c | 12 | 9 | 3 | $+22.99 |
| kalshi | 9c | 10 | 8 | 2 | $+31.22 |
| kalshi | 10c | 7 | 6 | 1 | $+33.61 |
| polymarket | 0c | 261 | 224 | 37 | $+68.22 |
| polymarket | 1c | 154 | 123 | 31 | $+38.88 |
| polymarket | 2c | 112 | 85 | 27 | $+11.94 |
| polymarket | 3c | 80 | 61 | 19 | $+49.60 |
| polymarket | 4c | 58 | 43 | 15 | $+36.25 |
| polymarket | 5c | 42 | 31 | 11 | $+42.46 |
| polymarket | 6c | 34 | 27 | 7 | $+82.84 |
| polymarket | 7c | 31 | 27 | 4 | $+121.02 |
| polymarket | 8c | 29 | 25 | 4 | $+115.98 |
| polymarket | 9c | 23 | 19 | 4 | $+82.70 |
| polymarket | 10c | 22 | 18 | 4 | $+80.73 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 378 | 306 | 81% | 83c | $-149.76 |
| kalshi | 0-2c | 210 | 183 | 87% | 88c | $-43.36 |
| kalshi | 2-4c | 68 | 50 | 74% | 79c | $-76.96 |
| kalshi | 4-6c | 29 | 21 | 72% | 78c | $-29.27 |
| kalshi | 6-8c | 11 | 9 | 82% | 73c | $+14.34 |
| kalshi | 8-10c | 7 | 5 | 71% | 69c | $-0.83 |
| kalshi | 10-15c | 5 | 4 | 80% | 67c | $+11.06 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 468 | 383 | 82% | 83c | $-136.76 |
| polymarket | 0-2c | 228 | 202 | 89% | 87c | $+32.08 |
| polymarket | 2-4c | 87 | 68 | 78% | 78c | $-19.91 |
| polymarket | 4-6c | 42 | 32 | 76% | 76c | $-1.91 |
| polymarket | 6-8c | 19 | 15 | 79% | 74c | $+17.55 |
| polymarket | 8-10c | 11 | 11 | 100% | 71c | $+53.11 |
| polymarket | 10-15c | 15 | 12 | 80% | 67c | $+26.29 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 14 | 12 | 2 | 0 | $+72.57 |
| kalshi | Sell if it doubles | 14 | 12 | 2 | 12 | $+61.01 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 9 | 8 | 1 | 0 | $+42.50 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 7 | 6 | 1 | 0 | $+28.46 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 11 | 7 | 4 | 0 | $-21.84 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 8 | 4 | 4 | 0 | $-30.78 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Hold to the end | 17 | 16 | 1 | 0 | $+112.22 |
| polymarket | Sell if it doubles | 17 | 16 | 1 | 14 | $+108.66 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 12 | 11 | 1 | 0 | $+60.48 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 10 | 9 | 1 | 0 | $+48.33 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 8 | 7 | 1 | 0 | $+29.30 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 10 | 5 | 5 | 0 | $-42.90 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 0 | 0 | 0 | 0 | $+0.00 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 10 | 8 | 80% |
| polymarket | 13 | 8 | 62% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 10, hit the target: 2, busted: 0

- Today on kalshi: $0.25 after 1 trades (active); started with $36.60, you'd have added $9.77 so far
- Today on polymarket: $0.09 after 1 trades (active); started with $28.47, you'd have added $19.55 so far
