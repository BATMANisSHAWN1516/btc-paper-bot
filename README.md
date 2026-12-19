# BTC 15-minute paper-trading bot
> Note: Kalshi trades before v2.8 (Dec 14, 2026 ~12 AM ET) used Kalshi's price list, which runs 20-40 s behind the live order book, so those results are likely too rosy. From v2.8 on, prices come from the live order book.

**Simulated only. No real money, no orders, no account.** Starting bankroll $500 per account (restarted Dec 14 on live prices).

| Venue | Trades | Wins | Win rate | Avg price paid | P&L | Bankroll |
|---|---|---|---|---|---|---|
| kalshi | 22 | 19 | 86% | 66¢ (fair said 77¢) | $+117.10 | $617.10 |
| polymarket | 20 | 18 | 90% | 67¢ (fair said 78¢) | $+108.62 | $608.62 |
| kalshi-6pct | 22 | 19 | 86% | 66¢ (fair said 77¢) | $+255.93 | $755.93 |
| kalshi-calib | 17 | 11 | 65% | 66¢ (fair said 74¢) | $-11.86 | $488.14 |
| kalshi-careful | 13 | 11 | 85% | 69¢ (fair said 80¢) | $+41.59 | $541.59 |
| kalshi-double | 22 | 19 | 86% | 66¢ (fair said 77¢) | $+103.68 | $603.68 |
| kalshi-mix | 22 | 16 | 73% | 70¢ (fair said 78¢) | $+4.05 | $504.05 |
| kalshi-real | 2 | 1 | 50% | 78¢ (fair said 85¢) | $-13.35 | $486.65 |
| kalshi-safe | 15 | 13 | 87% | 69¢ (fair said 80¢) | $+56.35 | $556.35 |
| polymarket-6pct | 20 | 18 | 90% | 67¢ (fair said 78¢) | $+240.30 | $740.30 |
| polymarket-calib | 17 | 10 | 59% | 67¢ (fair said 73¢) | $-43.48 | $456.52 |
| polymarket-careful | 12 | 10 | 83% | 69¢ (fair said 79¢) | $+33.94 | $533.94 |
| polymarket-double | 20 | 18 | 90% | 67¢ (fair said 78¢) | $+104.44 | $604.44 |
| polymarket-mix | 12 | 10 | 83% | 70¢ (fair said 79¢) | $+28.93 | $528.93 |
| polymarket-real | 1 | 1 | 100% | 86¢ (fair said 96¢) | $+2.23 | $502.23 |
| polymarket-safe | 15 | 13 | 87% | 69¢ (fair said 79¢) | $+57.38 | $557.38 |

Accounts ending in -6pct copy the same trades with 6% bets instead of 3%.

**How to read it:** the price you pay is what the market thinks the odds are. If the win rate ends up higher than the average price paid (after ~30+ trades), the rules beat the market. If not, there's no edge.

## Last 25 trades

