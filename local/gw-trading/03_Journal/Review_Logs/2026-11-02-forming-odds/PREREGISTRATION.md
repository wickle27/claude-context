# Forming 3-Day bar odds (pre-registered 2026-11-02, before any results)

**Purpose:** a "likely date" on the dashboard. This is descriptive only. It adds no rule, no gate and no tier.

## Question

The dashboard shows the forming 3-Day bar's score (0-4 your way) with 1 or 2 sessions left before it closes. How often does that bar:

- **A:** close 4/4 your way (the onset fires at this close)?
- **B:** close 4/4 at this close or the next one?

## Setup

- **Bars:** the GW 3-Day bars from `gw_alignment_test.groups` (anchor 2026-07-29), scored by `gw_scan.compute` exactly as `tf_scores` does. The forming bar is the first 1 or 2 days of a bar, aggregated (open first, high max, low min, close last, volume sum). The indicators run on all earlier closed bars plus that partial bar.
- **Days left:** 2 when 1 day is in the bar, 1 when 2 days are in.
- **Condition:** the prior closed 3-Day bar was below 4/4 your way, so it matches ON DECK and BUILDING names that have not fired yet.
- **Sides:** calls (bull score) and puts (bear score), reported separately.
- **Stocks:** a random sample of 300 tickers from `entry_timing/history` (seed 7, at least 600 daily rows). Bars dated 2019-01-01 to 2026-09-01.
- **Indexes:** $INDU, $COMPQ, $SPX from `entry_timing/market`, all bars 2010-01-01 to 2026-09-01, pooled.
- **Cells:** side × days left (1, 2) × forming score (2, 3, 4).

## Display rule, fixed before results

A cell's odds go on the dashboard only if:

1. it has at least 200 cases, and
2. both halves (before 2023, and 2023 on) are within 10 percentage points of the pooled rate.

Otherwise the card shows the earliest date only.

The odds are rounded to the nearest 10%, written as "about N in 10".
