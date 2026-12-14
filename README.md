# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-6pct | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| kalshi-double | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-6pct | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |
| polymarket-double | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $500.00 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 28 | 22 | 6 | $-26.73 |
| kalshi | 1c | 20 | 14 | 6 | $-49.87 |
| kalshi | 2c | 12 | 8 | 4 | $-29.20 |
| kalshi | 3c | 9 | 6 | 3 | $-20.34 |
| kalshi | 4c | 7 | 5 | 2 | $-5.14 |
| kalshi | 5c | 5 | 4 | 1 | $+1.56 |
| kalshi | 6c | 3 | 2 | 1 | $-5.60 |
| kalshi | 7c | 2 | 1 | 1 | $-6.78 |
| kalshi | 8c | 2 | 1 | 1 | $-7.30 |
| kalshi | 9c | 2 | 1 | 1 | $-7.30 |
| kalshi | 10c | 1 | 0 | 1 | $-12.15 |
| polymarket | 0c | 71 | 60 | 11 | $+17.65 |
| polymarket | 1c | 44 | 35 | 9 | $+15.11 |
| polymarket | 2c | 33 | 25 | 8 | $+9.53 |
| polymarket | 3c | 23 | 17 | 6 | $+20.16 |
| polymarket | 4c | 19 | 14 | 5 | $+23.51 |
| polymarket | 5c | 17 | 13 | 4 | $+33.18 |
| polymarket | 6c | 14 | 11 | 3 | $+41.54 |
| polymarket | 7c | 14 | 11 | 3 | $+41.54 |
| polymarket | 8c | 13 | 10 | 3 | $+39.40 |
| polymarket | 9c | 12 | 9 | 3 | $+34.55 |
| polymarket | 10c | 11 | 8 | 3 | $+32.58 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 32 | 25 | 78% | 84c | $-31.55 |
| kalshi | 0-2c | 28 | 22 | 79% | 84c | $-28.13 |
| kalshi | 2-4c | 11 | 7 | 64% | 85c | $-34.50 |
| kalshi | 4-6c | 6 | 4 | 67% | 73c | $-7.24 |
| kalshi | 6-8c | 3 | 2 | 67% | 81c | $-5.60 |
| kalshi | 8-10c | 1 | 1 | 100% | 70c | $+4.85 |
| kalshi | 10-15c | 1 | 0 | 0% | 70c | $-12.15 |
| kalshi | 15c+ | 0 | 0 | - | - | $+0.00 |
| polymarket | below fair (no discount) | 112 | 94 | 84% | 83c | $-2.98 |
| polymarket | 0-2c | 60 | 52 | 87% | 89c | $-16.89 |
| polymarket | 2-4c | 24 | 18 | 75% | 82c | $-30.78 |
| polymarket | 4-6c | 11 | 8 | 73% | 82c | $-17.31 |
| polymarket | 6-8c | 4 | 3 | 75% | 79c | $-2.34 |
| polymarket | 8-10c | 4 | 4 | 100% | 76c | $+14.33 |
| polymarket | 10-15c | 5 | 3 | 60% | 67c | $-10.29 |
| polymarket | 15c+ | 9 | 8 | 89% | 54c | $+67.80 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 0 | 0 | 0 | 0 | $+0.00 |
| kalshi | Sell if it doubles | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Hold to the end | 0 | 0 | 0 | 0 | $+0.00 |
| polymarket | Sell if it doubles | 0 | 0 | 0 | 0 | $+0.00 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 2, hit the target: 1, busted: 0

- Today on kalshi: $4.06 after 3 trades (active); started with $20.51, you'd have added $0.00 so far
- Today on polymarket: $1.94 after 5 trades (active); started with $10.00, you'd have added $4.07 so far
