# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 6 | 5 | 83% | 68¢ (fair said 79¢) | $+17.46 | $517.46 |
| polymarket | 6 | 6 | 100% | 67¢ (fair said 78¢) | $+43.54 | $543.54 |
| kalshi-6pct | 6 | 5 | 83% | 68¢ (fair said 79¢) | $+34.26 | $534.26 |
| kalshi-double | 6 | 5 | 83% | 68¢ (fair said 79¢) | $+16.81 | $516.81 |
| kalshi-safe | 2 | 2 | 100% | 67¢ (fair said 81¢) | $+13.87 | $513.87 |
| polymarket-6pct | 6 | 6 | 100% | 67¢ (fair said 78¢) | $+91.61 | $591.61 |
| polymarket-double | 6 | 6 | 100% | 67¢ (fair said 78¢) | $+42.05 | $542.05 |
| polymarket-safe | 2 | 2 | 100% | 71¢ (fair said 82¢) | $+11.44 | $511.44 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| kalshi | 0c | 66 | 53 | 13 | $-45.18 |
| kalshi | 1c | 44 | 32 | 12 | $-74.03 |
| kalshi | 2c | 32 | 22 | 10 | $-60.71 |
| kalshi | 3c | 24 | 16 | 8 | $-42.19 |
| kalshi | 4c | 18 | 13 | 5 | $-12.12 |
| kalshi | 5c | 13 | 11 | 2 | $+18.41 |
| kalshi | 6c | 9 | 7 | 2 | $+5.01 |
| kalshi | 7c | 7 | 5 | 2 | $-2.02 |
| kalshi | 8c | 7 | 5 | 2 | $+0.67 |
| kalshi | 9c | 5 | 4 | 1 | $+8.90 |
| kalshi | 10c | 4 | 3 | 1 | $+4.05 |
| polymarket | 0c | 105 | 90 | 15 | $+39.64 |
| polymarket | 1c | 68 | 55 | 13 | $+25.39 |
| polymarket | 2c | 51 | 39 | 12 | $+5.99 |
| polymarket | 3c | 38 | 28 | 10 | $+12.46 |
| polymarket | 4c | 32 | 24 | 8 | $+22.48 |
| polymarket | 5c | 27 | 20 | 7 | $+30.77 |
| polymarket | 6c | 22 | 18 | 4 | $+66.93 |
| polymarket | 7c | 21 | 18 | 3 | $+79.00 |
| polymarket | 8c | 19 | 16 | 3 | $+73.22 |
| polymarket | 9c | 17 | 14 | 3 | $+60.71 |
| polymarket | 10c | 16 | 13 | 3 | $+58.74 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 87 | 69 | 79% | 83c | $-51.33 |
| kalshi | 0-2c | 61 | 51 | 84% | 86c | $-21.26 |
| kalshi | 2-4c | 27 | 18 | 67% | 81c | $-65.71 |
| kalshi | 4-6c | 14 | 9 | 64% | 77c | $-26.64 |
| kalshi | 6-8c | 5 | 4 | 80% | 78c | $+2.22 |
| kalshi | 8-10c | 3 | 2 | 67% | 70c | $-3.38 |
| kalshi | 10-15c | 3 | 2 | 67% | 68c | $-0.96 |
| kalshi | 15c+ | 2 | 2 | 100% | 66c | $+11.19 |
| polymarket | below fair (no discount) | 168 | 139 | 83% | 83c | $-18.92 |
| polymarket | 0-2c | 89 | 78 | 88% | 88c | $+1.12 |
| polymarket | 2-4c | 37 | 28 | 76% | 82c | $-35.28 |
| polymarket | 4-6c | 20 | 14 | 70% | 82c | $-37.15 |
| polymarket | 6-8c | 10 | 8 | 80% | 76c | $+8.87 |
| polymarket | 8-10c | 5 | 5 | 100% | 73c | $+21.99 |
| polymarket | 10-15c | 10 | 8 | 80% | 68c | $+15.87 |
| polymarket | 15c+ | 9 | 8 | 89% | 54c | $+67.80 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 6 | 5 | 1 | 0 | $+17.46 |
| kalshi | Sell if it doubles | 6 | 5 | 1 | 5 | $+16.81 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 2 | 2 | 0 | 0 | $+13.87 |
| polymarket | Hold to the end | 6 | 6 | 0 | 0 | $+43.54 |
| polymarket | Sell if it doubles | 6 | 6 | 0 | 6 | $+42.05 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 2 | 2 | 0 | 0 | $+11.44 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 4, hit the target: 1, busted: 0

- Today on kalshi: $10.00 after 0 trades (active); started with $10.00, you'd have added $9.77 so far
- Today on polymarket: $10.00 after 0 trades (active); started with $10.00, you'd have added $7.93 so far
