# Blind Backtest Prompt for ChatGPT

**How to use**
1. Start a NEW ChatGPT chat. Use a model with data analysis (Python) turned on.
2. Upload `gw_daily_history_2026-09-28.zip` (same folder as this file).
3. Paste everything below the line.
4. Do NOT paste the other prompt (the comparison one) or any of Claude's numbers until ChatGPT has reported its results.
5. Bring ChatGPT's result tables back to Claude. The answer key stays on your computer.

---

## Task

You are an independent quant researcher. Replicate a backtest from the specification below, using ONLY the attached data. I am not giving you anyone's results on purpose. Follow the spec exactly. Where the spec is silent, choose the most conservative option (no look-ahead) and list the assumption.

**Work in two steps:**
- **Step 1:** Reply with your implementation plan and every assumption. Then stop and wait for me to say "run".
- **Step 2:** Run it and report the tables in the exact format at the end.

Process the files in chunks if the sandbox times out. Save intermediate results to disk so a timeout doesn't lose work.

## Data

- `history/*.csv`, one file per ticker: `date,Open,High,Low,Close,Volume`. Daily bars from 2017 through 2026-09-25.
- Use every ticker with at least 600 rows.
- `QQQ` is the market proxy. Exclude it from the stock results.
- Compute indicators on all history. Count signals only on dates on or after **2019-01-01**.

## Timeframes (built from each ticker's own daily rows)

Aggregate each group as: Open = first, High = max, Low = min, Close = last, Volume = sum.

| Timeframe | Grouping rule |
|---|---|
| Daily (D) | Each row |
| Weekly (W) | Calendar week starting Monday |
| 3-Day (3D) | Groups of 3 trading rows. Let `p` = position of the first row dated on or after 2026-07-29. Group = `(row_position - p) // 3` (floor division, so it works before and after that date) |
| 8-Day (8D) | Same as 3-Day, with 8 rows and anchor date 2026-07-27 |

## Indicators (computed on each timeframe's bar series)

| Indicator | Exact definition | Bullish when | Bearish when |
|---|---|---|---|
| Christmas Cross | MA2 = SMA(2) of close. MA3 = SMA(3) of close, shifted forward 3 bars | MA2 > MA3 | MA2 < MA3 |
| StochRSI 13/21/3/5 | RSI(13), Wilder smoothing: EWM alpha 1/13, adjust=False, min_periods 13. RSI = 100 when avg loss = 0. Raw = (RSI − min21) / (max21 − min21) × 100 over 21 bars; raw = 50 when the range is 0. K = SMA(3) of raw. D = SMA(5) of K | K > D | K < D |
| MACD 8/21/5 | MACD = EMA(8) − EMA(21) of close (span, adjust=False). Signal = EMA(5) of MACD. Histogram = MACD − Signal | Histogram > 0 | Histogram < 0 |
| DMI 5 | Standard +DM / −DM and True Range. Wilder smoothing EWM alpha 1/5, adjust=False, min_periods 5. +DI = 100 × smoothed +DM / smoothed TR; −DI likewise | +DI > −DI | +DI < −DI |

- **Bull score** = count of bullish (0 to 4). **Bear score** = count of bearish (0 to 4).
- Leave the score blank until all indicators have values.

## No look-ahead: which bar each day sees

For each daily row `t` and each timeframe, use the score of the **last fully closed bar before the bar that contains day t** (the previous bar). For the Daily timeframe, this is day t−1. Entry is at the **close of day t**.

## Signals

- **Calls onset:** 3-Day bull score = 4 on day t, and < 4 on the previous row (same ticker).
- **Puts onset:** same, using the bear score.

**Stage at the signal** (using the Weekly and 8-Day score in the trade's direction):

| Stage | Rule |
|---|---|
| NOTHING TURNED | W ≤ 2 and 8D ≤ 2 |
| WEEKLY TURNED | W ≥ 3 and 8D ≤ 2 |
| 8D ONLY | W ≤ 2 and 8D ≥ 3 |
| ALL TURNED | W ≥ 3 and 8D ≥ 3 |

**Market GOOD on day t:**
- Calls: QQQ 3-Day bull score = 4, AND NOT (QQQ Weekly bull ≥ 3 and QQQ 8-Day bull ≥ 3).
- Puts: the mirror image, using bear scores.

**Spent at signal:** Daily %K (from the previous Daily bar, same as the score rule) ≥ 80 for calls, ≤ 20 for puts.

## Outcomes

- `r10`, `r20` = close[t+10] / close[t] − 1 and close[t+20] / close[t] − 1, in %, counting trading rows. Flip the sign for puts, so positive always means "moved your way".
- Drop signals without 20 forward rows.
- **Win** = r20 > 0.
- **MFE** = best close in rows t+1 to t+20 vs close[t], your way. **MAE** = worst close in that window, your way.

## Focus list

Per ticker and side, using **market-GOOD signals only**:
- Keep tickers with n ≥ 6 whose average r20 is positive in BOTH 2019–2022 and 2023–2026.
- Rank by (avg r20 × win rate). Report the top 15 per side.
- Also report the 8 worst tickers per side by average r20 (n ≥ 6).

## Report in exactly this format

**A. Checks**
- Tickers used (≥ 600 rows, excluding QQQ): __
- QQQ scores as seen on 2026-09-25, 2025-04-21, and 2024-08-05: 3D bull/bear, W bull/bear, 8D bull/bear.

**B. Main table** (one row per line, per side)

| Side | Filter | n | Win r20 % | Avg r20 % | Win r10 % | Avg r10 % | Avg MFE % | Avg MAE % |
|---|---|---|---|---|---|---|---|---|
| Calls | All onsets | | | | | | | |
| Calls | Market GOOD | | | | | | | |
| Calls | Market NOT good | | | | | | | |
| Puts | All onsets | | | | | | | |
| Puts | Market GOOD | | | | | | | |
| Puts | Market NOT good | | | | | | | |

**C. By stage × market GOOD / NOT good** (calls and puts): n, win r20, avg r20.

**D. Spent vs not spent at signal, market GOOD only:** n, win r20, avg r20.

**E. Calls, market GOOD, by year 2019 to 2026:** n, win r20, avg r20.

**F. Focus list and worst list, both sides:** ticker, n, win r20, avg r20, avg MAE, avg r20 in 2019–22 / 2023–26.

**G. Your independent read** (only after A to F):
- Which results you trust least, and why.
- The effective sample size, given that signals cluster on the same dates.
- Whether survivorship bias (today's ticker list) could explain the result.
- One test you would add.
