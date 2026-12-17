# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 9 | 8 | 89% | 64¢ (fair said 76¢) | $+59.70 | $559.70 |
| polymarket | 11 | 11 | 100% | 67¢ (fair said 79¢) | $+90.24 | $590.24 |
| kalshi-6pct | 9 | 8 | 89% | 64¢ (fair said 76¢) | $+124.51 | $624.51 |
| kalshi-careful | 2 | 2 | 100% | 66¢ (fair said 79¢) | $+16.80 | $516.80 |
| kalshi-double | 10 | 9 | 90% | 64¢ (fair said 76¢) | $+57.09 | $549.68 |
| kalshi-mix | 3 | 2 | 67% | 80¢ (fair said 85¢) | $-9.46 | $490.54 |
| kalshi-safe | 4 | 4 | 100% | 66¢ (fair said 80¢) | $+30.86 | $530.86 |
| polymarket-6pct | 11 | 11 | 100% | 67¢ (fair said 79¢) | $+197.66 | $697.66 |
| polymarket-careful | 4 | 4 | 100% | 70¢ (fair said 82¢) | $+28.58 | $528.58 |
| polymarket-double | 12 | 12 | 100% | 67¢ (fair said 78¢) | $+95.92 | $588.03 |
| polymarket-mix | 2 | 2 | 100% | 72¢ (fair said 79¢) | $+11.52 | $511.52 |
| polymarket-safe | 6 | 6 | 100% | 70¢ (fair said 82¢) | $+40.38 | $540.38 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| kalshi | 0c | 163 | 135 | 28 | $-59.63 |
| kalshi | 1c | 91 | 70 | 21 | $-64.99 |
| kalshi | 2c | 59 | 43 | 16 | $-61.68 |
| kalshi | 3c | 40 | 29 | 11 | $-21.46 |
| kalshi | 4c | 29 | 23 | 6 | $+21.70 |
| kalshi | 5c | 21 | 18 | 3 | $+43.46 |
| kalshi | 6c | 12 | 10 | 2 | $+31.23 |
| kalshi | 7c | 9 | 7 | 2 | $+18.02 |
| kalshi | 8c | 8 | 6 | 2 | $+19.37 |
| kalshi | 9c | 6 | 5 | 1 | $+27.60 |
| kalshi | 10c | 5 | 4 | 1 | $+22.75 |
| polymarket | 0c | 195 | 168 | 27 | $+106.16 |
| polymarket | 1c | 121 | 99 | 22 | $+82.85 |
| polymarket | 2c | 88 | 69 | 19 | $+48.76 |
| polymarket | 3c | 62 | 49 | 13 | $+70.93 |
| polymarket | 4c | 46 | 36 | 10 | $+64.05 |
| polymarket | 5c | 35 | 27 | 8 | $+57.66 |
| polymarket | 6c | 28 | 23 | 5 | $+86.13 |
| polymarket | 7c | 26 | 23 | 3 | $+112.49 |
| polymarket | 8c | 24 | 21 | 3 | $+106.57 |
| polymarket | 9c | 20 | 17 | 3 | $+84.85 |
| polymarket | 10c | 19 | 16 | 3 | $+82.88 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 275 | 219 | 80% | 83c | $-166.68 |
| kalshi | 0-2c | 153 | 129 | 84% | 86c | $-60.51 |
| kalshi | 2-4c | 51 | 36 | 71% | 81c | $-93.83 |
| kalshi | 4-6c | 23 | 17 | 74% | 79c | $-18.59 |
| kalshi | 6-8c | 7 | 6 | 86% | 78c | $+9.74 |
| kalshi | 8-10c | 3 | 2 | 67% | 70c | $-3.38 |
| kalshi | 10-15c | 3 | 2 | 67% | 68c | $-0.96 |
| kalshi | 15c+ | 3 | 3 | 100% | 57c | $+29.89 |
| polymarket | below fair (no discount) | 355 | 289 | 81% | 83c | $-133.22 |
| polymarket | 0-2c | 170 | 148 | 87% | 86c | $+22.37 |
| polymarket | 2-4c | 68 | 53 | 78% | 80c | $-28.63 |
| polymarket | 4-6c | 32 | 25 | 78% | 78c | $+4.33 |
| polymarket | 6-8c | 15 | 12 | 80% | 75c | $+16.50 |
| polymarket | 8-10c | 7 | 7 | 100% | 73c | $+31.20 |
| polymarket | 10-15c | 12 | 10 | 83% | 68c | $+28.44 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 9 | 8 | 1 | 0 | $+59.70 |
| kalshi | Sell if it doubles | 10 | 9 | 1 | 9 | $+57.09 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 4 | 4 | 0 | 0 | $+30.86 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 2 | 2 | 0 | 0 | $+16.80 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 3 | 2 | 1 | 0 | $-9.46 |
| polymarket | Hold to the end | 11 | 11 | 0 | 0 | $+90.24 |
| polymarket | Sell if it doubles | 12 | 12 | 0 | 10 | $+95.92 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 6 | 6 | 0 | 0 | $+40.38 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 4 | 4 | 0 | 0 | $+28.58 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 2 | 2 | 0 | 0 | $+11.52 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 8, hit the target: 2, busted: 0

- Today on kalshi: $12.50 after 1 trades (active); started with $12.50, you'd have added $9.77 so far
- Today on polymarket: $10.00 after 1 trades (active); started with $10.00, you'd have added $19.55 so far
