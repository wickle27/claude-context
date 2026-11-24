# GW Trading: Gary Williams Confluence System

**Full detail:** `local/gw-trading/00-GW-INDEX.md` (timeline, evidence, open questions). Source files: `local/gw-trading/`.

## Evidence status (2026-11-24)
- Call tiers A+/A/B failed the 2010 to 2018 holdout. No put rule passes.
- No live trades on these rules. Rules frozen. Paper book runs as a forward test.
- Options rule when trading: 45 to 60 DTE, $1,000 max premium, 2 open max, 50% stop, day-5 review, exit by day 20.

## Overall goal (2026-11-23)
Make money. Direction of the stock is the priority. Option play is secondary. Blend GW signals with other direction evidence. Focus on individual stocks that move, not the overall market.

## System location and schedule
- Live system: `C:\Users\olive\GW Trading Folder` (moved off OneDrive, Sept 2026)
- Windows Task Scheduler, weekdays: Morning Scan 8:30am, 1:24pm Alert, 1:45pm Confirm, 6:00pm Evening Stage, 6:10pm dashboard feed
- `gw_scan.py` runs locally, not via Zapier or Claude scheduled tasks. Emails alerts from his Gmail to himself.
- Data: FMP API (not raising plan limits; open to trimming scan), E*TRADE production API for option chains (Oct 2026). Charts: AlchemCharts (no API; Export Symbols CSV), TradingView Pine Script.
- Trades options through E*TRADE. Places trades after the 1:23pm alert or near the 4pm close. At work by about 10am.

## Dashboard
- GW SLI Watch renamed "Stock Direction Card" (2026-11-23). Should work like an operating system, color-coded for profit, loss, stay put.
- Wants it to tell him what to do, plain enough for a high school student, few tabs, no duplicates.
- Combines scan list and high-IV/high-volume discovery screen under one rule set. Discovery pool beta >= 1.2.
- 233-minute reading in 6:10pm feed flags names spent on the 233.
- Wants one quick daily briefing of all GW outputs: plays, stocks to watch, market read in plain words.

## Decided rules
- One consistent rule set across all outputs (8:30, 1:24, 1:45 emails and 6:10 feed).
- Market read factors QQQ, $COMPQ, S&P 500.
- Puts use the live engine P1 rule on dashboard and emails.
- Daily SPENT line follows the live pipeline (%K 80+ calls / 20- puts).
- Daily RESETTING signals = wait, not alert.
- Calendar rules (2026-11-16): puts only January to April; SUPER 6 caution flag on calls (last 3 + first 3 trading days of a month).
- Pinned 3-Day %K not a rule yet. Revisit after 400 more graded signals across puts and calls.
- Trade only My list + Discovery names; broad scan list keeps collecting as a control group. Comparison due in a few weeks.

## Paper testing and evaluation
- Not trading real money until odds are proven in his favor.
- Paper book grades each trade on training-guide day-5 rule and any-loss day-5 rule.
- Gate-blocked paper trades (market the only missing gate) capped at 50/day, plus backtest.
- 30-day shadow mode from 2026-10-27 for a mechanical options contract screen.
- Paper tests (2026-11-13): Daily SPENT entries on My list/Discovery, 5-day exit lane when market gate is closed, skip calls on fresh or running Daily cross. Call out "rockets."
- REV TEST reversal lane kept as paper test.
- Outcome tracker grades each SLI signal, calls out pivots with chart and news causes.

## Open concerns and ideas
- Average returns so far. Doubts the system. Wants a real read on which rules work.
- Feels the system only works in perfect scenarios. Wants more 4 to 25%+ trades, in and out within days.
- Fast lanes outside GW: A momentum, B snapback, C earnings follow-through.
- Notifications for stocks running hard off news; hold 1 to 5 days when charts show room.
- Earnings-catalyst screen and option payoff calculator using FMP.
- Second FMP-based SLI screen (Monthly/8-Day/Weekly/3-Day/Daily) to compare against the live system.
- Cross-check: ChatGPT GW validator and GW Review Desk site (oliver-gw-review-desk.wickle27.chatgpt.site). Scan-side changes stay in the Claude-built system.
- Wants ROI on trading stack spend.

## Workflow once a trade is identified
He pulls the E*TRADE option play. AI reviews odds and gives context. No buy/sell calls.
