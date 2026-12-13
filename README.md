# BTC 15-minute paper-trading bot

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 7 | 7 | 100% | 74¢ (fair said 86¢) | $+30.57 | $430.57 |
| polymarket | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |
| kalshi-6pct | 7 | 7 | 100% | 74¢ (fair said 86¢) | $+64.09 | $464.09 |
| polymarket-6pct | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-13T10:30 | kalshi | down | 5.98 | 81¢ | 89¢ | WIN | $+2.68 |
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
| kalshi | 0c | 17 | 17 | 0 | $+43.85 |
| kalshi | 1c | 16 | 16 | 0 | $+38.51 |
| kalshi | 2c | 11 | 11 | 0 | $+32.54 |
| kalshi | 3c | 11 | 11 | 0 | $+32.54 |
| kalshi | 4c | 10 | 10 | 0 | $+28.60 |
| kalshi | 5c | 8 | 8 | 0 | $+25.23 |
| kalshi | 6c | 6 | 6 | 0 | $+23.09 |
| kalshi | 7c | 6 | 6 | 0 | $+22.02 |
| kalshi | 8c | 6 | 6 | 0 | $+20.54 |
| kalshi | 9c | 4 | 4 | 0 | $+16.22 |
| kalshi | 10c | 4 | 4 | 0 | $+14.13 |
| polymarket | 0c | 11 | 11 | 0 | $+16.87 |
| polymarket | 1c | 3 | 3 | 0 | $+8.98 |
| polymarket | 2c | 3 | 3 | 0 | $+8.08 |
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
| kalshi | below fair (no discount) | 19 | 18 | 95% | 84c | $+27.04 |
| kalshi | 0-2c | 15 | 15 | 100% | 87c | $+26.61 |
| kalshi | 2-4c | 7 | 7 | 100% | 86c | $+13.07 |
| kalshi | 4-6c | 8 | 8 | 100% | 82c | $+22.39 |
| kalshi | 6-8c | 4 | 4 | 100% | 74c | $+18.01 |
| kalshi | 8-10c | 5 | 5 | 100% | 76c | $+18.83 |
| kalshi | 10-15c | 4 | 4 | 100% | 76c | $+14.13 |
| kalshi | 15c+ | 1 | 1 | 100% | 81c | $+2.50 |
| polymarket | below fair (no discount) | 22 | 21 | 95% | 85c | $+30.29 |
| polymarket | 0-2c | 11 | 11 | 100% | 91c | $+15.76 |
| polymarket | 2-4c | 3 | 3 | 100% | 85c | $+7.17 |
| polymarket | 4-6c | 1 | 1 | 100% | 93c | $+0.78 |
| polymarket | 6-8c | 1 | 1 | 100% | 88c | $+1.51 |
| polymarket | 8-10c | 0 | 0 | - | - | $+0.00 |
| polymarket | 10-15c | 0 | 0 | - | - | $+0.00 |
| polymarket | 15c+ | 0 | 0 | - | - | $+0.00 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 0, hit the target: 0, busted: 0

- Today on kalshi: $30.23 after 4 trades (active)
- Today on polymarket: $10.00 after 0 trades (active)
