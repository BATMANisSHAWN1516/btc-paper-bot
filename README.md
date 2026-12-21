# BTC 15-minute paper-trading bot
> **PAUSED: polymarket-careful** since 2026-12-21T14:30:33Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> **PAUSED: polymarket-safe** since 2026-12-21T11:35:01Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-careful** since 2026-12-21T11:30:21Z (last 30 trades won 73%, needed 74% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-double** since 2026-12-21T11:30:21Z (last 30 trades won 70%, needed 73% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-6pct** since 2026-12-21T11:30:21Z (last 30 trades won 70%, needed 74% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi** since 2026-12-21T11:30:21Z (last 30 trades won 70%, needed 73% to break even). Logging only, no new buys until turned back on.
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
| kalshi | 42 | 32 | 76% | 70¢ (fair said 81¢) | $+74.64 | $574.64 |
| polymarket | 42 | 33 | 79% | 68¢ (fair said 79¢) | $+90.86 | $590.86 |
| kalshi-6pct | 41 | 31 | 76% | 70¢ (fair said 81¢) | $+118.18 | $618.18 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 30 | 22 | 73% | 72¢ (fair said 83¢) | $+4.87 | $504.87 |
| kalshi-double | 42 | 32 | 76% | 70¢ (fair said 81¢) | $+59.54 | $559.54 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 8 | 5 | 62% | 76¢ (fair said 85¢) | $-24.10 | $475.90 |
| kalshi-safe | 32 | 24 | 75% | 72¢ (fair said 82¢) | $+16.84 | $516.84 |
| polymarket-6pct | 36 | 27 | 75% | 68¢ (fair said 79¢) | $+98.14 | $598.14 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 35 | 26 | 74% | 70¢ (fair said 81¢) | $+27.05 | $527.05 |
| polymarket-double | 42 | 33 | 79% | 68¢ (fair said 79¢) | $+83.45 | $583.45 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 5 | 4 | 80% | 75¢ (fair said 85¢) | $+1.65 | $501.65 |
| polymarket-safe | 37 | 28 | 76% | 70¢ (fair said 80¢) | $+42.36 | $542.36 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-21T11:30 | kalshi | up | 3.32 | 90¢ | 98¢ | LOSS | $-17.22 |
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

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 372 | 312 | 60 | $-75.02 |
| kalshi | 1c | 223 | 174 | 49 | $-76.31 |
| kalshi | 2c | 157 | 115 | 42 | $-98.41 |
| kalshi | 3c | 116 | 83 | 33 | $-73.15 |
| kalshi | 4c | 85 | 60 | 25 | $-26.00 |
| kalshi | 5c | 66 | 45 | 21 | $-24.37 |
| kalshi | 6c | 45 | 28 | 17 | $-33.56 |
| kalshi | 7c | 37 | 24 | 13 | $-6.79 |
| kalshi | 8c | 29 | 18 | 11 | $-0.35 |
| kalshi | 9c | 23 | 13 | 10 | $-11.20 |
| kalshi | 10c | 18 | 10 | 8 | $-1.10 |
| polymarket | 0c | 399 | 339 | 60 | $+44.87 |
| polymarket | 1c | 250 | 198 | 52 | $+12.12 |
| polymarket | 2c | 189 | 142 | 47 | $-29.35 |
| polymarket | 3c | 140 | 104 | 36 | $+21.95 |
| polymarket | 4c | 102 | 74 | 28 | $+36.13 |
| polymarket | 5c | 77 | 55 | 22 | $+52.95 |
| polymarket | 6c | 60 | 46 | 14 | $+135.07 |
| polymarket | 7c | 52 | 41 | 11 | $+140.21 |
| polymarket | 8c | 47 | 36 | 11 | $+121.89 |
| polymarket | 9c | 41 | 30 | 11 | $+86.91 |
| polymarket | 10c | 37 | 26 | 11 | $+73.80 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 622 | 505 | 81% | 83c | $-256.52 |
| kalshi | 0-2c | 339 | 299 | 88% | 88c | $+5.61 |
| kalshi | 2-4c | 128 | 99 | 77% | 80c | $-73.12 |
| kalshi | 4-6c | 65 | 47 | 72% | 77c | $-60.33 |
| kalshi | 6-8c | 30 | 20 | 67% | 73c | $-38.23 |
| kalshi | 8-10c | 18 | 11 | 61% | 71c | $-31.51 |
| kalshi | 10-15c | 10 | 7 | 70% | 68c | $+1.07 |
| kalshi | 15c+ | 10 | 5 | 50% | 44c | $+10.02 |
| polymarket | below fair (no discount) | 722 | 590 | 82% | 83c | $-245.69 |
| polymarket | 0-2c | 347 | 309 | 89% | 88c | $+57.42 |
| polymarket | 2-4c | 151 | 116 | 77% | 79c | $-91.38 |
| polymarket | 4-6c | 73 | 54 | 74% | 78c | $-49.02 |
| polymarket | 6-8c | 33 | 26 | 79% | 73c | $+34.30 |
| polymarket | 8-10c | 18 | 17 | 94% | 72c | $+64.48 |
| polymarket | 10-15c | 26 | 19 | 73% | 68c | $+20.19 |
| polymarket | 15c+ | 16 | 11 | 69% | 45c | $+77.49 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 42 | 32 | 10 | 0 | $+74.64 |
| kalshi | Sell if it doubles | 42 | 32 | 10 | 32 | $+59.54 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 32 | 24 | 8 | 0 | $+16.84 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 8 | 5 | 3 | 0 | $-24.10 |
| polymarket | Hold to the end | 42 | 33 | 9 | 0 | $+90.86 |
| polymarket | Sell if it doubles | 42 | 33 | 9 | 31 | $+83.45 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 37 | 28 | 9 | 0 | $+42.36 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 35 | 26 | 9 | 0 | $+27.05 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 5 | 4 | 1 | 0 | $+1.65 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 58 | 29 | 50% |
| polymarket | 62 | 33 | 53% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 16, hit the target: 2, busted: 0

- Today on kalshi: $0.40 after 2 trades (active); started with $10.00, you'd have added $38.69 so far
- Today on polymarket: $0.47 after 4 trades (active); started with $10.00, you'd have added $48.86 so far
