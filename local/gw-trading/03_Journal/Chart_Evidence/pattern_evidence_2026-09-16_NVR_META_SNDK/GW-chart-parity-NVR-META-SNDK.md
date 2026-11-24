# Supplied chart comparison — September 17, 2026

Purpose: software acceptance against the archived September 16 staging CSV. This is not a live trade validation or a production-switch approval. Oliver supplied NVR PUTS, META CALLS, and SNDK with no direction.

## Confirmed comparison

Values below come from the selected September 16 Daily data boxes, not the latest quote strip or right-edge tags.

| Ticker | AlchemCharts Daily K / D | Archived scanner K / D | Finding |
|---|---|---|---|
| NVR | 62.46 / 37.44 | 62 / 37 | Matches displayed whole-number precision |
| META | 100.00 / 95.20 | 100 / 95 | Matches displayed whole-number precision |
| SNDK | 0.00 / 39.50 | 0 / 39 | Matches displayed whole-number precision |

This validates these six displayed Daily oscillator values only. It does not validate all indicators, bar construction, freshness, higher-timeframe scores, or trade eligibility.

Archived classifications: NVR PUTS / APPROACHING / BUILDING; META CALLS / CHAIN OPEN but SPENT; SNDK MIXED / WATCH with Monthly missing. These remain scanner classifications, not chart-confirmed trade verdicts. SNDK's supplied direction remains unspecified.

## Session mismatch resolved in code

All three supplied 233-minute data boxes say September 16, 1:23 PM–4:00 PM. The CSV says September 16 13:23 ET. In staged gw_pipeline/gw_sli_scanner.py, _build_233min_bars timestamps bars by their CLOSE, and _entry_233_view ends the series at the 9:30 AM–1:23 PM entry bar. These are different candles.

| Ticker | Supplied afternoon K / D | Scanner morning K / D |
|---|---|---|
| NVR | 67.46 / 83.02 | 84 / 82 |
| META | 94.59 / 91.58 | 95 / 89 |
| SNDK | 0.22 / 1.13 | 0 / 2 |

Do not classify these differences as formula errors or claim intraday parity. The earlier request for the bar labeled 13:23 was ambiguous: it should have requested the session ending at 13:23.

## Higher-timeframe limitations

The supplied Monthly boxes show September 1, Weekly September 13, and 8-Day September 10 with partial progress (6/8). These are developing periods relative to the archived September 16 run; the release uses completed periods. The 3-Day boxes show September 15 (3/3), requiring matching aggregation boundaries and as-of time before comparison. Current higher-frame values therefore cannot establish parity with archived closed-frame classifications.

SNDK's Monthly chart displays some oscillator values but lacks several longer-history averages/bands. The scanner reports Monthly unavailable. That difference needs an indicator-history/warm-up investigation; it is neither evidence of total chart data absence nor proof of a scanner calculation defect. Monthly is context, not an operational elephant gate.

## Follow-up: matching morning panels received

Oliver subsequently supplied all three September 16 9:30 AM–1:23 PM data boxes. The session mismatch is resolved. No repeat screenshots are needed for this comparison.

| Ticker | AlchemCharts morning K / D | Archived scanner K / D | Result |
|---|---|---|---|
| NVR | 81.42 / 81.55 | 84 / 82 | Material disagreement: chart K below D, scanner K above D |
| META | 95.51 / 89.03 | 95 / 89 | Close, same K-above-D state, but not exact whole-number rounding parity (chart K would round to 96) |
| SNDK | 0.22 / 3.27 | 0 / 2 | Same K-below-D state; D discrepancy exceeds display rounding |

Additional supplied morning facts, for subsequent offline diagnostics:

| Ticker | Open / High / Low / Close | MA2 / displaced MA3 | MACD / Signal / Histogram | -DI / +DI |
|---|---|---|---|---|
| NVR | 6270.03 / 6323.15 / 6201.61 / 6216.71 | 6237.08 / 6239.18 | -12.34 / -23.81 / 11.47 | 22.13 / 18.66 |
| META | 679.90 / 685.31 / 674.29 / 677.23 | 673.49 / 658.72 | 24.62 / 23.97 / 0.66 | 3.39 / 46.16 |
| SNDK | 1549.74 / 1560.58 / 1519.54 / 1529.97 | 1529.26 / 1586.10 | -23.40 / -3.27 / -20.13 | 35.76 / 15.04 |

Code inspection confirms intraday reconstruction groups entire five-minute rows around a 233-minute boundary. Five-minute input cannot resolve an exact 1:23 PM split inside a five-minute interval. This is a concrete reconstruction limitation to investigate, not a proven sole cause of these differences. Feed prices, history, and indicator initialization also require checking. Do not tune indicator constants to force these three screenshots to match.

Acceptance remains incomplete, particularly because NVR changes the oscillator's directional relationship. FMP remains screening context; these results do not validate entry signals. No production or scheduled-task change was made.

Follow-up screenshot identifiers: SNDK 5f5eaf6a-a2c9-42eb-98b2-b5f87fcf9c09; META 7b8ad4a3-ae84-42f0-86a0-d25a0a363fd4; NVR b2ce3c10-dcca-4288-b28f-0df23789b3f8 (original clipboard PNGs).

## Original next-evidence list (item 1 now satisfied) and remaining work

1. Supply only the three ticker 233-minute panels with the data box on September 16, 9:30 AM–1:23 PM. Do not resend the Daily panels. This is the next intraday software comparison, not complete six-timeframe acceptance.
2. For full higher-frame acceptance, match the archived closed-period dates using saved data and request only any exact prior-period data boxes still needed.
3. Investigate SNDK warm-up/history behavior without changing Oliver's stated direction or approved lists.
4. Complete the already identified evening bridge/schema and weekly universe-approval integration checks, then controlled dry-run acceptance of the patched candidate before any production promotion.

Three index panels and prior ticker entry candle evidence are required for a separate final trading-system review, not for this limited software comparison. No trade verdict, journal entry, live Sheet change, task change, email/SMS send, or production change was performed for this comparison.

Evidence: six supplied clipboard screenshots; staging/gw_pipeline/gw_scan_2026-09-16_morning.csv; staged gw_pipeline/gw_sli_scanner.py bar construction and entry-window selection; current source authority and indicator definitions.
