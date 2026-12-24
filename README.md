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
| kalshi | 62 | 47 | 76% | 70¢ (fair said 81¢) | $+85.03 | $585.03 |
| polymarket | 64 | 49 | 77% | 69¢ (fair said 81¢) | $+86.26 | $586.26 |
| kalshi-6pct | 58 | 43 | 74% | 70¢ (fair said 81¢) | $+97.00 | $597.00 |
| kalshi-calib | 30 | 21 | 70% | 70¢ (fair said 77¢) | $-6.44 | $493.56 |
| kalshi-careful | 30 | 22 | 73% | 72¢ (fair said 83¢) | $+4.87 | $504.87 |
| kalshi-double | 62 | 47 | 76% | 70¢ (fair said 81¢) | $+69.75 | $569.76 |
| kalshi-fast | 8 | 6 | 75% | 73¢ (fair said 84¢) | $-0.40 | $499.60 |
| kalshi-mix | 31 | 22 | 71% | 71¢ (fair said 79¢) | $-9.45 | $490.55 |
| kalshi-real | 11 | 5 | 45% | 75¢ (fair said 84¢) | $-64.79 | $435.21 |
| kalshi-safe | 50 | 39 | 78% | 71¢ (fair said 82¢) | $+60.16 | $560.16 |
| polymarket-6pct | 58 | 43 | 74% | 69¢ (fair said 81¢) | $+83.68 | $583.68 |
| polymarket-calib | 30 | 21 | 70% | 71¢ (fair said 78¢) | $-24.56 | $475.44 |
| polymarket-careful | 35 | 26 | 74% | 70¢ (fair said 81¢) | $+27.05 | $527.05 |
| polymarket-double | 64 | 49 | 77% | 69¢ (fair said 81¢) | $+74.86 | $574.87 |
| polymarket-fast | 10 | 8 | 80% | 69¢ (fair said 84¢) | $+12.17 | $512.17 |
| polymarket-mix | 34 | 25 | 74% | 70¢ (fair said 79¢) | $+10.49 | $510.49 |
| polymarket-real | 13 | 8 | 62% | 75¢ (fair said 83¢) | $-34.26 | $465.74 |
| polymarket-safe | 58 | 44 | 76% | 70¢ (fair said 82¢) | $+54.63 | $554.63 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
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

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 524 | 439 | 85 | $-158.55 |
| kalshi | 1c | 324 | 253 | 71 | $-162.21 |
| kalshi | 2c | 226 | 166 | 60 | $-178.49 |
| kalshi | 3c | 161 | 113 | 48 | $-154.86 |
| kalshi | 4c | 117 | 81 | 36 | $-77.24 |
| kalshi | 5c | 87 | 59 | 28 | $-51.83 |
| kalshi | 6c | 62 | 39 | 23 | $-66.15 |
| kalshi | 7c | 48 | 30 | 18 | $-40.92 |
| kalshi | 8c | 38 | 22 | 16 | $-38.19 |
| kalshi | 9c | 31 | 17 | 14 | $-36.75 |
| kalshi | 10c | 26 | 14 | 12 | $-27.56 |
| polymarket | 0c | 558 | 473 | 85 | $+15.07 |
| polymarket | 1c | 356 | 287 | 69 | $+34.55 |
| polymarket | 2c | 261 | 200 | 61 | $-21.21 |
| polymarket | 3c | 192 | 146 | 46 | $+41.60 |
| polymarket | 4c | 145 | 107 | 38 | $+41.69 |
| polymarket | 5c | 102 | 73 | 29 | $+37.03 |
| polymarket | 6c | 77 | 57 | 20 | $+118.68 |
| polymarket | 7c | 62 | 47 | 15 | $+127.48 |
| polymarket | 8c | 55 | 40 | 15 | $+101.78 |
| polymarket | 9c | 48 | 34 | 14 | $+78.08 |
| polymarket | 10c | 44 | 30 | 14 | $+64.97 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 863 | 709 | 82% | 83c | $-205.75 |
| kalshi | 0-2c | 473 | 418 | 88% | 88c | $-10.01 |
| kalshi | 2-4c | 187 | 143 | 76% | 80c | $-160.33 |
| kalshi | 4-6c | 88 | 61 | 69% | 77c | $-119.85 |
| kalshi | 6-8c | 42 | 27 | 64% | 75c | $-80.21 |
| kalshi | 8-10c | 22 | 11 | 50% | 70c | $-79.43 |
| kalshi | 10-15c | 15 | 8 | 53% | 69c | $-42.06 |
| kalshi | 15c+ | 14 | 8 | 57% | 51c | $+14.94 |
| polymarket | below fair (no discount) | 973 | 803 | 83% | 83c | $-182.06 |
| polymarket | 0-2c | 489 | 432 | 88% | 87c | $+32.11 |
| polymarket | 2-4c | 205 | 161 | 79% | 80c | $-93.32 |
| polymarket | 4-6c | 107 | 81 | 76% | 78c | $-41.81 |
| polymarket | 6-8c | 46 | 33 | 72% | 73c | $-9.34 |
| polymarket | 8-10c | 21 | 17 | 81% | 72c | $+29.39 |
| polymarket | 10-15c | 29 | 19 | 66% | 69c | $-15.52 |
| polymarket | 15c+ | 21 | 15 | 71% | 49c | $+92.55 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 62 | 47 | 15 | 0 | $+85.03 |
| kalshi | Sell if it doubles | 62 | 47 | 15 | 47 | $+69.75 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 50 | 39 | 11 | 0 | $+60.16 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 30 | 22 | 8 | 0 | $+4.87 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 31 | 22 | 9 | 0 | $-9.45 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-6.44 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 11 | 5 | 6 | 0 | $-64.79 |
| kalshi | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 8 | 6 | 2 | 0 | $-0.40 |
| polymarket | Hold to the end | 64 | 49 | 15 | 0 | $+86.26 |
| polymarket | Sell if it doubles | 64 | 49 | 15 | 47 | $+74.86 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 58 | 44 | 14 | 0 | $+54.63 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 35 | 26 | 9 | 0 | $+27.05 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 34 | 25 | 9 | 0 | $+10.49 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 30 | 21 | 9 | 0 | $-24.56 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 13 | 8 | 5 | 0 | $-34.26 |
| polymarket | Fast fills: same rules as Realistic, checked instantly (from Dec 22 night) | 10 | 8 | 2 | 0 | $+12.17 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 78 | 37 | 47% |
| polymarket | 84 | 44 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 22, hit the target: 2, busted: 0

- Today on kalshi: $0.30 after 1 trades (active); started with $10.00, you'd have added $67.49 so far
- Today on polymarket: $0.16 after 3 trades (active); started with $10.00, you'd have added $77.86 so far
