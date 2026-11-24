# 2026-10-23 Opportunity Test v2: RS Leader lane, survivorship, Missed Movers

Research only. Approved by Oliver 2026-10-23 ("backtest what is needed"). No pipeline file changed.

## 1. RS definition (step5, rs_variants.txt). Lane = calls, no live tier, Weekly or Nothing turned
| RS filter | Signals | Days | Win 20 | Avg 20 | MAE | Years + |
|---|---|---|---|---|---|---|
| None | 20,958 | 665 | 54.4% | +1.39% | -5.84 | 7/8 |
| rs_rank >= 80 (pipeline field: 63d vs QQQ) | 1,669 | 433 | 57.1% | +2.63% | -7.26 | 8/8 |
| rs_rank >= 80 AND 0 majors GOOD | 1,297 | 356 | 60.0% | +3.94% | -6.63 | 8/8 |
| rs_rank >= 90 | 675 | 271 | 56.1% | +3.52% | -8.32 | 7/8 |
| RS rising vs falling (top 20% rs63) | 3,621 / 569 | | 57.7% / 52.7% | +2.33% / +1.64% | | 8/8 / 6/8 |
Best spec: rs_rank >= 80, 0 of 3 majors GOOD, RS rising. Uses the rs_rank already on the dashboard.

## 2. Survivorship (step7-8, survivorship_check.txt)
88 stocks removed from the S&P 500 2019-2026 (incl. SIVB, FRC, SBNY, WBA, XRX, FL), FMP history, same GW math (AAPL parity exact).
| Lane | Alive universe avg20 | Removed names avg20 | Combined |
|---|---|---|---|
| Core Calls A+/A/B | +4.07% | +2.82% | +3.99% |
| RS Leader | +2.72% | +0.19% | +2.59% |
| RS Leader, 0 majors | +3.76% | +0.50% | +3.57% |
| RS Leader, fresh Daily | +4.00% | -4.88% (22) | +3.36% |
Core holds up on failed names. RS lane does not. Real dead-name share is larger than 88 names, so haircut the RS lane to roughly +2% to +3%.

## 3. Capture rate (step6, capture_rate.txt)
Of 55,809 10%+ up-moves: 13.3% started near a 3-Day onset, 2.3% near a core tier, 0.5% near RS lane.
Share of signals followed by a 10%+ move your way / against: core 23.0% / 8.8%; RS lane 26.0% / 18.2%; no tier 14.7% / 11.7%.
The system is built for precision, not coverage. RS lane finds more big moves but with nearly 2x the big losses of core.

## 4. Live scan universe
Live feed scans about 380 names; the backtest edge was measured on 1,008. Example 10/23 movers not scanned live: LKQ, RHI, VZ, T, RIG.

## 5. Sources
Gary PDFs in 04_Education (542k words): no explicit "relative strength" text found. getmarketskills.com newsletters are paywalled. Barchart blocks automated access (robots).
