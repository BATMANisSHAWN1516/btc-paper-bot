# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 7 | 6 | 86% | 64¢ (fair said 76¢) | $+41.60 | $541.60 |
| polymarket | 9 | 9 | 100% | 66¢ (fair said 78¢) | $+76.94 | $576.94 |
| kalshi-6pct | 7 | 6 | 86% | 64¢ (fair said 76¢) | $+84.95 | $584.95 |
| kalshi-careful | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-double | 7 | 6 | 86% | 64¢ (fair said 76¢) | $+32.50 | $532.50 |
| kalshi-mix | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-safe | 2 | 2 | 100% | 67¢ (fair said 81¢) | $+13.87 | $513.87 |
| polymarket-6pct | 9 | 9 | 100% | 66¢ (fair said 78¢) | $+166.25 | $666.25 |
| polymarket-careful | 2 | 2 | 100% | 68¢ (fair said 84¢) | $+16.70 | $516.70 |
| polymarket-double | 9 | 9 | 100% | 66¢ (fair said 78¢) | $+75.25 | $575.25 |
| polymarket-mix | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-safe | 4 | 4 | 100% | 70¢ (fair said 83¢) | $+28.14 | $528.14 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| kalshi | 0c | 125 | 105 | 20 | $-21.95 |
| kalshi | 1c | 71 | 55 | 16 | $-43.22 |
| kalshi | 2c | 49 | 36 | 13 | $-45.91 |
| kalshi | 3c | 34 | 24 | 10 | $-28.61 |
| kalshi | 4c | 24 | 19 | 5 | $+19.33 |
| kalshi | 5c | 17 | 15 | 2 | $+47.27 |
| kalshi | 6c | 12 | 10 | 2 | $+31.23 |
| kalshi | 7c | 9 | 7 | 2 | $+18.02 |
| kalshi | 8c | 8 | 6 | 2 | $+19.37 |
| kalshi | 9c | 6 | 5 | 1 | $+27.60 |
| kalshi | 10c | 5 | 4 | 1 | $+22.75 |
| polymarket | 0c | 163 | 142 | 21 | $+109.07 |
| polymarket | 1c | 100 | 82 | 18 | $+70.04 |
| polymarket | 2c | 73 | 57 | 16 | $+34.98 |
| polymarket | 3c | 51 | 40 | 11 | $+55.35 |
| polymarket | 4c | 39 | 30 | 9 | $+44.52 |
| polymarket | 5c | 32 | 25 | 7 | $+64.83 |
| polymarket | 6c | 25 | 21 | 4 | $+93.30 |
| polymarket | 7c | 24 | 21 | 3 | $+103.14 |
| polymarket | 8c | 22 | 19 | 3 | $+97.36 |
| polymarket | 9c | 20 | 17 | 3 | $+84.85 |
| polymarket | 10c | 19 | 16 | 3 | $+82.88 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 211 | 171 | 81% | 83c | $-87.53 |
| kalshi | 0-2c | 117 | 100 | 85% | 87c | $-29.21 |
| kalshi | 2-4c | 42 | 30 | 71% | 81c | $-76.63 |
| kalshi | 4-6c | 18 | 13 | 72% | 80c | $-20.96 |
| kalshi | 6-8c | 7 | 6 | 86% | 78c | $+9.74 |
| kalshi | 8-10c | 3 | 2 | 67% | 70c | $-3.38 |
| kalshi | 10-15c | 3 | 2 | 67% | 68c | $-0.96 |
| kalshi | 15c+ | 3 | 3 | 100% | 57c | $+29.89 |
| polymarket | below fair (no discount) | 290 | 239 | 82% | 83c | $-64.38 |
| polymarket | 0-2c | 140 | 124 | 89% | 87c | $+41.58 |
| polymarket | 2-4c | 56 | 44 | 79% | 80c | $-20.54 |
| polymarket | 4-6c | 26 | 19 | 73% | 80c | $-26.83 |
| polymarket | 6-8c | 12 | 10 | 83% | 74c | $+23.67 |
| polymarket | 8-10c | 5 | 5 | 100% | 73c | $+21.99 |
| polymarket | 10-15c | 12 | 10 | 83% | 68c | $+28.44 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 7 | 6 | 1 | 0 | $+41.60 |
| kalshi | Sell if it doubles | 7 | 6 | 1 | 6 | $+32.50 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 2 | 2 | 0 | 0 | $+13.87 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 0 | 0 | 0 | 0 | $+0.00 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Hold to the end | 9 | 9 | 0 | 0 | $+76.94 |
| polymarket | Sell if it doubles | 9 | 9 | 0 | 7 | $+75.25 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 4 | 4 | 0 | 0 | $+28.14 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 2 | 2 | 0 | 0 | $+16.70 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 0 | 0 | 0 | 0 | $+0.00 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 6, hit the target: 2, busted: 0

- Today on kalshi: $25.08 after 0 trades (active); started with $25.08, you'd have added $9.77 so far
- Today on polymarket: $10.00 after 0 trades (active); started with $10.00, you'd have added $14.49 so far
