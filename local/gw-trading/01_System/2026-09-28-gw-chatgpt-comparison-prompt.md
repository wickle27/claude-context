# Prompt: Independent Review of My GW Trading Findings

Copy everything below the line into ChatGPT.

---

## Your role

Act as a skeptical quantitative trading reviewer. I trade options with the Gary Williams (GW) four-indicator confluence system. Another AI built and backtested my workflow. I want your independent read. Do not agree by default. Challenge the method, the numbers, and the conclusions.

## The system (definitions, verified to the cent against AlchemCharts)

**Four indicators per timeframe. Score = how many point the same way (0 to 4):**

| Indicator | Settings |
|---|---|
| Christmas Cross | SMA 2 vs SMA 3 shifted 3 bars |
| StochRSI | 13 / 21 / 3 / 5 |
| MACD | 8 / 21 / 5 |
| DMI | 5 |

**Other definitions:**
- Bands: BU/BL = MA21 ± 2 × std of 21 closes.
- Timeframes: Monthly, 8-Day (8 trading days), Weekly (Monday-anchored), 3-Day, Daily, 233-minute.
- SLI = a fresh 3/4 or 4/4 handshake on the 233-minute candle. This is Gary's entry trigger.
- Gate 0 = the 233-minute read on the Dow, Nasdaq and S&P 500 before any trade.
- SPENT = Daily StochRSI %K ≥ 80 (calls) or ≤ 20 (puts).

**My risk rules:** 21 to 45 DTE, $1,000 max premium, 2 open trades max, 50% option stop, day-5 review.

## What we tested and found

**Data:** Daily closed bars, 2019 to 2026. Returns are on the underlying stock, not option P&L. Intraday (233-minute) data only goes back about 3 years.

**1. The 3-Day turn is the earliest useful signal.**
- "Turn" = the 3-Day hits 4/4 your way.
- The best stage is when the Weekly and 8-Day are NOT both 3/4+ yet. When both are already aligned, the move is usually late.
- The Daily was spent a median 2 to 3 days after the 3-Day turn.

**2. The market must turn with the stock.** Market GOOD = QQQ 3-Day 4/4 your way, and QQQ Weekly + 8-Day not both aligned yet.

| Calls test | Setups | Win at 20 days | Avg move at 20 days |
|---|---|---|---|
| 231 stocks, every turn | 11,097 | 57% | +1.91% |
| 231 stocks, turn + market GOOD | 1,696 | 67% | +5.35% |
| 1,047 stocks, every turn | 38,477 | 54% | +1.03% |
| 1,047 stocks, turn + market GOOD | 9,774 | 63% | +3.80% |

- Calls win rate by year (231 stocks, with filter): 2019 79%, 2020 74%, 2021 44%, 2022 63%, 2023 81%, 2024 62%, 2025 67%, 2026 54%.
- **Puts: no edge.** 43% with the market filter vs 44% without.

**3. Gate 0 (233-minute on 3 indexes) showed no edge over 3 years (715 days).**
- WITH Gate 0: -0.61% at 5 days. AGAINST: -0.03%.
- A PUTS read on Gate 0 usually came before bounces.
- I changed Gate 0 from a hard stop to a caution.

**4. SPENT at the turn did not underperform over 20 days.** I changed SPENT from a block to half size ($500).

**5. Relative strength.** 63-day return vs QQQ, ranked 0 to 100. The top 20% helped calls only.

**6. Focus list.**
- Stocks that moved most reliably on the setup: n ≥ 6, positive in both 2019-22 and 2023-26.
- Examples: SOXL (17 setups, 82% win, +23.5% avg 20d), WDC (13, 92%, +14.4%), SITM (9, 89%, +19.9%).
- Out-of-sample: +8.79% vs +5.31% avg 20d for calls. Bigger swings, same win rate.
- Skip list (moved the wrong way): PLTR, SOFI, GME, BABA, MTCH on calls; MRNA on puts.

**7. Gary's community trades (Facebook group).**
- Of 22 September trades, only 6 had the full setup. Of 32 July trades, only 4.
- Every full setup moved the right way.
- Several wins (NUGT, JNUG, MSTR, NFLX calls) were against-trend bounces, likely on the 233 with short-dated options.
- The list is self-reported and curated.

**8. Current read (Friday 9/25 close).**
- QQQ calls: 3-Day 3/4, Weekly 3/4, 8-Day 3/4. Not turned.
- QQQ puts: 0/4, 0/4, 1/4.
- 200 names picked from 1,047. 188 are turning (134 puts, 54 calls). 12 are on the focus list.

## Known weaknesses (please attack these)

- **Survivorship bias:** the 1,047-stock universe is today's screen, so past losers that shrank or delisted are missing.
- **Stock returns, not options:** IV, theta and the 50% stop are not modeled in the win rates.
- **Signal overlap:** turns cluster in time, so the 9,774 setups are not independent. The effective sample is much smaller.
- **Gate 0:** only about 3 years of intraday data.
- **Focus list:** small n (6 to 17 per stock). Selection on past winners.
- **The market filter:** chosen after looking at the data.

## What I want from you

1. **Method review.** Name the three biggest flaws in how this was tested. For each, say how much it could inflate the 63% / +3.80% result and how to test it properly.
2. **Your read on each conclusion.** For conclusions 1 to 6, say AGREE, PARTLY, or DISAGREE, with one line of logic.
3. **Gate 0 and SLI.** Gary treats the 233 SLI as the entry trigger. Our test says Gate 0 adds nothing on a 5 to 20 day hold. Is that a fair test of his rule, or the wrong holding period?
4. **Options translation.** With a 3.8% average 20-day stock move and a 63% win rate, what delta and DTE make the math positive after theta, a 50% stop and a $1,000 cap? Show the logic.
5. **Puts.** Why might puts show no edge in 2019 to 2026? Is it the regime, the method, or the signal?
6. **What to test next.** Give the top 3 tests, ranked by value.

**Output format:** Tables and short bullets. No hype. Where you disagree, give the specific reason and the test that would settle it.
