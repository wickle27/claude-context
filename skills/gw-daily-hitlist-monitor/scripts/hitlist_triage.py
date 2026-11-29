#!/usr/bin/env python3
"""GW Hitlist deterministic proximity engine (v2).

Reads a JSON payload of Active hitlist tickers, computes distance to the
nearest watch zone on the thesis side, buckets each name, assigns an
explicit action flag, and ranks by tightness (closest-to-firing first).

v2 zone selection is direction-aware: calls get the nearest floor at or
below price, puts get the nearest lid at or above price. If no zone sits
on the thesis side (or the direction is not calls/puts), the engine falls
back to the nearest zone by absolute distance and sets on_thesis_side to
false; when the direction is valid it also raises no_zone_on_thesis_side.

Usage:
    python3 hitlist_triage.py input.json
    cat input.json | python3 hitlist_triage.py
    python3 hitlist_triage.py --demo --pretty

Input JSON shape:
{
  "as_of_date": "2026-06-25",
  "at_zone_pct": 1.0,        # optional override
  "approaching_pct": 3.0,    # optional override
  "stale_days": 7,           # optional override
  "tickers": [
    {
      "ticker": "INTC",
      "direction": "calls",
      "watch_zones": "107, 103, 96, 89, 81",
      "current_price": 103.50,
      "pct_change_today": -1.2,   # optional; enables wrong-way / moving-away flags
      "last_reviewed": "2026-06-23",
      "status": "Active"
    }
  ]
}

Output JSON:
{
  "summary": {counts per action, "read_first": ticker or null},
  "tickers": [per-ticker records with nearest_zone, distance_pct, side,
              on_thesis_side, bucket, action, tightness_rank, stale,
              flags, note]
}

Stdlib only. No trading logic. The engine narrows and times; it never
says enter.
"""

import json
import sys
from datetime import date

DEFAULTS = {"at_zone_pct": 1.0, "approaching_pct": 3.0, "stale_days": 7}

ACTION_ORDER = ["PULL_TODAY", "WATCH", "HOLD", "RE_VALIDATE", "DATA_MISSING"]


def parse_date(s):
    try:
        y, m, d = str(s).split("-")
        return date(int(y), int(m), int(d))
    except Exception:
        return None


def parse_zones(raw):
    """Schema lock: comma-separated bare numbers only.

    Returns (valid_zones_sorted, bad_tokens).
    """
    valid, bad = [], []
    if raw is None:
        return valid, bad
    for tok in str(raw).split(","):
        tok = tok.strip()
        if not tok:
            continue
        try:
            valid.append(float(tok))
        except ValueError:
            bad.append(tok)
    return sorted(valid), bad


def triage_ticker(row, as_of, cfg):
    flags = []
    rec = {
        "ticker": row.get("ticker", "?"),
        "direction": str(row.get("direction", "")).lower(),
        "nearest_zone": None,
        "distance_pct": None,
        "side": None,
        "on_thesis_side": None,
        "bucket": None,
        "action": None,
        "tightness_rank": None,
        "stale": False,
        "flags": flags,
        "note": "",
    }

    if rec["direction"] not in ("calls", "puts"):
        flags.append("bad_direction")

    zones, bad = parse_zones(row.get("watch_zones"))
    for tok in bad:
        flags.append("bad_zone:%s" % tok)

    price = row.get("current_price")
    try:
        price = float(price)
    except (TypeError, ValueError):
        price = None

    # Staleness clock
    reviewed = parse_date(row.get("last_reviewed"))
    if reviewed and as_of and (as_of - reviewed).days > cfg["stale_days"]:
        rec["stale"] = True

    if price is None or not zones:
        rec["action"] = "DATA_MISSING"
        rec["note"] = ("no price" if price is None else "no valid zones")
        return rec

    # Thesis-side zone selection (v2). Calls: nearest floor at or below
    # price. Puts: nearest lid at or above price.
    if rec["direction"] == "calls":
        candidates = [z for z in zones if z <= price]
    elif rec["direction"] == "puts":
        candidates = [z for z in zones if z >= price]
    else:
        candidates = []

    if candidates:
        nearest = min(candidates, key=lambda z: abs(price - z) / z)
        rec["on_thesis_side"] = True
    else:
        # Fallback: nearest by absolute % distance, marked degraded.
        nearest = min(zones, key=lambda z: abs(price - z) / z)
        rec["on_thesis_side"] = False
        if rec["direction"] in ("calls", "puts"):
            flags.append("no_zone_on_thesis_side")

    dist_pct = (price - nearest) / nearest * 100.0
    rec["nearest_zone"] = nearest
    rec["distance_pct"] = round(dist_pct, 2)
    rec["side"] = "above" if dist_pct >= 0 else "below"
    adist = abs(dist_pct)

    # Direction of today's drift relative to the zone (optional data)
    pct_chg = row.get("pct_change_today")
    moving_toward = None
    if isinstance(pct_chg, (int, float)):
        if adist > 0.0001:
            # Price above zone needs a down move to approach; below needs up.
            need_down = dist_pct > 0
            moving_toward = (pct_chg < 0) if need_down else (pct_chg > 0)
        # Wrong-way flag: for calls a hard down day through zones, for puts
        # a hard up day through zones, is worth eyes-on regardless.
        if rec["direction"] == "calls" and pct_chg <= -3.0:
            flags.append("wrong_way_hard_down")
        if rec["direction"] == "puts" and pct_chg >= 3.0:
            flags.append("wrong_way_hard_up")

    # Bucket + action
    if adist <= cfg["at_zone_pct"]:
        rec["bucket"] = "at_zone"
        rec["action"] = "PULL_TODAY"
    elif adist <= cfg["approaching_pct"]:
        rec["bucket"] = "approaching"
        if moving_toward is False:
            rec["action"] = "HOLD"
            flags.append("near_zone_moving_away")
        else:
            rec["action"] = "WATCH"
    else:
        rec["bucket"] = "outside"
        rec["action"] = "HOLD"

    # Staleness overrides proximity actions (zones can't be trusted),
    # but keep the proximity read visible via flags.
    if rec["stale"]:
        if rec["action"] == "PULL_TODAY":
            flags.append("at_zone_but_stale")
        elif rec["action"] == "WATCH":
            flags.append("approaching_but_stale")
        rec["action"] = "RE_VALIDATE"
        rec["note"] = "last reviewed > %d days" % cfg["stale_days"]

    return rec


