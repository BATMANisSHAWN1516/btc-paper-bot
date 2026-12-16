# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 8 | 7 | 88% | 66¢ (fair said 77¢) | $+45.37 | $545.37 |
| polymarket | 10 | 10 | 100% | 67¢ (fair said 79¢) | $+80.70 | $580.70 |
| kalshi-6pct | 8 | 7 | 88% | 66¢ (fair said 77¢) | $+93.06 | $593.06 |
| kalshi-careful | 1 | 1 | 100% | 80¢ (fair said 88¢) | $+3.39 | $503.39 |
| kalshi-double | 8 | 7 | 88% | 66¢ (fair said 77¢) | $+35.98 | $535.98 |
| kalshi-mix | 1 | 1 | 100% | 81¢ (fair said 86¢) | $+3.22 | $503.22 |
| kalshi-safe | 3 | 3 | 100% | 71¢ (fair said 83¢) | $+17.45 | $517.45 |
| polymarket-6pct | 10 | 10 | 100% | 67¢ (fair said 79¢) | $+175.03 | $675.03 |
| polymarket-careful | 3 | 3 | 100% | 72¢ (fair said 86¢) | $+20.10 | $520.10 |
| polymarket-double | 10 | 10 | 100% | 67¢ (fair said 79¢) | $+78.78 | $578.78 |
| polymarket-mix | 1 | 1 | 100% | 80¢ (fair said 87¢) | $+3.39 | $503.39 |
| polymarket-safe | 5 | 5 | 100% | 72¢ (fair said 84¢) | $+31.54 | $531.54 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| kalshi | 0c | 131 | 109 | 22 | $-30.26 |
| kalshi | 1c | 73 | 56 | 17 | $-53.06 |
| kalshi | 2c | 50 | 37 | 13 | $-43.41 |
| kalshi | 3c | 35 | 25 | 10 | $-26.11 |
| kalshi | 4c | 25 | 20 | 5 | $+21.83 |
| kalshi | 5c | 18 | 16 | 2 | $+49.77 |
| kalshi | 6c | 12 | 10 | 2 | $+31.23 |
| kalshi | 7c | 9 | 7 | 2 | $+18.02 |
| kalshi | 8c | 8 | 6 | 2 | $+19.37 |
| kalshi | 9c | 6 | 5 | 1 | $+27.60 |
| kalshi | 10c | 5 | 4 | 1 | $+22.75 |
| polymarket | 0c | 169 | 147 | 22 | $+122.04 |
| polymarket | 1c | 105 | 86 | 19 | $+83.16 |
| polymarket | 2c | 78 | 61 | 17 | $+43.11 |
| polymarket | 3c | 55 | 43 | 12 | $+55.62 |
| polymarket | 4c | 41 | 32 | 9 | $+54.82 |
| polymarket | 5c | 33 | 26 | 7 | $+67.47 |
| polymarket | 6c | 26 | 22 | 4 | $+95.94 |
| polymarket | 7c | 25 | 22 | 3 | $+105.78 |
| polymarket | 8c | 23 | 20 | 3 | $+99.86 |
| polymarket | 9c | 20 | 17 | 3 | $+84.85 |
| polymarket | 10c | 19 | 16 | 3 | $+82.88 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 224 | 179 | 80% | 83c | $-122.99 |
| kalshi | 0-2c | 123 | 104 | 85% | 86c | $-37.66 |
| kalshi | 2-4c | 43 | 31 | 72% | 81c | $-72.69 |
| kalshi | 4-6c | 19 | 14 | 74% | 80c | $-18.46 |
| kalshi | 6-8c | 7 | 6 | 86% | 78c | $+9.74 |
| kalshi | 8-10c | 3 | 2 | 67% | 70c | $-3.38 |
| kalshi | 10-15c | 3 | 2 | 67% | 68c | $-0.96 |
| kalshi | 15c+ | 3 | 3 | 100% | 57c | $+29.89 |
| polymarket | below fair (no discount) | 303 | 247 | 82% | 83c | $-104.91 |
| polymarket | 0-2c | 146 | 129 | 88% | 86c | $+51.75 |
| polymarket | 2-4c | 60 | 47 | 78% | 79c | $-20.21 |
| polymarket | 4-6c | 28 | 21 | 75% | 79c | $-16.80 |
| polymarket | 6-8c | 13 | 11 | 85% | 74c | $+26.31 |
| polymarket | 8-10c | 6 | 6 | 100% | 74c | $+24.49 |
| polymarket | 10-15c | 12 | 10 | 83% | 68c | $+28.44 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 8 | 7 | 1 | 0 | $+45.37 |
| kalshi | Sell if it doubles | 8 | 7 | 1 | 7 | $+35.98 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 3 | 3 | 0 | 0 | $+17.45 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 1 | 1 | 0 | 0 | $+3.39 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 1 | 1 | 0 | 0 | $+3.22 |
| polymarket | Hold to the end | 10 | 10 | 0 | 0 | $+80.70 |
| polymarket | Sell if it doubles | 10 | 10 | 0 | 8 | $+78.78 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 5 | 5 | 0 | 0 | $+31.54 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 3 | 3 | 0 | 0 | $+20.10 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 1 | 1 | 0 | 0 | $+3.39 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 6, hit the target: 2, busted: 0

- Today on kalshi: $30.74 after 1 trades (active); started with $25.08, you'd have added $9.77 so far
- Today on polymarket: $12.15 after 1 trades (active); started with $10.00, you'd have added $14.49 so far
