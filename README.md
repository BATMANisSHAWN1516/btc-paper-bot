# BTC 15-minute paper-trading bot

**Simulated only. No real money, no orders, no account.** Starting bankroll $400 per venue.

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 9 | 8 | 89% | 65¢ (fair said 83¢) | $+28.96 | $428.96 |
| polymarket | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |
| kalshi-6pct | 9 | 8 | 89% | 65¢ (fair said 83¢) | $+59.76 | $459.76 |
| polymarket-6pct | 0 | 0 | 0% | 0¢ (fair said 0¢) | $+0.00 | $400.00 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-13T12:30 | kalshi | down | 4.98 | 50¢ | 63¢ | WIN | $+12.06 |
| 12-13T12:15 | kalshi | up | 3.31 | 15¢ | 81¢ | LOSS | $-13.67 |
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
| kalshi | 0c | 21 | 21 | 0 | $+61.88 |
| kalshi | 1c | 19 | 19 | 0 | $+56.42 |
| kalshi | 2c | 14 | 14 | 0 | $+50.45 |
| kalshi | 3c | 14 | 13 | 1 | $+37.40 |
| kalshi | 4c | 13 | 12 | 1 | $+33.46 |
| kalshi | 5c | 10 | 9 | 1 | $+24.08 |
| kalshi | 6c | 8 | 7 | 1 | $+21.94 |
| kalshi | 7c | 8 | 7 | 1 | $+20.87 |
| kalshi | 8c | 8 | 7 | 1 | $+19.39 |
| kalshi | 9c | 6 | 5 | 1 | $+15.07 |
| kalshi | 10c | 6 | 5 | 1 | $+12.98 |
| polymarket | 0c | 13 | 13 | 0 | $+17.27 |
| polymarket | 1c | 4 | 4 | 0 | $+9.20 |
| polymarket | 2c | 4 | 3 | 1 | $-3.60 |
| polymarket | 3c | 2 | 1 | 1 | $-10.17 |
| polymarket | 4c | 2 | 1 | 1 | $-10.53 |
| polymarket | 5c | 2 | 1 | 1 | $-10.15 |
| polymarket | 6c | 1 | 1 | 0 | $+1.51 |
| polymarket | 7c | 1 | 1 | 0 | $+1.51 |
| polymarket | 8c | 0 | 0 | 0 | $+0.00 |
| polymarket | 9c | 0 | 0 | 0 | $+0.00 |
| polymarket | 10c | 0 | 0 | 0 | $+0.00 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 25 | 22 | 88% | 85c | $+7.65 |
| kalshi | 0-2c | 18 | 18 | 100% | 87c | $+32.89 |
| kalshi | 2-4c | 10 | 10 | 100% | 83c | $+25.24 |
| kalshi | 4-6c | 9 | 9 | 100% | 80c | $+28.40 |
| kalshi | 6-8c | 4 | 4 | 100% | 74c | $+18.01 |
| kalshi | 8-10c | 6 | 5 | 83% | 76c | $+6.80 |
| kalshi | 10-15c | 5 | 5 | 100% | 71c | $+25.70 |
| kalshi | 15c+ | 2 | 1 | 50% | 48c | $-10.22 |
| polymarket | below fair (no discount) | 28 | 26 | 93% | 86c | $+25.72 |
| polymarket | 0-2c | 13 | 13 | 100% | 92c | $+16.16 |
| polymarket | 2-4c | 4 | 3 | 75% | 83c | $-4.51 |
| polymarket | 4-6c | 2 | 1 | 50% | 93c | $-11.26 |
| polymarket | 6-8c | 1 | 1 | 100% | 88c | $+1.51 |
| polymarket | 8-10c | 0 | 0 | - | - | $+0.00 |
| polymarket | 10-15c | 0 | 0 | - | - | $+0.00 |
| polymarket | 15c+ | 0 | 0 | - | - | $+0.00 |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 0, hit the target: 0, busted: 0

- Today on kalshi: $0.03 after 5 trades (active)
- Today on polymarket: $10.00 after 0 trades (active)
