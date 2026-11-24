# Pre-registration: earnings blackout and option cost (2026-11-11)

Written BEFORE the test was run. Pass bars are fixed here. A result reported against a different bar is a deviation and must be labeled.
Research only. No pipeline, task, dashboard or rule file is changed by this test.
Running test count on this signal family: this is test 9 since 2026-10-30 (3 put tests, 7 gap tests counted as one batch, 3-Day + Daily, 2 repeat tests on 11/10).

## Data and code (unchanged from 2026-11-06)

- Signals: `Claude outputs/2026-11-06-gap-tests/events_3d.pkl` (every 3-Day onset 2010-2026), prices `hist_ext`, engine `lib.py`.
- Earnings dates: FMP stable earnings endpoint per ticker (`gw_scan.fetch_earnings`), saved to `earnings_dates.json` here.
- OOS = entry dates 2010-2018. IS = 2019-2026. Day-weighted = each entry date counted once.

## Populations (calls only)

- **P1 (primary): rule card.** Not late (Weekly and 8-Day not both 3/4+), Daily 4/4 at the onset, Daily %K under 80. Same as group D4F in the 11/06 report.
- **P2 (secondary): any not-late call onset** (group G0).

## Filter under test

- **EB (earnings blackout):** drop a signal if the stock has an earnings date on trading days 1 to 20 after entry (the full hold).
- Tickers with no earnings history from FMP for the year of the signal are dropped from BOTH the filtered and unfiltered groups, so the comparison is like for like. The share dropped is reported.
- Known limits, stated now:
  1. Historical report dates are used. Dates are normally announced weeks ahead, so this is a mild look-ahead.
  2. The option model holds IV constant. It cannot see IV rising into earnings or collapsing after. The test measures only what earnings do to the stock path. The real effect on a long option is likely worse than shown for names that report inside the hold.

## Data check (added 2026-11-11 before any result was seen)

A 3-ticker trial fetch showed some old FMP rows dated at quarter ends (03-31, 06-30), which look like fiscal period ends, not report dates.
- For each year, report the share of earnings dates that fall on the last 4 calendar days of a month.
- A ticker-year is usable only if under half of its dates that year are month-end dates. Unusable ticker-years are dropped from both groups.
- If under 50% of P1 signals in a period sit in usable ticker-years, that period's result is labeled UNRELIABLE and cannot support a PASS.

## Measures

- Option: contract C0 (ATM, 52 DTE), exit E0 (current exits) and E1 (no target), 6% round-trip cost. Model in `lib.py`.
- Stock: same-day edge (20-day move minus the average stock's move from the same date).

## Pass bar (P1, option C0/E0, day-weighted)

**PASS** needs all four:
1. EB group beats the unfiltered group by 2.0 points or more in OOS and in IS.
2. EB group's OOS option return is above 0 after the 6% cost.
3. EB keeps 40% or more of the entry dates in each period.
4. EB group has 100+ entry dates in each period.

**DROP:** improvement under 1.0 point in either period, or the sign of the improvement differs between periods.
Anything else = INCONCLUSIVE.

## Reporting only (no pass bar)

- Cost sensitivity: P1 with and without EB at round-trip costs of 3%, 6%, 10%, 15% and 20%.
- Signals that DO have earnings inside the hold, shown on their own.
- Current chains (`gw_pipeline/dashboard/etrade_options.json`, one snapshot): share of screened contracts with a bid-ask spread at or under 6% and 10%. A spread screen cannot be backtested: there is no historical chain data.
