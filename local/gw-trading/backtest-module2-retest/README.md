# Module 2 re-scoped backtest, 2026-12-04 (leads only, not trade signals; no AI places trades)

Files for branch `grok/backtest-module2-retest` (not committed or pushed from the box):
- `../00-PREREG-MODULE2-RETEST-2026-12-04.md`: prereg, written 3:36 PM ET before results; hash in `PREREG-SHA256.txt`
- `../RESULTS-2026-12-04.md`: results and the frozen-baseline comparison
- `code/m2_backtest.py`: backtest (reads frozen `../data/work/full.pkl` and V1 code read only)
- `code/fetch_recent.py`: FMP 5-minute pull for the weeks of Nov 23 and Nov 30 (key read in code only)
- `code/shortlist.py`: evening green / yellow / red list. Run: `python3 code/shortlist.py YYYY-MM-DD` after pulling that week's 5-minute bars
- `shortlist-2026-12-03.md` and `.csv`: Dec 3 list
- `out/`: tables, funnel, splits, lead lists; `logs/`: run logs
- Not for the repo: `data/m5/` (raw FMP market data, rebuildable)

Pending: the Claude-dashboard gate note (a separate markdown in `/workspace/gw-backtest/`) waits for the gate comparison.
Frozen files (`../00-PREREG.md`, `../RESULTS.md`, `../code/`), `/workspace/gw-forward/` and the locked scanner were not changed (sha256 checked after the run).
