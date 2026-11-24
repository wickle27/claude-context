# GW Trading Workspace Instructions

## Start here

Read `01_System/CURRENT-SOURCES.md` before analyzing, changing, or creating GW Trading work.

## Scope and safety

- Treat this workspace as a research and manual-review system, not an automated trading system.
- Do not place trades, connect brokerage execution, recommend position size, strike, or expiration, or modify scheduled tasks, scripts, credentials, or notifications without Oliver's explicit approval.
- Do not use general technical-analysis defaults. Apply only the current GW source files named in `01_System/CURRENT-SOURCES.md`.
- Require the defined chart packet and market context before issuing a directional validation. If information is incomplete, state what is missing rather than infer it.

## Cross-model workflow

- Claude and ChatGPT review the same candidate and the same chart packet independently.
- Do not reveal one model's conclusion to the other before its initial review.
- Record both outputs in `03_Journal/Review_Logs` using the comparison template.
- Agreement is not permission to trade. Disagreement or missing data requires Oliver's manual chart review.

## Controlled promotion and staging

- Weekly discovery produces proposed tickers only. A ticker may enter the active scan universe only after Oliver explicitly approves it.
- Treat hit-list staging as read-only until the live sheet header and all 17 columns are formally mapped by field name. Do not write, append, or update the sheet from a hard-coded or positional column layout.

## File discipline

- Treat `gw_pipeline` as read-only unless a separately approved implementation task names the exact files and verification plan.
- Keep generated reviews and comparison records in `03_Journal/Review_Logs`.
- Preserve historical and backup files; never use them as active rules.
