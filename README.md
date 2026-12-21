# BTC 15-minute paper-trading bot
> **PAUSED: polymarket** since 2026-12-21T08:46:38Z (last 30 trades won 70%, needed 70% to break even). Logging only, no new buys until turned back on.
> **PAUSED: polymarket-double** since 2026-12-21T08:42:37Z (last 30 trades won 70%, needed 70% to break even). Logging only, no new buys until turned back on.
> **PAUSED: polymarket-mix** since 2026-12-21T07:46:07Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: polymarket-6pct** since 2026-12-21T07:46:07Z (down 26% from its high of $803.33). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-safe** since 2026-12-21T07:45:23Z (last 30 trades won 73%, needed 73% to break even). Logging only, no new buys until turned back on.
> **PAUSED: polymarket-calib** since 2026-12-20T11:17:32Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-calib** since 2026-12-20T10:15:22Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-mix** since 2026-12-20T05:00:22Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 41 | 32 | 78% | 69¢ (fair said 80¢) | $+91.86 | $591.86 |
| polymarket | 42 | 33 | 79% | 68¢ (fair said 79¢) | $+90.86 | $590.86 |
| kalshi-6pct | 40 | 31 | 78% | 70¢ (fair said 80¢) | $+157.16 | $657.16 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 29 | 22 | 76% | 72¢ (fair said 82¢) | $+20.28 | $520.28 |
| kalshi-double | 41 | 32 | 78% | 69¢ (fair said 80¢) | $+76.76 | $576.76 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 8 | 5 | 62% | 76¢ (fair said 85¢) | $-24.10 | $475.90 |
| kalshi-safe | 32 | 24 | 75% | 72¢ (fair said 82¢) | $+16.84 | $516.84 |
| polymarket-6pct | 36 | 27 | 75% | 68¢ (fair said 79¢) | $+98.14 | $598.14 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 32 | 25 | 78% | 70¢ (fair said 80¢) | $+51.10 | $551.10 |
| polymarket-double | 42 | 33 | 79% | 68¢ (fair said 79¢) | $+83.45 | $583.45 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 4 | 3 | 75% | 79¢ (fair said 89¢) | $-7.54 | $492.46 |
| polymarket-safe | 36 | 28 | 78% | 69¢ (fair said 80¢) | $+58.42 | $558.42 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-21T08:45 | polymarket | up | 4.49 | 82¢ | 93¢ | WIN | $+3.56 |
| 12-21T08:45 | kalshi | up | 4.5 | 79¢ | 92¢ | WIN | $+4.36 |
| 12-21T08:00 | polymarket | down | 5.97 | 65¢ | 73¢ | WIN | $+8.68 |
| 12-21T07:45 | polymarket | up | 2.42 | 70¢ | 84¢ | LOSS | $-17.87 |
| 12-21T07:45 | kalshi | up | 5.2 | 73¢ | 83¢ | LOSS | $-17.86 |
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

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 360 | 303 | 57 | $-70.93 |
| kalshi | 1c | 214 | 168 | 46 | $-66.88 |
| kalshi | 2c | 150 | 111 | 39 | $-81.88 |
| kalshi | 3c | 109 | 79 | 30 | $-57.30 |
| kalshi | 4c | 79 | 57 | 22 | $-8.51 |
| kalshi | 5c | 62 | 43 | 19 | $-12.93 |
| kalshi | 6c | 43 | 27 | 16 | $-30.48 |
| kalshi | 7c | 35 | 23 | 12 | $-3.71 |
| kalshi | 8c | 28 | 18 | 10 | $+11.60 |
| kalshi | 9c | 22 | 13 | 9 | $+0.75 |
| kalshi | 10c | 18 | 10 | 8 | $-1.10 |
| polymarket | 0c | 389 | 333 | 56 | $+73.06 |
| polymarket | 1c | 241 | 193 | 48 | $+40.70 |
| polymarket | 2c | 180 | 137 | 43 | $+1.74 |
| polymarket | 3c | 132 | 100 | 32 | $+53.91 |
| polymarket | 4c | 98 | 71 | 27 | $+25.82 |
| polymarket | 5c | 74 | 53 | 21 | $+45.75 |
| polymarket | 6c | 58 | 44 | 14 | $+116.78 |
| polymarket | 7c | 50 | 39 | 11 | $+125.49 |
| polymarket | 8c | 46 | 35 | 11 | $+111.26 |
| polymarket | 9c | 40 | 29 | 11 | $+76.28 |
| polymarket | 10c | 36 | 25 | 11 | $+63.17 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 602 | 488 | 81% | 83c | $-261.44 |
| kalshi | 0-2c | 328 | 289 | 88% | 88c | $-4.24 |
| kalshi | 2-4c | 124 | 96 | 77% | 80c | $-77.71 |
| kalshi | 4-6c | 61 | 45 | 74% | 77c | $-45.92 |
| kalshi | 6-8c | 29 | 19 | 66% | 74c | $-47.10 |
| kalshi | 8-10c | 17 | 11 | 65% | 71c | $-19.56 |
| kalshi | 10-15c | 10 | 7 | 70% | 68c | $+1.07 |
| kalshi | 15c+ | 10 | 5 | 50% | 44c | $+10.02 |
| polymarket | below fair (no discount) | 703 | 575 | 82% | 83c | $-233.36 |
| polymarket | 0-2c | 339 | 302 | 89% | 88c | $+55.44 |
| polymarket | 2-4c | 143 | 112 | 78% | 79c | $-55.15 |
| polymarket | 4-6c | 70 | 52 | 74% | 78c | $-48.70 |
| polymarket | 6-8c | 32 | 25 | 78% | 73c | $+26.64 |
| polymarket | 8-10c | 18 | 17 | 94% | 72c | $+64.48 |
| polymarket | 10-15c | 25 | 18 | 72% | 68c | $+9.56 |
| polymarket | 15c+ | 16 | 11 | 69% | 45c | $+77.49 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 41 | 32 | 9 | 0 | $+91.86 |
| kalshi | Sell if it doubles | 41 | 32 | 9 | 32 | $+76.76 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 32 | 24 | 8 | 0 | $+16.84 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 29 | 22 | 7 | 0 | $+20.28 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 8 | 5 | 3 | 0 | $-24.10 |
| polymarket | Hold to the end | 42 | 33 | 9 | 0 | $+90.86 |
| polymarket | Sell if it doubles | 42 | 33 | 9 | 31 | $+83.45 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 36 | 28 | 8 | 0 | $+58.42 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 32 | 25 | 7 | 0 | $+51.10 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 4 | 3 | 1 | 0 | $-7.54 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 57 | 29 | 51% |
| polymarket | 59 | 31 | 53% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 16, hit the target: 2, busted: 0

- Today on kalshi: $0.40 after 2 trades (active); started with $10.00, you'd have added $38.69 so far
- Today on polymarket: $0.47 after 4 trades (active); started with $10.00, you'd have added $48.86 so far
