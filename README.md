# BTC 15-minute paper-trading bot
> **PAUSED: polymarket-calib** since 2026-12-20T11:17:32Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-calib** since 2026-12-20T10:15:22Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-mix** since 2026-12-20T05:00:22Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 33 | 27 | 82% | 69¢ (fair said 80¢) | $+110.91 | $610.91 |
| polymarket | 31 | 26 | 84% | 68¢ (fair said 80¢) | $+109.69 | $609.69 |
| kalshi-6pct | 33 | 27 | 82% | 69¢ (fair said 80¢) | $+237.05 | $737.05 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 24 | 19 | 79% | 72¢ (fair said 82¢) | $+36.38 | $536.38 |
| kalshi-double | 33 | 27 | 82% | 69¢ (fair said 80¢) | $+96.42 | $596.42 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 6 | 3 | 50% | 76¢ (fair said 85¢) | $-32.10 | $467.90 |
| kalshi-safe | 26 | 21 | 81% | 71¢ (fair said 82¢) | $+50.66 | $550.66 |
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
| 12-19T07:45 | polymarket | up | 5.97 | 64¢ | 73¢ | LOSS | $-19.03 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 331 | 279 | 52 | $-55.19 |
| kalshi | 1c | 193 | 152 | 41 | $-51.41 |
| kalshi | 2c | 132 | 97 | 35 | $-73.51 |
| kalshi | 3c | 93 | 66 | 27 | $-50.95 |
| kalshi | 4c | 67 | 48 | 19 | $+1.54 |
| kalshi | 5c | 53 | 37 | 16 | $+5.06 |
| kalshi | 6c | 38 | 24 | 14 | $-16.71 |
| kalshi | 7c | 32 | 22 | 10 | $+17.86 |
| kalshi | 8c | 26 | 18 | 8 | $+35.54 |
| kalshi | 9c | 20 | 13 | 7 | $+24.76 |
| kalshi | 10c | 16 | 10 | 6 | $+22.90 |
| polymarket | 0c | 357 | 305 | 52 | $+71.93 |
| polymarket | 1c | 219 | 175 | 44 | $+41.24 |
| polymarket | 2c | 159 | 120 | 39 | $+2.37 |
| polymarket | 3c | 119 | 91 | 28 | $+76.27 |
| polymarket | 4c | 86 | 63 | 23 | $+49.24 |
| polymarket | 5c | 65 | 47 | 18 | $+57.98 |
| polymarket | 6c | 53 | 41 | 12 | $+123.83 |
| polymarket | 7c | 47 | 38 | 9 | $+142.65 |
| polymarket | 8c | 43 | 34 | 9 | $+128.66 |
| polymarket | 9c | 37 | 28 | 9 | $+93.67 |
| polymarket | 10c | 33 | 24 | 9 | $+80.57 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 559 | 455 | 81% | 83c | $-213.12 |
| kalshi | 0-2c | 303 | 267 | 88% | 88c | $+0.46 |
| kalshi | 2-4c | 107 | 83 | 78% | 79c | $-60.35 |
| kalshi | 4-6c | 49 | 36 | 73% | 77c | $-35.87 |
| kalshi | 6-8c | 24 | 16 | 67% | 73c | $-33.34 |
| kalshi | 8-10c | 15 | 11 | 73% | 71c | $+4.38 |
| kalshi | 10-15c | 9 | 7 | 78% | 68c | $+13.41 |
| kalshi | 15c+ | 9 | 5 | 56% | 41c | $+21.68 |
| polymarket | below fair (no discount) | 657 | 539 | 82% | 83c | $-191.68 |
| polymarket | 0-2c | 312 | 278 | 89% | 87c | $+61.29 |
| polymarket | 2-4c | 124 | 97 | 78% | 79c | $-41.53 |
| polymarket | 4-6c | 61 | 47 | 77% | 77c | $-8.64 |
| polymarket | 6-8c | 28 | 23 | 82% | 74c | $+40.78 |
| polymarket | 8-10c | 18 | 17 | 94% | 72c | $+64.48 |
| polymarket | 10-15c | 22 | 17 | 77% | 69c | $+26.96 |
| polymarket | 15c+ | 16 | 11 | 69% | 45c | $+77.49 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 33 | 27 | 6 | 0 | $+110.91 |
| kalshi | Sell if it doubles | 33 | 27 | 6 | 27 | $+96.42 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 26 | 21 | 5 | 0 | $+50.66 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 24 | 19 | 5 | 0 | $+36.38 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 6 | 3 | 3 | 0 | $-32.10 |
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
| kalshi | 49 | 24 | 49% |
| polymarket | 44 | 23 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 14, hit the target: 2, busted: 0

- Today on kalshi: $0.69 after 4 trades (active); started with $10.00, you'd have added $29.12 so far
- Today on polymarket: $0.45 after 4 trades (active); started with $10.00, you'd have added $39.31 so far