def run(payload):
    cfg = dict(DEFAULTS)
    for k in DEFAULTS:
        if k in payload:
            cfg[k] = float(payload[k]) if k != "stale_days" else int(payload[k])
    as_of = parse_date(payload.get("as_of_date")) or date.today()

    rows = [r for r in payload.get("tickers", [])
            if str(r.get("status", "Active")).strip().lower() == "active"]

    records = [triage_ticker(r, as_of, cfg) for r in rows]

    # Tightness rank: all records with a computed distance, ascending.
    ranked = sorted(
        [r for r in records if r["distance_pct"] is not None],
        key=lambda r: abs(r["distance_pct"]),
    )
    for i, r in enumerate(ranked, 1):
        r["tightness_rank"] = i

    # read_first: rank-1 among PULL_TODAY, else overall rank-1 actionable.
    pulls = [r for r in ranked if r["action"] == "PULL_TODAY"]
    read_first = (pulls[0]["ticker"] if pulls
                  else (ranked[0]["ticker"] if ranked else None))

    counts = {a: 0 for a in ACTION_ORDER}
    for r in records:
        counts[r["action"]] = counts.get(r["action"], 0) + 1

    records.sort(key=lambda r: (
        ACTION_ORDER.index(r["action"]),
        r["tightness_rank"] if r["tightness_rank"] is not None else 9999,
    ))

    return {
        "summary": {
            "as_of_date": as_of.isoformat(),
            "active": len(records),
            "counts": counts,
            "read_first": read_first,
            "thresholds": cfg,
        },
        "tickers": records,
    }


DEMO = {
    "as_of_date": "2026-06-25",
    "tickers": [
        {"ticker": "INTC", "direction": "calls",
         "watch_zones": "107, 103, 96, 89, 81", "current_price": 103.50,
         "pct_change_today": -1.2, "last_reviewed": "2026-06-23",
         "status": "Active"},
        {"ticker": "ZBRA", "direction": "puts",
         "watch_zones": "310, 325", "current_price": 298.00,
         "pct_change_today": 0.8, "last_reviewed": "2026-06-10",
         "status": "Active"},
        {"ticker": "CMI", "direction": "calls",
         "watch_zones": "$340 (MA55), 355", "current_price": 351.00,
         "pct_change_today": 1.4, "last_reviewed": "2026-06-24",
         "status": "Active"},
        {"ticker": "OLD", "direction": "puts",
         "watch_zones": "50", "current_price": 80.00,
         "last_reviewed": "2026-06-24", "status": "Closed (Win)"},
    ],
}


def main(argv):
    pretty = "--pretty" in argv
    argv = [a for a in argv if not a.startswith("--pretty")]
    if "--demo" in argv:
        payload = DEMO
    elif len(argv) > 1:
        with open(argv[1], "r") as f:
            payload = json.load(f)
    else:
        payload = json.load(sys.stdin)
    out = run(payload)
    print(json.dumps(out, indent=2 if pretty else None))


if __name__ == "__main__":
    main(sys.argv)
