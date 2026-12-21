# BTC 15-minute paper-trading bot
> **PAUSED: polymarket-calib** since 2026-12-20T11:17:32Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-calib** since 2026-12-20T10:15:22Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-mix** since 2026-12-20T05:00:22Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 37 | 29 | 78% | 69¢ (fair said 80¢) | $+93.25 | $593.25 |
| polymarket | 35 | 28 | 80% | 69¢ (fair said 79¢) | $+85.91 | $585.91 |
| kalshi-6pct | 36 | 28 | 78% | 69¢ (fair said 80¢) | $+162.13 | $662.13 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 26 | 20 | 77% | 72¢ (fair said 82¢) | $+24.69 | $524.69 |
| kalshi-double | 37 | 29 | 78% | 69¢ (fair said 80¢) | $+79.30 | $579.30 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 7 | 4 | 57% | 76¢ (fair said 85¢) | $-27.84 | $472.16 |
| kalshi-safe | 29 | 22 | 76% | 71¢ (fair said 82¢) | $+22.13 | $522.13 |
| polymarket-6pct | 33 | 26 | 79% | 68¢ (fair said 79¢) | $+152.43 | $652.43 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 26 | 20 | 77% | 70¢ (fair said 81¢) | $+29.74 | $529.74 |
| polymarket-double | 35 | 28 | 80% | 69¢ (fair said 79¢) | $+79.54 | $579.54 |
| polymarket-mix | 29 | 22 | 76% | 71¢ (fair said 80¢) | $+16.65 | $516.65 |
| polymarket-real | 4 | 3 | 75% | 79¢ (fair said 89¢) | $-7.54 | $492.46 |
| polymarket-safe | 30 | 23 | 77% | 70¢ (fair said 80¢) | $+36.71 | $536.71 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-21T01:30 | polymarket | down | 5.53 | 67¢ | 77¢ | LOSS | $-18.51 |
| 12-21T01:30 | kalshi | down | 5.54 | 67¢ | 76¢ | LOSS | $-18.51 |
| 12-21T01:15 | polymarket | down | 4.91 | 66¢ | 75¢ | WIN | $+8.75 |
| 12-21T01:15 | kalshi | down | 4.9 | 55¢ | 67¢ | WIN | $+13.84 |
| 12-21T00:45 | polymarket | down | 5.93 | 79¢ | 88¢ | WIN | $+4.36 |
| 12-21T00:30 | polymarket | down | 3.0 | 64¢ | 72¢ | LOSS | $-18.38 |
| 12-21T00:30 | kalshi | down | 3.54 | 79¢ | 88¢ | LOSS | $-18.44 |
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

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 344 | 290 | 54 | $-55.72 |
| kalshi | 1c | 204 | 161 | 43 | $-52.66 |
| kalshi | 2c | 143 | 106 | 37 | $-79.59 |
| kalshi | 3c | 104 | 75 | 29 | $-57.86 |
| kalshi | 4c | 74 | 53 | 21 | $-9.17 |
| kalshi | 5c | 57 | 39 | 18 | $-14.75 |
| kalshi | 6c | 41 | 26 | 15 | $-21.97 |
| kalshi | 7c | 34 | 23 | 11 | $+8.20 |
| kalshi | 8c | 27 | 18 | 9 | $+23.51 |
| kalshi | 9c | 21 | 13 | 8 | $+12.66 |
| kalshi | 10c | 17 | 10 | 7 | $+10.56 |
| polymarket | 0c | 373 | 319 | 54 | $+68.34 |
| polymarket | 1c | 231 | 185 | 46 | $+36.32 |
| polymarket | 2c | 171 | 130 | 41 | $-2.29 |
| polymarket | 3c | 126 | 96 | 30 | $+60.13 |
| polymarket | 4c | 92 | 67 | 25 | $+32.04 |
| polymarket | 5c | 70 | 50 | 20 | $+41.14 |
| polymarket | 6c | 54 | 41 | 13 | $+112.17 |
| polymarket | 7c | 48 | 38 | 10 | $+130.31 |
| polymarket | 8c | 44 | 34 | 10 | $+116.32 |
| polymarket | 9c | 38 | 28 | 10 | $+81.33 |
| polymarket | 10c | 34 | 24 | 10 | $+68.23 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 578 | 472 | 82% | 83c | $-205.66 |
| kalshi | 0-2c | 313 | 277 | 88% | 88c | $+16.55 |
| kalshi | 2-4c | 117 | 91 | 78% | 80c | $-73.85 |
| kalshi | 4-6c | 56 | 41 | 73% | 77c | $-46.58 |
| kalshi | 6-8c | 27 | 18 | 67% | 73c | $-38.74 |
| kalshi | 8-10c | 16 | 11 | 69% | 71c | $-7.65 |
| kalshi | 10-15c | 10 | 7 | 70% | 68c | $+1.07 |
| kalshi | 15c+ | 9 | 5 | 56% | 41c | $+21.68 |
| polymarket | below fair (no discount) | 677 | 557 | 82% | 83c | $-179.27 |
| polymarket | 0-2c | 325 | 290 | 89% | 88c | $+60.10 |
| polymarket | 2-4c | 136 | 107 | 79% | 79c | $-46.91 |
| polymarket | 4-6c | 67 | 51 | 76% | 78c | $-25.84 |
| polymarket | 6-8c | 29 | 23 | 79% | 73c | $+29.12 |
| polymarket | 8-10c | 18 | 17 | 94% | 72c | $+64.48 |
| polymarket | 10-15c | 23 | 17 | 74% | 69c | $+14.62 |
| polymarket | 15c+ | 16 | 11 | 69% | 45c | $+77.49 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 37 | 29 | 8 | 0 | $+93.25 |
| kalshi | Sell if it doubles | 37 | 29 | 8 | 29 | $+79.30 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 29 | 22 | 7 | 0 | $+22.13 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 26 | 20 | 6 | 0 | $+24.69 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 7 | 4 | 3 | 0 | $-27.84 |
| polymarket | Hold to the end | 35 | 28 | 7 | 0 | $+85.91 |
| polymarket | Sell if it doubles | 35 | 28 | 7 | 26 | $+79.54 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 30 | 23 | 7 | 0 | $+36.71 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 26 | 20 | 6 | 0 | $+29.74 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 29 | 22 | 7 | 0 | $+16.65 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 4 | 3 | 1 | 0 | $-7.54 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 53 | 27 | 51% |
| polymarket | 50 | 27 | 54% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 14, hit the target: 2, busted: 0

- Today on kalshi: $0.43 after 6 trades (active); started with $10.00, you'd have added $29.12 so far
- Today on polymarket: $0.45 after 4 trades (active); started with $10.00, you'd have added $39.31 so far