| Window ends (UTC) | Venue | Side | Min left | Paid | Fair | Result | P&L |
|---|---|---|---|---|---|---|---|
| 12-19T08:15 | polymarket | up | 4.34 | 88¢ | 98¢ | WIN | $+2.25 |
| 12-19T08:15 | kalshi | up | 4.34 | 89¢ | 98¢ | WIN | $+2.06 |
| 12-19T07:45 | polymarket | up | 5.97 | 64¢ | 73¢ | LOSS | $-19.03 |
| 12-19T07:45 | kalshi | up | 5.93 | 69¢ | 80¢ | LOSS | $-19.04 |
| 12-19T07:30 | kalshi | up | 4.99 | 68¢ | 77¢ | WIN | $+8.22 |
| 12-19T06:30 | kalshi | down | 3.32 | 64¢ | 73¢ | WIN | $+9.62 |
| 12-19T01:15 | kalshi | up | 3.69 | 51¢ | 59¢ | WIN | $+16.53 |
| 12-18T21:30 | kalshi | up | 5.97 | 62¢ | 74¢ | WIN | $+10.17 |
| 12-18T21:15 | kalshi | down | 3.45 | 82¢ | 91¢ | WIN | $+3.56 |
| 12-18T20:00 | polymarket | up | 2.51 | 57¢ | 70¢ | WIN | $+13.18 |
| 12-18T20:00 | kalshi | up | 2.52 | 55¢ | 69¢ | WIN | $+13.41 |
| 12-18T13:30 | polymarket | down | 5.2 | 63¢ | 72¢ | WIN | $+9.90 |
| 12-18T13:15 | polymarket | down | 5.6 | 69¢ | 77¢ | WIN | $+7.37 |
| 12-18T13:15 | kalshi | down | 5.61 | 67¢ | 76¢ | WIN | $+7.86 |
| 12-18T07:45 | polymarket | up | 5.62 | 60¢ | 70¢ | LOSS | $-18.51 |
| 12-18T07:45 | kalshi | up | 5.63 | 61¢ | 70¢ | LOSS | $-17.55 |
| 12-17T14:45 | polymarket | up | 5.88 | 70¢ | 83¢ | WIN | $+7.13 |
| 12-17T14:45 | kalshi | up | 5.88 | 70¢ | 85¢ | WIN | $+6.84 |
| 12-17T12:45 | polymarket | down | 3.87 | 68¢ | 76¢ | WIN | $+7.92 |
| 12-17T12:45 | kalshi | down | 3.87 | 67¢ | 77¢ | WIN | $+7.86 |
| 12-17T07:15 | polymarket | up | 3.68 | 67¢ | 75¢ | WIN | $+8.17 |
| 12-17T07:15 | kalshi | up | 3.69 | 67¢ | 76¢ | WIN | $+7.86 |
| 12-16T22:45 | kalshi | up | 2.04 | 52¢ | 71¢ | WIN | $+14.33 |
| 12-16T20:45 | polymarket | down | 4.4 | 63¢ | 71¢ | WIN | $+9.54 |
| 12-16T14:45 | polymarket | up | 5.76 | 81¢ | 89¢ | WIN | $+3.76 |

## Pair idea (both sides under 45¢): seen 0 times


## What if the cents rule were different? (replay of every logged price check, $12 per trade)

| Venue | Cutoff | Trades | Wins | Losses | P&L |
|---|---|---|---|---|---|
| kalshi | 0c | 272 | 230 | 42 | $-63.29 |
| kalshi | 1c | 151 | 118 | 33 | $-64.80 |
| kalshi | 2c | 102 | 75 | 27 | $-75.70 |
| kalshi | 3c | 69 | 50 | 19 | $-38.86 |
| kalshi | 4c | 48 | 37 | 11 | $+19.84 |
| kalshi | 5c | 37 | 29 | 8 | $+33.47 |
| kalshi | 6c | 24 | 18 | 6 | $+24.61 |
| kalshi | 7c | 19 | 15 | 4 | $+31.37 |
| kalshi | 8c | 16 | 12 | 4 | $+29.65 |
| kalshi | 9c | 12 | 9 | 3 | $+26.46 |
| kalshi | 10c | 9 | 7 | 2 | $+28.85 |
| polymarket | 0c | 300 | 257 | 43 | $+59.00 |
| polymarket | 1c | 178 | 142 | 36 | $+22.26 |
| polymarket | 2c | 131 | 100 | 31 | $+0.40 |
| polymarket | 3c | 94 | 72 | 22 | $+49.88 |
| polymarket | 4c | 68 | 51 | 17 | $+42.62 |
| polymarket | 5c | 50 | 37 | 13 | $+44.24 |
| polymarket | 6c | 40 | 32 | 8 | $+100.73 |
| polymarket | 7c | 34 | 29 | 5 | $+119.55 |
| polymarket | 8c | 32 | 27 | 5 | $+114.51 |
| polymarket | 9c | 26 | 21 | 5 | $+81.45 |
| polymarket | 10c | 24 | 19 | 5 | $+77.31 |

## Does a bigger discount win more? ($12 per trade, one per window per bucket)

