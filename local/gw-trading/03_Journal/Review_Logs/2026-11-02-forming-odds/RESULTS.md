# Forming 3-Day bar odds: results (2026-11-02)

The protocol is in `PREREGISTRATION.md`, and it was followed as written. The script is `forming_odds.py`, the full table is `forming_odds_results.txt`, and the 528,024 cases are in `forming_cases.csv`.

**Check before the run:** the forming-bar math matched the feed's live 3-Day score on all 78 names tested from the 10/30 board.

## Stocks (300 random tickers, 2019 to 2026). Every cell passed the display rule.

How often the forming bar's onset fires:

| Forming | Sessions left | Fires this close | Fires within 2 closes |
|---|---|---|---|
| 4/4 | 1 | 87% | 92% |
| 4/4 | 2 | 79% | 85% |
| 3/4 | 1 | 13% | 37 to 38% |
| 3/4 | 2 | 19% | 36 to 40% |
| 2/4 | 1 or 2 | 3 to 7% | 20 to 24% |

Calls and puts match within 3 points. Both halves of the data match within 2 points.

## Indexes (Dow, Nasdaq, S&P pooled)

The index data starts in 2017, not 2010 as planned. There's no earlier data on file.

- **Forming 2/4 and 3/4:** these passed the display rule for calls, plus 2/4 for puts.
  - Calls, 3/4 with 2 sessions left: 23% this close, 51% within 2 closes.
- **Forming 4/4 failed the display rule on both sides.** Each cell has only 127 to 175 cases, under the pre-registered 200.
  - The raw rates were 74 to 91%.
  - They will not be shown. The card says there are too few past cases.
- **Puts 3/4 also failed** (fewer than 200 cases, and the halves split 15% vs 24%).

## What it means for the board

- **A stock forming 4/4 usually fires: about 8 in 10.** That's why "Fires next close" is the best lane.
- **A stock forming 3/4 fires at the next close about 2 in 10 times**, and within two closes about 4 in 10. "Forming 3/4" is much further from a trade than it looks.
- **No "likely" odds for an index forming 4/4.** The history is too short to clear the bar set before the run. Getting there would need index data before 2017, as a new pre-registered run.

There is no rule change. These odds are display only.
