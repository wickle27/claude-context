# Five trades the board would have shown as Ready (2026-10-30)

For backtesting on your own in AlchemCharts. Each one is a tier B call from the 2019-2026 backtest that would have sat in **Ready to trade** with every checkable gate green: 3-Day fired, market tier met, Daily not spent, no earnings inside the 20-session hold. Contract liquidity can't be replayed (no historical option quotes). Screenshots of the board on each date are in `2026-10-30-replays/`. Stock moves, not option results.

| Day 0 | Ticker | Tier | Market | Stock charts on day 0 (calls way) | Next earnings | 20 sessions | Best | Worst |
|---|---|---|---|---|---|---|---|---|
| 2/3/2025 | **ABBV** | B | Dow + S&P GOOD, home S&P | Weekly 3/4, 8-Day 1/4, 3-Day 4/4, Daily 4/4 (Weekly turned) | 4/25/2025 | +9.3% | +11.2% | -0.1% |
| 1/13/2026 | **DE** | B | Nasdaq + S&P GOOD, home S&P | Weekly 4/4, 8-Day 2/4, 3-Day 4/4, Daily 4/4 (Weekly turned) | 2/19/2026 | +22.7% | +22.7% | +1.8% |
| 1/13/2026 | **GPC** | B | Nasdaq + S&P GOOD, home S&P | Weekly 0/4 (4/4 against), 8-Day 0/4, 3-Day 4/4, Daily 4/4 | 2/17/2026 | +13.1% | +13.1% | 0.0% |
| 8/6/2026 | **AGI** | B | Dow + S&P GOOD, home S&P | Weekly 1/4 (3/4 against), 8-Day 1/4, 3-Day 4/4, Daily 4/4 | 10/28/2026 | +21.2% | +25.5% | +5.6% |
| 8/6/2026 | **ALSN** | B | Dow + S&P GOOD, home S&P | Weekly 3/4, 8-Day 2/4, 3-Day 4/4, Daily 4/4 (Weekly turned) | 11/2/2026 | +10.5% | +14.6% | +2.3% |

## How to replay each one

1. Set AlchemCharts to the session before day 0 and confirm the 3-Day bar closed 4/4.
2. Check the three majors on the 3-Day: the two listed GOOD should be 4/4 up and not late.
3. On day 0 at 1:23, read the closed 233 candle: fresh 3/4+ handshake? MA233 pointing up, price above?
4. Note the Daily: fresh cross or running? (All five were not spent.)
5. Walk forward: where were days 3 and 5? Did it hold the Daily floor? When would your 50% stop or a 3-Day turn against have hit?

## Keep it honest

These are winners on purpose, so you can see what a clean setup looks like. The same filters (tier B, Daily not spent, earnings clear) also catch losers. Pair this with `2026-10-30-setup-homework.md`, which shows same-day losers. Across all 2,836 tier B calls since 2019: 63% won, +3.34% average, about +1.1% better than the average stock.
