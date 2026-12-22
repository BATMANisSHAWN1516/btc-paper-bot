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
| kalshi-real | 9 | 5 | 56% | 76¢ (fair said 85¢) | $-38.19 | $461.81 |
| kalshi-safe | 32 | 24 | 75% | 72¢ (fair said 82¢) | $+16.84 | $516.84 |
| polymarket-6pct | 36 | 27 | 75% | 68¢ (fair said 79¢) | $+98.14 | $598.14 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 35 | 26 | 74% | 70¢ (fair said 81¢) | $+27.05 | $527.05 |
| polymarket-double | 42 | 33 | 79% | 68¢ (fair said 79¢) | $+83.45 | $583.45 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 7 | 5 | 71% | 77¢ (fair said 86¢) | $-10.71 | $489.29 |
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
| kalshi | 0c | 399 | 331 | 68 | $-135.70 |
| kalshi | 1c | 244 | 189 | 55 | $-114.16 |
| kalshi | 2c | 169 | 122 | 47 | $-139.38 |
| kalshi | 3c | 125 | 87 | 38 | $-121.18 |
| kalshi | 4c | 91 | 63 | 28 | $-53.86 |
| kalshi | 5c | 69 | 46 | 23 | $-46.31 |
| kalshi | 6c | 48 | 29 | 19 | $-55.50 |
| kalshi | 7c | 39 | 24 | 15 | $-30.13 |
| kalshi | 8c | 31 | 18 | 13 | $-23.69 |
| kalshi | 9c | 25 | 13 | 12 | $-34.54 |
| kalshi | 10c | 20 | 10 | 10 | $-25.35 |
| polymarket | 0c | 423 | 358 | 65 | $+19.29 |
| polymarket | 1c | 267 | 211 | 56 | $-2.86 |
| polymarket | 2c | 200 | 150 | 50 | $-37.91 |
| polymarket | 3c | 150 | 111 | 39 | $+11.38 |
| polymarket | 4c | 111 | 80 | 31 | $+19.63 |
| polymarket | 5c | 83 | 59 | 24 | $+41.16 |
| polymarket | 6c | 64 | 48 | 16 | $+122.43 |
| polymarket | 7c | 55 | 42 | 13 | $+125.98 |
| polymarket | 8c | 50 | 37 | 13 | $+107.66 |
| polymarket | 9c | 44 | 31 | 13 | $+71.98 |
| polymarket | 10c | 40 | 27 | 13 | $+58.87 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 669 | 544 | 81% | 83c | $-243.77 |
| kalshi | 0-2c | 364 | 318 | 87% | 88c | $-33.35 |
| kalshi | 2-4c | 140 | 106 | 76% | 80c | $-112.83 |
| kalshi | 4-6c | 70 | 50 | 71% | 77c | $-76.09 |
| kalshi | 6-8c | 33 | 21 | 64% | 74c | $-60.09 |
| kalshi | 8-10c | 20 | 11 | 55% | 71c | $-54.85 |
| kalshi | 10-15c | 12 | 7 | 58% | 69c | $-23.18 |
| kalshi | 15c+ | 11 | 5 | 45% | 46c | $-1.73 |
| polymarket | below fair (no discount) | 769 | 629 | 82% | 83c | $-233.12 |
| polymarket | 0-2c | 368 | 326 | 89% | 88c | $+31.41 |
| polymarket | 2-4c | 160 | 123 | 77% | 79c | $-96.12 |
| polymarket | 4-6c | 81 | 60 | 74% | 78c | $-54.23 |
| polymarket | 6-8c | 36 | 27 | 75% | 73c | $+12.49 |
| polymarket | 8-10c | 20 | 17 | 85% | 72c | $+41.38 |
| polymarket | 10-15c | 28 | 19 | 68% | 69c | $-3.61 |
| polymarket | 15c+ | 18 | 12 | 67% | 47c | $+74.54 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 42 | 32 | 10 | 0 | $+74.64 |
| kalshi | Sell if it doubles | 42 | 32 | 10 | 32 | $+59.54 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 32 | 24 | 8 | 0 | $+16.84 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 9 | 5 | 4 | 0 | $-38.19 |
| polymarket | Hold to the end | 42 | 33 | 9 | 0 | $+90.86 |
| polymarket | Sell if it doubles | 42 | 33 | 9 | 31 | $+83.45 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 37 | 28 | 9 | 0 | $+42.36 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 35 | 26 | 9 | 0 | $+27.05 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 7 | 5 | 2 | 0 | $-10.71 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 58 | 29 | 50% |
| polymarket | 62 | 33 | 53% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 16, hit the target: 2, busted: 0

- Today on kalshi: $0.40 after 2 trades (active); started with $10.00, you'd have added $38.69 so far
- Today on polymarket: $0.47 after 4 trades (active); started with $10.00, you'd have added $48.86 so far