| Venue | Discount vs fair | Trades | Wins | Win rate | Avg paid | P&L |
|---|---|---|---|---|---|---|
| kalshi | below fair (no discount) | 466 | 377 | 81% | 83c | $-205.16 |
| kalshi | 0-2c | 254 | 221 | 87% | 88c | $-36.18 |
| kalshi | 2-4c | 85 | 63 | 74% | 79c | $-91.73 |
| kalshi | 4-6c | 37 | 27 | 73% | 78c | $-33.85 |
| kalshi | 6-8c | 15 | 11 | 73% | 74c | $-4.14 |
| kalshi | 8-10c | 10 | 7 | 70% | 68c | $-1.07 |
| kalshi | 10-15c | 7 | 5 | 71% | 66c | $+6.30 |
| kalshi | 15c+ | 4 | 4 | 100% | 60c | $+34.74 |
| polymarket | below fair (no discount) | 558 | 455 | 82% | 83c | $-198.01 |
| polymarket | 0-2c | 264 | 234 | 89% | 88c | $+40.14 |
| polymarket | 2-4c | 103 | 81 | 79% | 79c | $-26.52 |
| polymarket | 4-6c | 49 | 37 | 76% | 77c | $-15.11 |
| polymarket | 6-8c | 24 | 19 | 79% | 73c | $+26.55 |
| polymarket | 8-10c | 13 | 12 | 92% | 71c | $+43.00 |
| polymarket | 10-15c | 17 | 13 | 76% | 67c | $+22.87 |
| polymarket | 15c+ | 11 | 10 | 91% | 53c | $+90.23 |

## Head-to-head since Dec 14, 12:55 AM ET: hold to the end vs sell if it doubles (both 3%)

| Venue | Rule | Trades | Wins | Losses | Sold early | P&L |
|---|---|---|---|---|---|---|
| kalshi | Hold to the end | 22 | 19 | 3 | 0 | $+117.10 |
| kalshi | Sell if it doubles | 22 | 19 | 3 | 19 | $+103.68 |
| kalshi | 70%+ only (from Dec 14 7 PM) | 15 | 13 | 2 | 0 | $+56.35 |
| kalshi | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 13 | 11 | 2 | 0 | $+41.59 |
| kalshi | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 22 | 16 | 6 | 0 | $+4.05 |
| kalshi | Calibrated formula, 8c (from Dec 17 3 AM) | 17 | 11 | 6 | 0 | $-11.86 |
| kalshi | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 2 | 1 | 1 | 0 | $-13.35 |
| polymarket | Hold to the end | 20 | 18 | 2 | 0 | $+108.62 |
| polymarket | Sell if it doubles | 20 | 18 | 2 | 16 | $+104.44 |
| polymarket | 70%+ only (from Dec 14 7 PM) | 15 | 13 | 2 | 0 | $+57.38 |
| polymarket | Careful: 70%+, skip choppy, cool-off (from Dec 15) | 12 | 10 | 2 | 0 | $+33.94 |
| polymarket | Mix: 5c Kalshi / 7c Polymarket cutoff (from Dec 15 8:30 PM) | 12 | 10 | 2 | 0 | $+28.93 |
| polymarket | Calibrated formula, 8c (from Dec 17 3 AM) | 17 | 10 | 7 | 0 | $-43.48 |
| polymarket | Realistic fills: delayed, room 2c, depth-capped (from Dec 17 night) | 1 | 1 | 0 | 0 | $+2.23 |

## Fill-delay check: would a slower order still get our price?

| Venue | Buys checked | Still fills a few seconds later | Share |
|---|---|---|---|
| kalshi | 27 | 14 | 52% |
| polymarket | 23 | 12 | 52% |

## $10 to $37.70 daily challenge (all-in, pretend money)

Finished days: 12, hit the target: 2, busted: 0

- Today on kalshi: $0.40 after 3 trades (active); started with $10.00, you'd have added $19.52 so far
- Today on polymarket: $0.15 after 1 trades (active); started with $10.00, you'd have added $29.46 so far
