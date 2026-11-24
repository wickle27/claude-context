# 2026-10-23 Opportunity Test: more trade days without breaking the system

Research only. No rule is changed until Oliver approves. No pipeline file was edited.
Data: gw_pipeline/entry_timing/_market_home_signals.pkl (95,399 3-Day onsets, 1,008 stocks, 2019-01 to 2026-09)
plus entry_timing/history closes and the FMP daily cache (read-only). Parity: recomputed r20 matches the pipeline exactly.

## Headline
| Lane | Signals | Trade days | Days/yr | Win 20 | Avg 20 | Worst (MAE) | Years positive |
|---|---|---|---|---|---|---|---|
| Core Calls A+/A/B | 6,826 | 82 | ~16 (all tiers) | 63.5% | +4.07% | -5.09% | 8/8 |
| No tier, all calls | 43,134 | 736 | n/a | 54.4% | +1.22% | -5.76% | 7/8 |
| TEST: RS Leader (no tier, RS top 20%, Weekly/Nothing turned) | 1,432 | 386 | ~47 new | 55.9% | +2.75% | -7.65% | 8/8 |
| TEST: RS Leader, 0 majors GOOD | 1,183 | 319 | ~40 new | 58.1% | +3.79% | -6.99% | 8/8 |

RS = stock 63-session % change minus home index 63-session % change. Top 20% cut = +13.6 pts.

## Other findings
- Late entry: Calls A+ d8 +3.93%, Calls A d8 +4.98% (better than d0), Calls B d5 +1.15% / d8 -0.27%, Puts P1 d8 +3.80%.
- Calls A is negative at 5 and 10 sessions (-0.38%, -0.30%) and only pays at 20 (+3.57%). A day-5 cut hurts A.
- Short holds do not rescue no-tier names: +0.40% at 5 sessions.
- Puts: 1,226 off-market groups tested. No usable put lane.
- RS dose-response is monotonic (50th pct +1.80% ... 95th pct +5.61%), MAE deepens with it.

## Caveats
1. Survivorship: universe is today's listed stocks. Strong-RS longs gain most from this bias.
2. Momentum: drift-adjusted edge is +0.5% to +1.6%. Part of the move is strong stocks staying strong.
3. Drawdown: -7.0% vs -5.1% core. More 50% option stops.
4. Multiple testing: 1,111 call groups tested. Mitigated by both halves, 8/8 years, monotonic RS.
5. Live: 4 lane signals so far (SPOT, ADBE, HUBS, ABNB), none graded.

Files: step1_enrich.py, step2_lanes.py (lane_test.txt), step3_rs_check.py (rs_lane_check.txt), step4_live_check.py (live_check.txt, live_signals_with_rs.csv).
