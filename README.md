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
| kalshi | 57 | 43 | 75% | 70¢ (fair said 81¢) | $+71.54 | $571.54 |
| polymarket | 58 | 44 | 76% | 70¢ (fair said 80¢) | $+63.67 | $563.67 |
| kalshi-6pct | 53 | 39 | 74% | 70¢ (fair said 81¢) | $+70.39 | $570.39 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 30 | 22 | 73% | 72¢ (fair said 83¢) | $+4.87 | $504.87 |
| kalshi-double | 57 | 43 | 75% | 70¢ (fair said 81¢) | $+56.42 | $556.42 |
| kalshi-fast | 5 | 4 | 80% | 77¢ (fair said 87¢) | $-0.10 | $499.90 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 11 | 5 | 45% | 75¢ (fair said 84¢) | $-64.79 | $435.21 |
| kalshi-safe | 45 | 35 | 78% | 72¢ (fair said 82¢) | $+47.26 | $547.26 |
| polymarket-6pct | 52 | 38 | 73% | 70¢ (fair said 80¢) | $+40.10 | $540.10 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 35 | 26 | 74% | 70¢ (fair said 81¢) | $+27.05 | $527.05 |
| polymarket-double | 58 | 44 | 76% | 70¢ (fair said 80¢) | $+53.89 | $553.90 |
| polymarket-fast | 5 | 4 | 80% | 77¢ (fair said 87¢) | $+0.09 | $500.09 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 12 | 7 | 58% | 75¢ (fair said 83¢) | $-38.50 | $461.50 |
| polymarket-safe | 52 | 39 | 75% | 71¢ (fair said 82¢) | $+33.26 | $533.26 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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
| 12-22T15:30 | polymarket | down | 4.85 | 77¢ | 90¢ | WIN | $+5.00 |
| 12-22T15:30 | kalshi | down | 4.84 | 75¢ | 83¢ | WIN | $+5.21 |
| 12-22T15:15 | kalshi | up | 3.68 | 70¢ | 79¢ | WIN | $+6.56 |
| 12-22T15:00 | polymarket | up | 2.1 | 76¢ | 86¢ | WIN | $+5.22 |
| 12-22T14:45 | polymarket | up | 2.53 | 68¢ | 83¢ | WIN | $+7.61 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 487 | 409 | 78 | $-126.73 |
| kalshi | 1c | 301 | 237 | 64 | $-116.62 |
| kalshi | 2c | 208 | 155 | 53 | $-125.91 |
| kalshi | 3c | 150 | 108 | 42 | $-100.48 |
| kalshi | 4c | 110 | 79 | 31 | $-28.95 |
| kalshi | 5c | 83 | 57 | 26 | $-38.88 |
| kalshi | 6c | 58 | 37 | 21 | $-52.94 |
| kalshi | 7c | 45 | 28 | 17 | $-39.47 |
| kalshi | 8c | 35 | 20 | 15 | $-36.74 |
| kalshi | 9c | 29 | 15 | 14 | $-47.59 |
| kalshi | 10c | 24 | 12 | 12 | $-38.40 |
| polymarket | 0c | 512 | 434 | 78 | $+11.76 |
| polymarket | 1c | 324 | 260 | 64 | $+19.40 |
| polymarket | 2c | 240 | 184 | 56 | $-18.20 |
| polymarket | 3c | 177 | 135 | 42 | $+52.65 |
| polymarket | 4c | 132 | 98 | 34 | $+54.21 |
| polymarket | 5c | 94 | 67 | 27 | $+35.93 |
| polymarket | 6c | 72 | 53 | 19 | $+111.91 |
| polymarket | 7c | 59 | 44 | 15 | $+112.37 |
| polymarket | 8c | 53 | 38 | 15 | $+89.77 |
| polymarket | 9c | 46 | 32 | 14 | $+66.08 |
| polymarket | 10c | 42 | 28 | 14 | $+52.97 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 798 | 658 | 82% | 83c | $-162.06 |
| kalshi | 0-2c | 444 | 392 | 88% | 88c | $-4.86 |
| kalshi | 2-4c | 173 | 134 | 77% | 80c | $-120.79 |
| kalshi | 4-6c | 84 | 61 | 73% | 77c | $-73.01 |
| kalshi | 6-8c | 41 | 27 | 66% | 75c | $-68.45 |
| kalshi | 8-10c | 21 | 11 | 52% | 71c | $-67.14 |
| kalshi | 10-15c | 15 | 8 | 53% | 69c | $-42.06 |
| kalshi | 15c+ | 12 | 6 | 50% | 48c | $+4.10 |
| polymarket | below fair (no discount) | 900 | 745 | 83% | 83c | $-148.47 |
| polymarket | 0-2c | 449 | 397 | 88% | 88c | $+28.52 |
| polymarket | 2-4c | 190 | 149 | 78% | 80c | $-93.41 |
| polymarket | 4-6c | 98 | 75 | 77% | 78c | $-24.18 |
| polymarket | 6-8c | 43 | 31 | 72% | 73c | $-4.11 |
| polymarket | 8-10c | 21 | 17 | 81% | 72c | $+29.39 |
| polymarket | 10-15c | 29 | 19 | 66% | 69c | $-15.52 |
| polymarket | 15c+ | 19 | 13 | 68% | 48c | $+80.55 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 57 | 43 | 14 | 0 | $+71.54 |
| kalshi | Sell if it doubles | 57 | 43 | 14 | 43 | $+56.42 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 45 | 35 | 10 | 0 | $+47.26 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 11 | 5 | 6 | 0 | $-64.79 |
| kalshi | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 5 | 4 | 1 | 0 | $-0.10 |
| polymarket | Hold to the end | 58 | 44 | 14 | 0 | $+63.67 |
| polymarket | Sell if it doubles | 58 | 44 | 14 | 42 | $+53.89 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 52 | 39 | 13 | 0 | $+33.26 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 35 | 26 | 9 | 0 | $+27.05 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 12 | 7 | 5 | 0 | $-38.50 |
| polymarket | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 5 | 4 | 1 | 0 | $+0.09 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 73 | 35 | 48% |
| polymarket | 78 | 41 | 53% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 20, hit the target: 2, busted: 0

- Today on kalshi: $0.52 after 5 trades (active); started with $10.00, you'd have added $58.01 so far
- Today on polymarket: $0.08 after 4 trades (active); started with $10.00, you'd have added $67.94 so far
