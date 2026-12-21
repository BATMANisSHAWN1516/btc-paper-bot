# BTC 15-minute paper-trading bot
> **PAUSED: polymarket-calib** since 2026-12-20T11:17:32Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-calib** since 2026-12-20T10:15:22Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-mix** since 2026-12-20T05:00:22Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 34 | 28 | 82% | 69¢ (fair said 80¢) | $+116.36 | $616.36 |
| polymarket | 31 | 26 | 84% | 68¢ (fair said 80¢) | $+109.69 | $609.69 |
| kalshi-6pct | 34 | 28 | 82% | 69¢ (fair said 80¢) | $+250.22 | $750.22 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 25 | 20 | 80% | 72¢ (fair said 82¢) | $+41.15 | $541.15 |
| kalshi-double | 34 | 28 | 82% | 69¢ (fair said 80¢) | $+101.49 | $601.49 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 7 | 4 | 57% | 76¢ (fair said 85¢) | $-27.84 | $472.16 |
| kalshi-safe | 27 | 22 | 81% | 71¢ (fair said 82¢) | $+55.43 | $555.43 |
| polymarket-6pct | 31 | 26 | 84% | 68¢ (fair said 80¢) | $+240.21 | $740.21 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 23 | 18 | 78% | 70¢ (fair said 81¢) | $+34.46 | $534.46 |
| polymarket-double | 31 | 26 | 84% | 68¢ (fair said 80¢) | $+103.48 | $603.48 |
| polymarket-mix | 25 | 20 | 80% | 71¢ (fair said 81¢) | $+40.92 | $540.92 |
| polymarket-real | 3 | 3 | 100% | 84¢ (fair said 95¢) | $+7.78 | $507.78 |
| polymarket-safe | 26 | 21 | 81% | 70¢ (fair said 81¢) | $+58.49 | $558.49 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-20T20:15 | kalshi | up | 5.68 | 76¢ | 84¢ | WIN | $+5.45 |
| 12-20T20:00 | polymarket | up | 4.93 | 68¢ | 79¢ | LOSS | $-18.78 |
| 12-20T20:00 | kalshi | up | 5.36 | 71¢ | 80¢ | LOSS | $-18.84 |
| 12-20T18:15 | kalshi | up | 4.92 | 70¢ | 80¢ | WIN | $+7.41 |
| 12-20T17:30 | polymarket | up | 2.27 | 58¢ | 71¢ | WIN | $+12.49 |
| 12-20T11:45 | polymarket | up | 5.65 | 64¢ | 72¢ | WIN | $+9.62 |
| 12-20T11:45 | kalshi | up | 3.58 | 70¢ | 82¢ | WIN | $+7.41 |
| 12-20T10:15 | kalshi | down | 5.11 | 82¢ | 95¢ | WIN | $+3.73 |
| 12-20T10:15 | polymarket | down | 5.12 | 79¢ | 95¢ | WIN | $+4.36 |
| 12-20T05:00 | polymarket | up | 5.53 | 64¢ | 78¢ | LOSS | $-19.03 |
| 12-20T05:00 | kalshi | up | 5.73 | 71¢ | 80¢ | LOSS | $-18.84 |
| 12-20T01:15 | polymarket | up | 3.03 | 74¢ | 82¢ | WIN | $+5.91 |
| 12-20T01:15 | kalshi | up | 5.49 | 70¢ | 79¢ | WIN | $+7.41 |
| 12-19T22:45 | polymarket | down | 2.64 | 81¢ | 96¢ | LOSS | $-18.88 |
| 12-19T22:45 | kalshi | down | 2.64 | 86¢ | 95¢ | LOSS | $-19.11 |
| 12-19T16:15 | polymarket | down | 3.24 | 84¢ | 94¢ | WIN | $+3.29 |
| 12-19T16:15 | kalshi | down | 3.15 | 82¢ | 94¢ | WIN | $+3.90 |
| 12-19T15:45 | polymarket | up | 5.78 | 69¢ | 79¢ | WIN | $+7.96 |
| 12-19T15:45 | kalshi | up | 5.78 | 69¢ | 82¢ | WIN | $+7.96 |
| 12-19T15:30 | polymarket | up | 5.13 | 68¢ | 77¢ | WIN | $+8.22 |
| 12-19T15:30 | kalshi | up | 5.13 | 68¢ | 80¢ | WIN | $+8.22 |
| 12-19T15:15 | polymarket | up | 3.76 | 74¢ | 84¢ | WIN | $+5.91 |
| 12-19T15:15 | kalshi | up | 4.97 | 79¢ | 88¢ | WIN | $+4.56 |
| 12-19T08:15 | polymarket | up | 4.34 | 88¢ | 98¢ | WIN | $+2.25 |
| 12-19T08:15 | kalshi | up | 4.34 | 89¢ | 98¢ | WIN | $+2.06 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 337 | 285 | 52 | $-50.06 |
| kalshi | 1c | 197 | 156 | 41 | $-47.00 |
| kalshi | 2c | 136 | 101 | 35 | $-69.10 |
| kalshi | 3c | 97 | 70 | 27 | $-46.54 |
| kalshi | 4c | 69 | 50 | 19 | $+4.56 |
| kalshi | 5c | 54 | 38 | 16 | $+7.56 |
| kalshi | 6c | 39 | 25 | 14 | $-14.34 |
| kalshi | 7c | 33 | 23 | 10 | $+20.23 |
| kalshi | 8c | 26 | 18 | 8 | $+35.54 |
| kalshi | 9c | 20 | 13 | 7 | $+24.76 |
| kalshi | 10c | 16 | 10 | 6 | $+22.90 |
| polymarket | 0c | 366 | 314 | 52 | $+80.39 |
| polymarket | 1c | 224 | 180 | 44 | $+48.68 |
| polymarket | 2c | 164 | 125 | 39 | $+10.07 |
| polymarket | 3c | 121 | 93 | 28 | $+79.21 |
| polymarket | 4c | 88 | 65 | 23 | $+51.92 |
| polymarket | 5c | 66 | 48 | 18 | $+60.62 |
| polymarket | 6c | 53 | 41 | 12 | $+123.83 |
| polymarket | 7c | 47 | 38 | 9 | $+142.65 |
| polymarket | 8c | 43 | 34 | 9 | $+128.66 |
| polymarket | 9c | 37 | 28 | 9 | $+93.67 |
| polymarket | 10c | 33 | 24 | 9 | $+80.57 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 573 | 468 | 82% | 83c | $-203.05 |
| kalshi | 0-2c | 308 | 272 | 88% | 88c | $+2.52 |
| kalshi | 2-4c | 111 | 87 | 78% | 80c | $-56.10 |
| kalshi | 4-6c | 51 | 38 | 75% | 77c | $-32.84 |
| kalshi | 6-8c | 25 | 17 | 68% | 74c | $-30.97 |
| kalshi | 8-10c | 15 | 11 | 73% | 71c | $+4.38 |
| kalshi | 10-15c | 9 | 7 | 78% | 68c | $+13.41 |
| kalshi | 15c+ | 9 | 5 | 56% | 41c | $+21.68 |
| polymarket | below fair (no discount) | 671 | 552 | 82% | 83c | $-181.39 |
| polymarket | 0-2c | 320 | 286 | 89% | 88c | $+66.39 |
| polymarket | 2-4c | 129 | 102 | 79% | 79c | $-34.01 |
| polymarket | 4-6c | 63 | 49 | 78% | 78c | $-5.96 |
| polymarket | 6-8c | 28 | 23 | 82% | 74c | $+40.78 |
| polymarket | 8-10c | 18 | 17 | 94% | 72c | $+64.48 |
| polymarket | 10-15c | 22 | 17 | 77% | 69c | $+26.96 |
| polymarket | 15c+ | 16 | 11 | 69% | 45c | $+77.49 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 34 | 28 | 6 | 0 | $+116.36 |
| kalshi | Sell if it doubles | 34 | 28 | 6 | 28 | $+101.49 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 27 | 22 | 5 | 0 | $+55.43 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 25 | 20 | 5 | 0 | $+41.15 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 7 | 4 | 3 | 0 | $-27.84 |
| polymarket | Hold to the end | 31 | 26 | 5 | 0 | $+109.69 |
| polymarket | Sell if it doubles | 31 | 26 | 5 | 24 | $+103.48 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 26 | 21 | 5 | 0 | $+58.49 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 23 | 18 | 5 | 0 | $+34.46 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 25 | 20 | 5 | 0 | $+40.92 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 3 | 3 | 0 | 0 | $+7.78 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 50 | 24 | 48% |
| polymarket | 44 | 23 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 14, hit the target: 2, busted: 0

- Today on kalshi: $0.69 after 4 trades (active); started with $10.00, you'd have added $29.12 so far
- Today on polymarket: $0.45 after 4 trades (active); started with $10.00, you'd have added $39.31 so far
