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
| kalshi | 68 | 50 | 74% | 69¢ (fair said 80¢) | $+51.75 | $551.75 |
| polymarket | 70 | 52 | 74% | 69¢ (fair said 80¢) | $+55.50 | $555.50 |
| kalshi-6pct | 61 | 44 | 72% | 69¢ (fair said 80¢) | $+41.68 | $541.68 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 30 | 22 | 73% | 72¢ (fair said 83¢) | $+4.87 | $504.87 |
| kalshi-double | 68 | 50 | 74% | 69¢ (fair said 80¢) | $+37.15 | $537.16 |
| kalshi-fast | 11 | 7 | 64% | 71¢ (fair said 82¢) | $-28.68 | $471.32 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 12 | 5 | 42% | 74¢ (fair said 83¢) | $-78.15 | $421.85 |
| kalshi-safe | 55 | 42 | 76% | 71¢ (fair said 82¢) | $+45.34 | $545.34 |
| polymarket-6pct | 61 | 44 | 72% | 69¢ (fair said 80¢) | $+30.61 | $530.61 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 35 | 26 | 74% | 70¢ (fair said 81¢) | $+27.05 | $527.05 |
| polymarket-double | 70 | 52 | 74% | 69¢ (fair said 80¢) | $+44.08 | $544.09 |
| polymarket-fast | 12 | 8 | 67% | 68¢ (fair said 81¢) | $-18.55 | $481.45 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 14 | 8 | 57% | 74¢ (fair said 82¢) | $-48.22 | $451.78 |
| polymarket-safe | 62 | 47 | 76% | 70¢ (fair said 82¢) | $+59.24 | $559.24 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-24T14:45 | polymarket | down | 5.32 | 58¢ | 67¢ | LOSS | $-17.32 |
| 12-24T14:45 | kalshi | down | 5.99 | 51¢ | 60¢ | LOSS | $-17.41 |
| 12-24T14:30 | polymarket | down | 3.64 | 85¢ | 96¢ | WIN | $+2.74 |
| 12-24T14:30 | kalshi | down | 3.64 | 87¢ | 96¢ | WIN | $+2.31 |
| 12-24T14:00 | polymarket | down | 2.89 | 60¢ | 74¢ | WIN | $+10.34 |
| 12-24T14:00 | kalshi | down | 2.9 | 63¢ | 76¢ | WIN | $+9.19 |
| 12-24T13:30 | polymarket | down | 4.75 | 57¢ | 70¢ | LOSS | $-17.62 |
| 12-24T13:30 | kalshi | down | 4.75 | 57¢ | 70¢ | LOSS | $-17.62 |
| 12-24T13:00 | polymarket | down | 4.82 | 61¢ | 72¢ | LOSS | $-18.18 |
| 12-24T13:00 | kalshi | down | 4.83 | 61¢ | 71¢ | LOSS | $-18.18 |
| 12-24T11:30 | polymarket | down | 5.08 | 64¢ | 80¢ | WIN | $+9.28 |
| 12-24T11:30 | kalshi | down | 5.08 | 66¢ | 80¢ | WIN | $+8.43 |
| 12-24T10:30 | polymarket | down | 4.84 | 50¢ | 71¢ | LOSS | $-18.67 |
| 12-24T10:30 | kalshi | down | 4.86 | 63¢ | 72¢ | LOSS | $-18.10 |
| 12-24T09:45 | polymarket | up | 3.9 | 77¢ | 99¢ | WIN | $+5.00 |
| 12-24T08:00 | polymarket | up | 2.36 | 71¢ | 81¢ | WIN | $+6.88 |
| 12-24T04:45 | polymarket | down | 4.54 | 65¢ | 85¢ | WIN | $+8.68 |
| 12-24T04:45 | kalshi | down | 4.55 | 69¢ | 86¢ | WIN | $+7.37 |
| 12-24T03:15 | polymarket | down | 2.79 | 57¢ | 81¢ | WIN | $+12.38 |
| 12-24T03:15 | kalshi | down | 2.79 | 61¢ | 81¢ | WIN | $+10.45 |
| 12-23T19:30 | kalshi | up | 4.11 | 74¢ | 84¢ | WIN | $+5.67 |
| 12-23T17:45 | polymarket | up | 3.28 | 65¢ | 82¢ | WIN | $+8.32 |
| 12-23T17:45 | kalshi | up | 3.28 | 66¢ | 82¢ | WIN | $+8.10 |
| 12-23T13:30 | polymarket | down | 5.95 | 73¢ | 81¢ | LOSS | $-17.11 |
| 12-23T13:30 | kalshi | down | 5.95 | 73¢ | 82¢ | LOSS | $-17.86 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 531 | 444 | 87 | $-169.48 |
| kalshi | 1c | 330 | 256 | 74 | $-191.50 |
| kalshi | 2c | 231 | 168 | 63 | $-210.02 |
| kalshi | 3c | 165 | 114 | 51 | $-189.64 |
| kalshi | 4c | 119 | 81 | 38 | $-101.51 |
| kalshi | 5c | 89 | 59 | 30 | $-76.10 |
| kalshi | 6c | 63 | 39 | 24 | $-78.29 |
| kalshi | 7c | 49 | 30 | 19 | $-53.06 |
| kalshi | 8c | 39 | 22 | 17 | $-50.33 |
| kalshi | 9c | 31 | 17 | 14 | $-36.75 |
| kalshi | 10c | 26 | 14 | 12 | $-27.56 |
| polymarket | 0c | 565 | 477 | 88 | $-8.95 |
| polymarket | 1c | 363 | 290 | 73 | $-7.13 |
| polymarket | 2c | 267 | 202 | 65 | $-63.44 |
| polymarket | 3c | 197 | 148 | 49 | $+13.23 |
| polymarket | 4c | 149 | 108 | 41 | $+10.98 |
| polymarket | 5c | 104 | 75 | 29 | $+44.34 |
| polymarket | 6c | 78 | 58 | 20 | $+121.05 |
| polymarket | 7c | 63 | 48 | 15 | $+129.85 |
| polymarket | 8c | 56 | 41 | 15 | $+106.63 |
| polymarket | 9c | 48 | 34 | 14 | $+78.08 |
| polymarket | 10c | 44 | 30 | 14 | $+64.97 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 876 | 720 | 82% | 83c | $-197.47 |
| kalshi | 0-2c | 480 | 424 | 88% | 88c | $-7.22 |
| kalshi | 2-4c | 191 | 145 | 76% | 80c | $-179.93 |
| kalshi | 4-6c | 90 | 61 | 68% | 76c | $-143.93 |
| kalshi | 6-8c | 43 | 28 | 65% | 75c | $-77.84 |
| kalshi | 8-10c | 23 | 11 | 48% | 70c | $-91.57 |
| kalshi | 10-15c | 15 | 8 | 53% | 69c | $-42.06 |
| kalshi | 15c+ | 14 | 8 | 57% | 51c | $+14.94 |
| polymarket | below fair (no discount) | 986 | 813 | 82% | 83c | $-189.34 |
| polymarket | 0-2c | 495 | 437 | 88% | 87c | $+30.40 |
| polymarket | 2-4c | 210 | 163 | 78% | 80c | $-123.64 |
| polymarket | 4-6c | 111 | 82 | 74% | 77c | $-72.52 |
| polymarket | 6-8c | 47 | 34 | 72% | 73c | $-6.97 |
| polymarket | 8-10c | 22 | 18 | 82% | 72c | $+34.24 |
| polymarket | 10-15c | 29 | 19 | 66% | 69c | $-15.52 |
| polymarket | 15c+ | 21 | 15 | 71% | 49c | $+92.55 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 68 | 50 | 18 | 0 | $+51.75 |
| kalshi | Sell if it doubles | 68 | 50 | 18 | 50 | $+37.15 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 55 | 42 | 13 | 0 | $+45.34 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 12 | 5 | 7 | 0 | $-78.15 |
| kalshi | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 11 | 7 | 4 | 0 | $-28.68 |
| polymarket | Hold to the end | 70 | 52 | 18 | 0 | $+55.50 |
| polymarket | Sell if it doubles | 70 | 52 | 18 | 50 | $+44.08 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 62 | 47 | 15 | 0 | $+59.24 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 35 | 26 | 9 | 0 | $+27.05 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 14 | 8 | 6 | 0 | $-48.22 |
| polymarket | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 12 | 8 | 4 | 0 | $-18.55 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 84 | 39 | 46% |
| polymarket | 90 | 46 | 51% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 22, hit the target: 2, busted: 0

- Today on kalshi: $0.30 after 1 trades (active); started with $10.00, you'd have added $67.49 so far
- Today on polymarket: $0.16 after 3 trades (active); started with $10.00, you'd have added $77.86 so far
