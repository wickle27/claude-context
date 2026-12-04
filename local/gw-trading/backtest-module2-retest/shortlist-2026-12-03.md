# Module 2 evening short list, Thu 2026-12-03 close (green / yellow / red)

**Leads only, not trade signals. No AI places trades.** Oliver's chart reads decide. Nothing here changes the locked evening scanner.

- Built Fri 2026-12-04, about 3:40 PM ET, by `code/shortlist.py 2026-12-03` (rules fixed in `../00-PREREG-MODULE2-RETEST-2026-12-04.md` section 8). Full rows: `shortlist-2026-12-03.csv`. Log: `logs/shortlist-2026-12-03.log`.
- Bar used: the 16:00 233 bar of Thu Dec 3 and the Dec 3 Daily. Dec 4 was not closed when this ran.
- Data: Daily from `/workspace/gw-shortlist/data/daily/` (read only). 5-minute bars: frozen cache to Nov 20 plus a new FMP pull for the weeks of Nov 23 and Nov 30 (774 of 774 fetched, 0 errors; `logs/fetch_recent.log`), saved in `data/m5/` of this folder.
- Universe: the 384-name scan list (tighter list of names Oliver watches not found). 381 had a Dec 3 bar; BIPC, DDS, TECH had no Dec 3 daily bar (`out/shortlist-skipped-2026-12-03.csv`).
- Short list = movers top third with a $2+ 15-session average move (Notes p.12 to 13 proxy; autowave not coded): **128 names**.
- **Market 233 SLI on Dec 3:** puts yes (^DJI and ^GSPC 3/4 down on the 16:00 bar), calls no (^IXIC 2/4 up, others 0/4). So no call row can pass the market item today.

## Color counts (short list names, each name has a calls row and a puts row)
| Color | Rule | Calls | Puts | Total |
|---|---|---|---|---|
| Green | All coded items AND Oliver's weekly candle call and autowave read | 0 | 0 | **0** |
| Yellow (a) | All coded items pass; Oliver reads pending | 0 | 2 | **2** |
| Yellow (b) | Stock 233 SLI passes, exactly one of Daily SLI, 3+ hard support, market 233 SLI fails | 0 | 3 | **3** |
| Red | No stock 233 SLI, or 2+ coded items fail | 128 | 123 | **251** |

- **No row can be Green.** The weekly candle call (Notes p.31 to 32: "A call of doji, IDK, or the opposite color instantly means no trade entry!") and the autowave read are Oliver's. They are unknown here. Yellow (a) rows become Green only if Oliver's weekly call matches the SLI color and his autowave read agrees.
- Yellow (b) here needs the stock 233 SLI, so it gives 3 rows, not the 82 near-misses of the dashboard draft's Yellow (b) on Dec 3 (count from the brief; no local file holds it).
- 8-Day + Weekly alignment is shown as a consideration, not a blocker (dashboard colors, Oliver Dec 4 2:07 PM ET). The locked scanner still uses 8-Day AND Weekly as a hard gate; its Dec 3 list (`/workspace/gw-shortlist/lists/2026-12-03.csv`) has no rows.
- Backtest context: this exact coded rule set (M2) was DROP at 5 sessions on both sides (`../RESULTS-2026-12-04.md`). Treat these rows as names to look at, not as names that are expected to move.

## Yellow (a): all coded items pass, Oliver reads pending
| Ticker | Side | Close 12/3 | 233 SLI n/4 | Daily SLI n/4 | Hard support | Market 233 SLI | Missing (coded) | Weekly state | 8-Day state | 8-Day + Weekly | 15-day avg move $ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| APP | puts | 400.83 | 4 | 3 | 7 | True | none coded | 0 | 0 | not both | 13.21 |
| HUBS | puts | 191.42 | 3 | 3 | 4 | True | none coded | 4 | 3 | both 3+ | 7.15 |

## Yellow (b): one coded item fails
| Ticker | Side | Close 12/3 | 233 SLI n/4 | Daily SLI n/4 | Hard support | Market 233 SLI | Missing (coded) | Weekly state | 8-Day state | 8-Day + Weekly | 15-day avg move $ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| META | puts | 627.51 | 3 | 2 | 7 | True | Daily SLI | 4 | 4 | both 3+ | 14.74 |
| ADSK | puts | 237.1 | 4 | 0 | 6 | True | Daily SLI | 2 | 0 | not both | 4.81 |
| AMZN | puts | 258.78 | 3 | 1 | 5 | True | Daily SLI | 2 | 3 | not both | 5.61 |

