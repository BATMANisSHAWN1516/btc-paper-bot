# BTC 15-minute paper-trading bot

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 6 | 6 | 100% | 73¢ (fair said 85¢) | $+27.89 | $427.89 |
| polymarket | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |
| kalshi-6pct | 6 | 6 | 100% | 73¢ (fair said 85¢) | $+58.18 | $458.18 |
| polymarket-6pct | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-13T09:00 | kalshi | down | 2.47 | 86¢ | 97¢ | WIN | $+1.84 |
| 12-13T08:15 | kalshi | down | 5.97 | 78¢ | 86¢ | WIN | $+3.32 |
| 12-13T08:00 | kalshi | up | 3.64 | 55¢ | 79¢ | WIN | $+9.51 |
| 12-13T06:30 | kalshi | up | 4.8 | 66¢ | 78¢ | WIN | $+5.83 |
| 12-13T06:15 | kalshi | up | 5.13 | 64¢ | 73¢ | WIN | $+6.18 |
| 12-13T05:00 | kalshi | up | 5.8 | 90¢ | 98¢ | WIN | $+1.21 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 13 | 13 | 0 | $+37.66 |
| kalshi | 1c | 12 | 12 | 0 | $+32.32 |
| kalshi | 2c | 8 | 8 | 0 | $+26.46 |
| kalshi | 3c | 8 | 8 | 0 | $+26.46 |
| kalshi | 4c | 7 | 7 | 0 | $+22.52 |
| kalshi | 5c | 7 | 7 | 0 | $+22.73 |
| kalshi | 6c | 5 | 5 | 0 | $+20.59 |
| kalshi | 7c | 5 | 5 | 0 | $+19.52 |
| kalshi | 8c | 5 | 5 | 0 | $+18.04 |
| kalshi | 9c | 3 | 3 | 0 | $+13.72 |
| kalshi | 10c | 3 | 3 | 0 | $+11.63 |
| polymarket | 0c | 8 | 8 | 0 | $+14.71 |
| polymarket | 1c | 2 | 2 | 0 | $+7.52 |
| polymarket | 2c | 2 | 2 | 0 | $+7.52 |
| polymarket | 3c | 1 | 1 | 0 | $+1.51 |
| polymarket | 4c | 1 | 1 | 0 | $+1.51 |
| polymarket | 5c | 1 | 1 | 0 | $+1.51 |
| polymarket | 6c | 1 | 1 | 0 | $+1.51 |
| polymarket | 7c | 1 | 1 | 0 | $+1.51 |
| polymarket | 8c | 0 | 0 | 0 | $+0.00 |
| polymarket | 9c | 0 | 0 | 0 | $+0.00 |
| polymarket | 10c | 0 | 0 | 0 | $+0.00 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 15 | 15 | 100% | 83c | $+35.82 |
| kalshi | 0-2c | 12 | 12 | 100% | 85c | $+25.38 |
| kalshi | 2-4c | 4 | 4 | 100% | 82c | $+9.85 |
| kalshi | 4-6c | 6 | 6 | 100% | 81c | $+18.81 |
| kalshi | 6-8c | 4 | 4 | 100% | 74c | $+18.01 |
| kalshi | 8-10c | 4 | 4 | 100% | 74c | $+16.33 |
| kalshi | 10-15c | 3 | 3 | 100% | 75c | $+11.63 |
| kalshi | 15c+ | 0 | 0 | - | - | $+0.00 |
| polymarket | below fair (no discount) | 18 | 18 | 100% | 85c | $+39.20 |
| polymarket | 0-2c | 8 | 8 | 100% | 90c | $+13.60 |
| polymarket | 2-4c | 2 | 2 | 100% | 80c | $+6.61 |
| polymarket | 4-6c | 1 | 1 | 100% | 93c | $+0.78 |
| polymarket | 6-8c | 1 | 1 | 100% | 88c | $+1.51 |
| polymarket | 8-10c | 0 | 0 | - | - | $+0.00 |
| polymarket | 10-15c | 0 | 0 | - | - | $+0.00 |
| polymarket | 15c+ | 0 | 0 | - | - | $+0.00 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 0, hit the target: 0, busted: 0

- Today on kalshi: $24.86 after 3 trades (active)
- Today on polymarket: $10.00 after 0 trades (active)
