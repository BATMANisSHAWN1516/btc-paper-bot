# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 1 | 0 | 0% | 66¢ (fair said 75¢) | $-14.87 | $485.13 |
| polymarket | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-6pct | 1 | 0 | 0% | 66¢ (fair said 75¢) | $-30.41 | $469.59 |
| kalshi-double | 1 | 0 | 0% | 66¢ (fair said 75¢) | $-14.87 | $485.13 |
| polymarket-6pct | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-double | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-14T14:45 | kalshi | up | 3.86 | 66¢ | 75¢ | LOSS | $-14.87 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 30 | 23 | 7 | $-33.09 |
| kalshi | 1c | 21 | 14 | 7 | $-61.41 |
| kalshi | 2c | 13 | 8 | 5 | $-40.74 |
| kalshi | 3c | 10 | 6 | 4 | $-31.88 |
| kalshi | 4c | 8 | 5 | 3 | $-16.68 |
| kalshi | 5c | 6 | 4 | 2 | $-9.98 |
| kalshi | 6c | 4 | 2 | 2 | $-17.77 |
| kalshi | 7c | 3 | 1 | 2 | $-18.95 |
| kalshi | 8c | 3 | 1 | 2 | $-19.47 |
| kalshi | 9c | 2 | 1 | 1 | $-7.30 |
| kalshi | 10c | 1 | 0 | 1 | $-12.15 |
| polymarket | 0c | 73 | 61 | 12 | $+11.41 |
| polymarket | 1c | 46 | 36 | 10 | $+8.87 |
| polymarket | 2c | 34 | 25 | 9 | $-1.89 |
| polymarket | 3c | 24 | 17 | 7 | $+8.74 |
| polymarket | 4c | 20 | 14 | 6 | $+12.09 |
| polymarket | 5c | 18 | 13 | 5 | $+21.76 |
| polymarket | 6c | 15 | 11 | 4 | $+30.12 |
| polymarket | 7c | 14 | 11 | 3 | $+41.54 |
| polymarket | 8c | 13 | 10 | 3 | $+39.40 |
| polymarket | 9c | 12 | 9 | 3 | $+34.55 |
| polymarket | 10c | 11 | 8 | 3 | $+32.58 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 34 | 26 | 76% | 83c | $-39.36 |
| kalshi | 0-2c | 30 | 23 | 77% | 84c | $-34.34 |
| kalshi | 2-4c | 12 | 7 | 58% | 85c | $-45.74 |
| kalshi | 4-6c | 7 | 4 | 57% | 75c | $-18.78 |
| kalshi | 6-8c | 3 | 2 | 67% | 81c | $-5.60 |
| kalshi | 8-10c | 2 | 1 | 50% | 68c | $-7.32 |
| kalshi | 10-15c | 1 | 0 | 0% | 70c | $-12.15 |
| kalshi | 15c+ | 0 | 0 | - | - | $+0.00 |
| polymarket | below fair (no discount) | 114 | 95 | 83% | 83c | $-10.64 |
| polymarket | 0-2c | 62 | 53 | 85% | 88c | $-23.15 |
| polymarket | 2-4c | 25 | 18 | 72% | 83c | $-42.11 |
| polymarket | 4-6c | 12 | 8 | 67% | 83c | $-28.97 |
| polymarket | 6-8c | 5 | 3 | 60% | 81c | $-13.76 |
| polymarket | 8-10c | 4 | 4 | 100% | 76c | $+14.33 |
| polymarket | 10-15c | 5 | 3 | 60% | 67c | $-10.29 |
| polymarket | 15c+ | 9 | 8 | 89% | 54c | $+67.80 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 1 | 0 | 1 | 0 | $-14.87 |
| kalshi | Sell if it doubles | 1 | 0 | 1 | 0 | $-14.87 |
| polymarket | Hold to the end | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Sell if it doubles | 0 | 0 | 0 | 0 | $+0.00 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 2, hit the target: 1, busted: 0

- Today on kalshi: $0.23 after 4 trades (active); started with $20.51, you'd have added $0.00 so far
- Today on polymarket: $1.94 after 6 trades (active); started with $10.00, you'd have added $4.07 so far