## Red rows that have a stock 233 SLI (2+ coded items fail), for reference
| Ticker | Side | Close 12/3 | 233 SLI n/4 | Daily SLI n/4 | Hard support | Market 233 SLI | Missing (coded) | Weekly state | 8-Day state | 8-Day + Weekly | 15-day avg move $ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DE | calls | 665.79 | 3 | 1 | 8 | False | Daily SLI, market 233 SLI | 0 | 1 | not both | 12.55 |
| TXN | calls | 294.63 | 3 | 1 | 6 | False | Daily SLI, market 233 SLI | 0 | 1 | not both | 11.39 |
| AXON | calls | 360.56 | 3 | 0 | 4 | False | Daily SLI, market 233 SLI | 1 | 0 | not both | 10.96 |
| LIN | calls | 528.14 | 4 | 1 | 3 | False | Daily SLI, market 233 SLI | 4 | 4 | both 3+ | 5.01 |
| MOD | calls | 148.01 | 3 | 0 | 3 | False | Daily SLI, market 233 SLI | 3 | 1 | not both | 6.43 |
| UTHR | calls | 564.75 | 3 | 0 | 3 | False | Daily SLI, market 233 SLI | 2 | 4 | not both | 10.72 |
| AMAT | calls | 344.08 | 3 | 1 | 2 | False | Daily SLI, 3+ hard support, market 233 SLI | 1 | 0 | not both | 16.65 |
| LRCX | calls | 210.94 | 3 | 1 | 2 | False | Daily SLI, 3+ hard support, market 233 SLI | 1 | 0 | not both | 9.96 |
| ADI | calls | 365.89 | 3 | 0 | 1 | False | Daily SLI, 3+ hard support, market 233 SLI | 0 | 0 | not both | 16.84 |
| ISRG | calls | 419.0 | 4 | 0 | 1 | False | Daily SLI, 3+ hard support, market 233 SLI | 1 | 3 | not both | 8.12 |
| FDS | puts | 324.19 | 3 | 1 | 2 | True | Daily SLI, 3+ hard support | 2 | 1 | not both | 4.45 |
| SNOW | puts | 283.61 | 3 | 1 | 2 | True | Daily SLI, 3+ hard support | 3 | 4 | both 3+ | 7.88 |
| COIN | puts | 97.38 | 3 | 1 | 1 | True | Daily SLI, 3+ hard support | 4 | 4 | both 3+ | 4.44 |
| GS | puts | 842.57 | 3 | 1 | 1 | True | Daily SLI, 3+ hard support | 3 | 3 | both 3+ | 17.62 |
| MSTR | puts | 70.96 | 4 | 1 | 1 | True | Daily SLI, 3+ hard support | 4 | 4 | both 3+ | 4.85 |
| NTRA | puts | 304.78 | 3 | 1 | 1 | True | Daily SLI, 3+ hard support | 4 | 4 | both 3+ | 7.77 |
| RL | puts | 404.56 | 3 | 1 | 1 | True | Daily SLI, 3+ hard support | 0 | 0 | not both | 6.37 |
| SPOT | puts | 629.89 | 4 | 0 | 0 | True | Daily SLI, 3+ hard support | 1 | 0 | not both | 8.58 |

The other 233 Red rows have no stock 233 SLI on the Dec 3 16:00 bar. They are in `shortlist-2026-12-03.csv`.

Columns: "n/4" = handshake count the side's way on the latest closed bar (3+ = SLI). Hard support = Daily + 3-Day items combined (M1 p.43). Weekly / 8-Day state = count of the 4 indicators pointing the side's way on the last closed bar (shown only, not the weekly candle call).

## Oliver's checklist for each Yellow row (before any entry; his call, not mine)
- [ ] Weekly candle call: red, white, doji or IDK. Only a call that matches the SLI color keeps the row.
- [ ] Autowave line on the 233: has the name been moving well over the last 2 to 3 weeks?
- [ ] Check the SLI and hard support on the chart directly. The coded counts can differ from AlchemCharts.
