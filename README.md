# BTC 15-minute paper-trading bot
> **PAUSED: polymarket-calib** since 2026-12-20T11:17:32Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-calib** since 2026-12-20T10:15:22Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-mix** since 2026-12-20T05:00:22Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 39 | 31 | 79% | 69¢ (fair said 80¢) | $+105.36 | $605.36 |
| polymarket | 39 | 31 | 79% | 68¢ (fair said 79¢) | $+96.49 | $596.49 |
| kalshi-6pct | 38 | 30 | 79% | 69¢ (fair said 80¢) | $+189.10 | $689.10 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 27 | 21 | 78% | 71¢ (fair said 82¢) | $+32.14 | $532.14 |
| kalshi-double | 39 | 31 | 79% | 69¢ (fair said 80¢) | $+90.69 | $590.69 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 8 | 5 | 62% | 76¢ (fair said 85¢) | $-24.10 | $475.90 |
| kalshi-safe | 31 | 24 | 77% | 72¢ (fair said 82¢) | $+32.46 | $532.46 |
| polymarket-6pct | 35 | 27 | 77% | 68¢ (fair said 79¢) | $+136.74 | $636.74 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 29 | 23 | 79% | 69¢ (fair said 80¢) | $+56.14 | $556.14 |
| polymarket-double | 39 | 31 | 79% | 68¢ (fair said 79¢) | $+89.53 | $589.53 |
| polymarket-mix | 33 | 25 | 76% | 70¢ (fair said 79¢) | $+26.11 | $526.11 |
| polymarket-real | 4 | 3 | 75% | 79¢ (fair said 89¢) | $-7.54 | $492.46 |
| polymarket-safe | 33 | 26 | 79% | 69¢ (fair said 80¢) | $+63.84 | $563.84 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-21T07:15 | polymarket | down | 4.95 | 59¢ | 71¢ | WIN | $+11.39 |
| 12-21T06:15 | polymarket | down | 5.92 | 67¢ | 77¢ | WIN | $+7.86 |
| 12-21T06:15 | kalshi | down | 5.92 | 66¢ | 75¢ | WIN | $+8.75 |
| 12-21T05:15 | polymarket | down | 3.2 | 64¢ | 72¢ | WIN | $+8.94 |
| 12-21T02:15 | polymarket | down | 4.34 | 59¢ | 67¢ | LOSS | $-17.61 |
| 12-21T02:15 | kalshi | up | 3.84 | 83¢ | 92¢ | WIN | $+3.36 |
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

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 356 | 300 | 56 | $-60.01 |
| kalshi | 1c | 212 | 167 | 45 | $-55.49 |
| kalshi | 2c | 148 | 110 | 38 | $-70.48 |
| kalshi | 3c | 107 | 78 | 29 | $-45.90 |
| kalshi | 4c | 77 | 56 | 21 | $+2.66 |
| kalshi | 5c | 60 | 42 | 18 | $-1.76 |
| kalshi | 6c | 42 | 27 | 15 | $-18.57 |
| kalshi | 7c | 34 | 23 | 11 | $+8.20 |
| kalshi | 8c | 27 | 18 | 9 | $+23.51 |
| kalshi | 9c | 21 | 13 | 8 | $+12.66 |
| kalshi | 10c | 17 | 10 | 7 | $+10.56 |
| polymarket | 0c | 384 | 329 | 55 | $+77.37 |
| polymarket | 1c | 238 | 191 | 47 | $+45.23 |
| polymarket | 2c | 177 | 135 | 42 | $+6.12 |
| polymarket | 3c | 129 | 98 | 31 | $+58.06 |
| polymarket | 4c | 95 | 69 | 26 | $+29.97 |
| polymarket | 5c | 72 | 52 | 20 | $+50.57 |
| polymarket | 6c | 56 | 43 | 13 | $+121.60 |
| polymarket | 7c | 48 | 38 | 10 | $+130.31 |
| polymarket | 8c | 44 | 34 | 10 | $+116.32 |
| polymarket | 9c | 38 | 28 | 10 | $+81.33 |
| polymarket | 10c | 34 | 24 | 10 | $+68.23 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 596 | 484 | 81% | 83c | $-245.82 |
| kalshi | 0-2c | 324 | 286 | 88% | 88c | $+6.51 |
| kalshi | 2-4c | 122 | 95 | 78% | 80c | $-66.62 |
| kalshi | 4-6c | 59 | 44 | 75% | 77c | $-34.75 |
| kalshi | 6-8c | 28 | 19 | 68% | 73c | $-35.34 |
| kalshi | 8-10c | 16 | 11 | 69% | 71c | $-7.65 |
| kalshi | 10-15c | 10 | 7 | 70% | 68c | $+1.07 |
| kalshi | 15c+ | 9 | 5 | 56% | 41c | $+21.68 |
| polymarket | below fair (no discount) | 696 | 570 | 82% | 83c | $-216.57 |
| polymarket | 0-2c | 335 | 299 | 89% | 88c | $+66.25 |
| polymarket | 2-4c | 141 | 111 | 79% | 79c | $-43.68 |
| polymarket | 4-6c | 68 | 51 | 75% | 78c | $-37.34 |
| polymarket | 6-8c | 31 | 25 | 81% | 73c | $+38.55 |
| polymarket | 8-10c | 18 | 17 | 94% | 72c | $+64.48 |
| polymarket | 10-15c | 23 | 17 | 74% | 69c | $+14.62 |
| polymarket | 15c+ | 16 | 11 | 69% | 45c | $+77.49 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 39 | 31 | 8 | 0 | $+105.36 |
| kalshi | Sell if it doubles | 39 | 31 | 8 | 31 | $+90.69 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 31 | 24 | 7 | 0 | $+32.46 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 27 | 21 | 6 | 0 | $+32.14 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 8 | 5 | 3 | 0 | $-24.10 |
| polymarket | Hold to the end | 39 | 31 | 8 | 0 | $+96.49 |
| polymarket | Sell if it doubles | 39 | 31 | 8 | 29 | $+89.53 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 33 | 26 | 7 | 0 | $+63.84 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 29 | 23 | 6 | 0 | $+56.14 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 33 | 25 | 8 | 0 | $+26.11 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 4 | 3 | 1 | 0 | $-7.54 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 56 | 29 | 52% |
| polymarket | 57 | 31 | 54% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 16, hit the target: 2, busted: 0

- Today on kalshi: $14.54 after 2 trades (active); started with $10.00, you'd have added $38.69 so far
- Today on polymarket: $36.21 after 4 trades (active); started with $10.00, you'd have added $48.86 so far
