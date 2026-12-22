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
| polymarket-real | 6 | 5 | 83% | 77¢ (fair said 86¢) | $+4.53 | $504.53 |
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
| kalshi | 0c | 392 | 325 | 67 | $-128.74 |
| kalshi | 1c | 238 | 184 | 54 | $-107.49 |
| kalshi | 2c | 167 | 121 | 46 | $-133.65 |
| kalshi | 3c | 123 | 86 | 37 | $-115.45 |
| kalshi | 4c | 89 | 62 | 27 | $-47.46 |
| kalshi | 5c | 68 | 46 | 22 | $-34.57 |
| kalshi | 6c | 47 | 29 | 18 | $-43.76 |
| kalshi | 7c | 38 | 24 | 14 | $-18.39 |
| kalshi | 8c | 30 | 18 | 12 | $-11.95 |
| kalshi | 9c | 24 | 13 | 11 | $-22.80 |
| kalshi | 10c | 19 | 10 | 9 | $-13.13 |
| polymarket | 0c | 416 | 352 | 64 | $+25.94 |
| polymarket | 1c | 263 | 208 | 55 | $+4.47 |
| polymarket | 2c | 198 | 149 | 49 | $-30.33 |
| polymarket | 3c | 148 | 110 | 38 | $+16.73 |
| polymarket | 4c | 110 | 80 | 30 | $+30.99 |
| polymarket | 5c | 82 | 59 | 23 | $+52.52 |
| polymarket | 6c | 63 | 48 | 15 | $+133.79 |
| polymarket | 7c | 54 | 42 | 12 | $+137.34 |
| polymarket | 8c | 49 | 37 | 12 | $+119.02 |
| polymarket | 9c | 43 | 31 | 12 | $+84.01 |
| polymarket | 10c | 39 | 27 | 12 | $+70.90 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 660 | 536 | 81% | 83c | $-243.86 |
| kalshi | 0-2c | 358 | 312 | 87% | 88c | $-38.13 |
| kalshi | 2-4c | 138 | 105 | 76% | 80c | $-107.40 |
| kalshi | 4-6c | 69 | 49 | 71% | 77c | $-81.43 |
| kalshi | 6-8c | 32 | 21 | 66% | 73c | $-48.43 |
| kalshi | 8-10c | 19 | 11 | 58% | 71c | $-43.11 |
| kalshi | 10-15c | 11 | 7 | 64% | 69c | $-10.96 |
| kalshi | 15c+ | 10 | 5 | 50% | 44c | $+10.02 |
| polymarket | below fair (no discount) | 759 | 620 | 82% | 83c | $-235.50 |
| polymarket | 0-2c | 362 | 320 | 88% | 88c | $+26.70 |
| polymarket | 2-4c | 158 | 122 | 77% | 79c | $-88.46 |
| polymarket | 4-6c | 81 | 60 | 74% | 78c | $-54.23 |
| polymarket | 6-8c | 35 | 27 | 77% | 73c | $+24.15 |
| polymarket | 8-10c | 19 | 17 | 89% | 72c | $+52.74 |
| polymarket | 10-15c | 27 | 19 | 70% | 68c | $+8.42 |
| polymarket | 15c+ | 17 | 12 | 71% | 45c | $+86.36 |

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
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 6 | 5 | 1 | 0 | $+4.53 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 58 | 29 | 50% |
| polymarket | 62 | 33 | 53% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 16, hit the target: 2, busted: 0

- Today on kalshi: $0.40 after 2 trades (active); started with $10.00, you'd have added $38.69 so far
- Today on polymarket: $0.47 after 4 trades (active); started with $10.00, you'd have added $48.86 so far
