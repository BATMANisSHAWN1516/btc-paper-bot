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
| kalshi | 60 | 46 | 77% | 70¢ (fair said 81¢) | $+95.76 | $595.76 |
| polymarket | 60 | 46 | 77% | 69¢ (fair said 80¢) | $+84.37 | $584.37 |
| kalshi-6pct | 56 | 42 | 75% | 70¢ (fair said 81¢) | $+120.15 | $620.15 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 30 | 22 | 73% | 72¢ (fair said 83¢) | $+4.87 | $504.87 |
| kalshi-double | 60 | 46 | 77% | 70¢ (fair said 81¢) | $+79.98 | $579.98 |
| kalshi-fast | 6 | 5 | 83% | 75¢ (fair said 86¢) | $+8.86 | $508.86 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 11 | 5 | 45% | 75¢ (fair said 84¢) | $-64.79 | $435.21 |
| kalshi-safe | 48 | 38 | 79% | 72¢ (fair said 82¢) | $+70.54 | $570.54 |
| polymarket-6pct | 54 | 40 | 74% | 69¢ (fair said 80¢) | $+80.36 | $580.36 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 35 | 26 | 74% | 70¢ (fair said 81¢) | $+27.05 | $527.05 |
| polymarket-double | 60 | 46 | 77% | 69¢ (fair said 80¢) | $+73.68 | $573.69 |
| polymarket-fast | 7 | 6 | 86% | 72¢ (fair said 84¢) | $+17.95 | $517.95 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 12 | 7 | 58% | 75¢ (fair said 83¢) | $-38.50 | $461.50 |
| polymarket-safe | 54 | 41 | 76% | 71¢ (fair said 82¢) | $+52.80 | $552.80 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-24T03:15 | polymarket | down | 2.79 | 57¢ | 81¢ | WIN | $+12.38 |
| 12-24T03:15 | kalshi | down | 2.79 | 61¢ | 81¢ | WIN | $+10.45 |
| 12-23T19:30 | kalshi | up | 4.11 | 74¢ | 84¢ | WIN | $+5.67 |
| 12-23T17:45 | polymarket | up | 3.28 | 65¢ | 82¢ | WIN | $+8.32 |
| 12-23T17:45 | kalshi | up | 3.28 | 66¢ | 82¢ | WIN | $+8.10 |
| 12-23T13:30 | polymarket | down | 5.95 | 73¢ | 81¢ | LOSS | $-17.11 |
| 12-23T13:30 | kalshi | down | 5.95 | 73¢ | 82¢ | LOSS | $-17.86 |
| 12-23T13:15 | polymarket | up | 3.8 | 83¢ | 93¢ | WIN | $+3.20 |
| 12-23T13:15 | kalshi | up | 3.8 | 82¢ | 94¢ | WIN | $+3.56 |
| 12-23T12:45 | polymarket | down | 5.81 | 82¢ | 91¢ | WIN | $+3.56 |
| 12-23T12:45 | kalshi | down | 5.81 | 80¢ | 90¢ | WIN | $+3.96 |
| 12-23T12:30 | polymarket | up | 4.97 | 71¢ | 82¢ | WIN | $+6.33 |
| 12-23T12:30 | kalshi | up | 4.98 | 73¢ | 81¢ | WIN | $+5.89 |
| 12-23T08:45 | kalshi | down | 3.63 | 62¢ | 83¢ | WIN | $+9.81 |
| 12-23T07:30 | polymarket | up | 4.94 | 76¢ | 89¢ | WIN | $+4.99 |
| 12-23T07:30 | kalshi | up | 4.94 | 78¢ | 89¢ | WIN | $+4.36 |
| 12-23T04:45 | polymarket | up | 5.92 | 86¢ | 95¢ | WIN | $+2.48 |
| 12-23T00:45 | polymarket | down | 3.57 | 60¢ | 70¢ | LOSS | $-17.38 |
| 12-23T00:45 | kalshi | down | 3.51 | 52¢ | 61¢ | LOSS | $-17.74 |
| 12-22T19:30 | polymarket | up | 5.69 | 72¢ | 83¢ | WIN | $+6.11 |
| 12-22T19:30 | kalshi | up | 5.7 | 72¢ | 84¢ | WIN | $+6.11 |
| 12-22T19:00 | polymarket | down | 3.99 | 76¢ | 85¢ | LOSS | $-17.78 |
| 12-22T18:00 | polymarket | down | 3.48 | 61¢ | 70¢ | WIN | $+10.45 |
| 12-22T18:00 | kalshi | down | 3.12 | 62¢ | 72¢ | WIN | $+9.81 |
| 12-22T16:00 | polymarket | down | 2.09 | 67¢ | 77¢ | LOSS | $-17.92 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 515 | 432 | 83 | $-149.48 |
| kalshi | 1c | 319 | 250 | 69 | $-143.72 |
| kalshi | 2c | 222 | 164 | 58 | $-159.88 |
| kalshi | 3c | 158 | 112 | 46 | $-135.98 |
| kalshi | 4c | 114 | 80 | 34 | $-58.46 |
| kalshi | 5c | 84 | 58 | 26 | $-33.05 |
| kalshi | 6c | 59 | 38 | 21 | $-47.11 |
| kalshi | 7c | 46 | 29 | 17 | $-33.64 |
| kalshi | 8c | 36 | 21 | 15 | $-30.91 |
| kalshi | 9c | 30 | 16 | 14 | $-41.76 |
| kalshi | 10c | 25 | 13 | 12 | $-32.57 |
| polymarket | 0c | 546 | 463 | 83 | $+22.68 |
| polymarket | 1c | 346 | 278 | 68 | $+25.65 |
| polymarket | 2c | 254 | 194 | 60 | $-25.91 |
| polymarket | 3c | 187 | 142 | 45 | $+42.42 |
| polymarket | 4c | 140 | 103 | 37 | $+42.26 |
| polymarket | 5c | 98 | 70 | 28 | $+38.42 |
| polymarket | 6c | 75 | 55 | 20 | $+109.56 |
| polymarket | 7c | 60 | 45 | 15 | $+118.36 |
| polymarket | 8c | 54 | 39 | 15 | $+95.77 |
| polymarket | 9c | 47 | 33 | 14 | $+72.07 |
| polymarket | 10c | 43 | 29 | 14 | $+58.96 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 847 | 698 | 82% | 83c | $-168.69 |
| kalshi | 0-2c | 466 | 412 | 88% | 88c | $-7.81 |
| kalshi | 2-4c | 185 | 142 | 77% | 80c | $-149.00 |
| kalshi | 4-6c | 87 | 61 | 70% | 77c | $-108.35 |
| kalshi | 6-8c | 41 | 27 | 66% | 75c | $-68.45 |
| kalshi | 8-10c | 21 | 11 | 52% | 71c | $-67.14 |
| kalshi | 10-15c | 15 | 8 | 53% | 69c | $-42.06 |
| kalshi | 15c+ | 13 | 7 | 54% | 49c | $+9.93 |
| polymarket | below fair (no discount) | 949 | 785 | 83% | 83c | $-148.74 |
| polymarket | 0-2c | 478 | 423 | 88% | 87c | $+45.33 |
| polymarket | 2-4c | 199 | 156 | 78% | 80c | $-91.54 |
| polymarket | 4-6c | 103 | 78 | 76% | 77c | $-33.78 |
| polymarket | 6-8c | 45 | 32 | 71% | 73c | $-12.45 |
| polymarket | 8-10c | 21 | 17 | 81% | 72c | $+29.39 |
| polymarket | 10-15c | 29 | 19 | 66% | 69c | $-15.52 |
| polymarket | 15c+ | 20 | 14 | 70% | 48c | $+86.54 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 60 | 46 | 14 | 0 | $+95.76 |
| kalshi | Sell if it doubles | 60 | 46 | 14 | 46 | $+79.98 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 48 | 38 | 10 | 0 | $+70.54 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 11 | 5 | 6 | 0 | $-64.79 |
| kalshi | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 6 | 5 | 1 | 0 | $+8.86 |
| polymarket | Hold to the end | 60 | 46 | 14 | 0 | $+84.37 |
| polymarket | Sell if it doubles | 60 | 46 | 14 | 44 | $+73.68 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 54 | 41 | 13 | 0 | $+52.80 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 35 | 26 | 9 | 0 | $+27.05 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 12 | 7 | 5 | 0 | $-38.50 |
| polymarket | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 7 | 6 | 1 | 0 | $+17.95 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 76 | 36 | 47% |
| polymarket | 80 | 42 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 20, hit the target: 2, busted: 0

- Today on kalshi: $0.52 after 5 trades (active); started with $10.00, you'd have added $58.01 so far
- Today on polymarket: $0.08 after 4 trades (active); started with $10.00, you'd have added $67.94 so far
