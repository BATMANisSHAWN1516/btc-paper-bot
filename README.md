# BTC 15-minute paper-trading bot
> **PAUSED: polymarket-careful** since 2026-12-21T14:30:33Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-careful** since 2026-12-21T11:30:21Z (last 30 trades won 73%, needed 74% to break even). Logging only, no new buys until turned back on.
> **PAUSED: polymarket-mix** since 2026-12-21T07:46:07Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: polymarket-calib** since 2026-12-20T11:17:32Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-calib** since 2026-12-20T10:15:22Z (last 30 trades won 70%, needed 71% to break even). Logging only, no new buys until turned back on.
> **PAUSED: kalshi-mix** since 2026-12-20T05:00:22Z (last 30 trades won 70%, needed 72% to break even). Logging only, no new buys until turned back on.
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 44 | 32 | 73% | 70¢ (fair said 80¢) | $+40.14 | $557.03 |
| polymarket | 42 | 33 | 79% | 68¢ (fair said 79¢) | $+90.86 | $590.86 |
| kalshi-6pct | 43 | 31 | 72% | 70¢ (fair said 81¢) | $+45.31 | $580.55 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 30 | 22 | 73% | 72¢ (fair said 83¢) | $+4.87 | $504.87 |
| kalshi-double | 44 | 32 | 73% | 70¢ (fair said 80¢) | $+26.38 | $542.54 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 10 | 5 | 50% | 76¢ (fair said 85¢) | $-51.58 | $461.81 |
| kalshi-safe | 33 | 24 | 73% | 72¢ (fair said 82¢) | $+1.42 | $516.84 |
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
| 12-22T13:30 | kalshi | down | 5.64 | 72¢ | 81¢ | LOSS | $-16.89 |
| 12-22T11:45 | kalshi | up | 5.27 | 59¢ | 68¢ | LOSS | $-17.61 |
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

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 421 | 350 | 71 | $-139.50 |
| kalshi | 1c | 256 | 198 | 58 | $-126.92 |
| kalshi | 2c | 177 | 128 | 49 | $-150.66 |
| kalshi | 3c | 130 | 91 | 39 | $-121.85 |
| kalshi | 4c | 96 | 67 | 29 | $-53.78 |
| kalshi | 5c | 73 | 49 | 24 | $-48.65 |
| kalshi | 6c | 52 | 32 | 20 | $-58.27 |
| kalshi | 7c | 41 | 25 | 16 | $-40.70 |
| kalshi | 8c | 32 | 18 | 14 | $-35.60 |
| kalshi | 9c | 26 | 13 | 13 | $-46.45 |
| kalshi | 10c | 21 | 10 | 11 | $-37.26 |
| polymarket | 0c | 444 | 373 | 71 | $-30.73 |
| polymarket | 1c | 278 | 220 | 58 | $-4.60 |
| polymarket | 2c | 209 | 158 | 51 | $-31.36 |
| polymarket | 3c | 156 | 116 | 40 | $+15.56 |
| polymarket | 4c | 115 | 83 | 32 | $+15.60 |
| polymarket | 5c | 87 | 62 | 25 | $+37.43 |
| polymarket | 6c | 67 | 50 | 17 | $+120.14 |
| polymarket | 7c | 56 | 42 | 14 | $+113.95 |
| polymarket | 8c | 51 | 37 | 14 | $+95.75 |
| polymarket | 9c | 45 | 31 | 14 | $+60.07 |
| polymarket | 10c | 41 | 27 | 14 | $+46.96 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 706 | 576 | 82% | 83c | $-233.09 |
| kalshi | 0-2c | 384 | 337 | 88% | 88c | $-17.00 |
| kalshi | 2-4c | 147 | 111 | 76% | 80c | $-132.19 |
| kalshi | 4-6c | 74 | 53 | 72% | 77c | $-82.26 |
| kalshi | 6-8c | 37 | 24 | 65% | 74c | $-62.86 |
| kalshi | 8-10c | 20 | 11 | 55% | 71c | $-54.85 |
| kalshi | 10-15c | 13 | 7 | 54% | 69c | $-35.09 |
| kalshi | 15c+ | 11 | 5 | 45% | 46c | $-1.73 |
| polymarket | below fair (no discount) | 806 | 660 | 82% | 83c | $-232.64 |
| polymarket | 0-2c | 387 | 340 | 88% | 88c | $-13.46 |
| polymarket | 2-4c | 168 | 131 | 78% | 80c | $-78.84 |
| polymarket | 4-6c | 84 | 62 | 74% | 78c | $-63.60 |
| polymarket | 6-8c | 39 | 29 | 74% | 73c | $+10.20 |
| polymarket | 8-10c | 20 | 17 | 85% | 72c | $+41.38 |
| polymarket | 10-15c | 29 | 19 | 66% | 69c | $-15.52 |
| polymarket | 15c+ | 18 | 12 | 67% | 47c | $+74.54 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 44 | 32 | 12 | 0 | $+40.14 |
| kalshi | Sell if it doubles | 44 | 32 | 12 | 32 | $+26.38 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 33 | 24 | 9 | 0 | $+1.42 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 10 | 5 | 5 | 0 | $-51.58 |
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
| kalshi | 60 | 31 | 52% |
| polymarket | 63 | 34 | 54% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 18, hit the target: 2, busted: 0

- Today on kalshi: $0.28 after 1 trades (active); started with $10.00, you'd have added $48.29 so far
- Today on polymarket: $10.00 after 1 trades (active); started with $10.00, you'd have added $58.39 so far
