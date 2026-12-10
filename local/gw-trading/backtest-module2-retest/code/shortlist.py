"""Module 2 evening short list (green / yellow / red) for the latest closed session. Rules: prereg section 8.
Leads, not trade signals. No AI places trades. Reads (never writes): frozen V1 5-min cache, gw-shortlist daily cache.
Usage: python shortlist.py YYYY-MM-DD"""
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/gw-backtest/code')
import glob, os, numpy as np, pandas as pd
import ind   # frozen V1 indicator code, imported read only
ASOF = pd.Timestamp(sys.argv[1])
DAILY = '/workspace/gw-shortlist/data/daily'          # read only (scanner cache, FMP EOD through 2026-12-03)
M5_OLD = '/workspace/gw-backtest/data/m5'             # read only (frozen)
M5_NEW = '/workspace/gw-backtest/module2-retest-2026-12-04/data/m5'
OUT = '/workspace/gw-backtest/module2-retest-2026-12-04'
SCAN = '/workspace/gw-backtest/data/gw_scan_2026-11-24_123pm.csv'
A3, A8 = '2026-07-29', '2026-07-27'                   # V1 block anchors (00-PREREG.md L36)
IDX = ['^DJI', '^IXIC', '^GSPC']

def daily(sym):
    d = pd.read_csv(f'{DAILY}/{sym}.csv', parse_dates=['date']).set_index('date').sort_index()
    d = d[~d.index.duplicated()]
    return d.loc[:ASOF]
CAL = daily('SPY').index

def block(d, n, anchor):
    ia = CAL.get_indexer([pd.Timestamp(anchor)])[0]
    pos = pd.Series(np.arange(len(CAL)), index=CAL); blk = (pos - ia) // n
    x = d.assign(blk=blk.reindex(d.index).values).dropna(subset=['blk']); g = x.groupby('blk')
    o = pd.DataFrame({'open': g['open'].first(), 'high': g['high'].max(), 'low': g['low'].min(), 'close': g['close'].last(), 'volume': g['volume'].sum()})
    ends = pd.Series(CAL, index=CAL).groupby(blk.values).max(); nd = pd.Series(1, index=CAL).groupby(blk.values).sum()
    o['end'] = ends.reindex(o.index).values; o['ndays'] = nd.reindex(o.index).values
    o = o[(o['ndays'] == n) & (o['end'] <= ASOF)]       # closed blocks only
    return ind.add(o.set_index('end').drop(columns='ndays'))

def weekly(d):
    g = d.groupby(d.index.to_period('W-FRI'))
    o = pd.DataFrame({'open': g['open'].first(), 'high': g['high'].max(), 'low': g['low'].min(), 'close': g['close'].last(), 'volume': g['volume'].sum()})
    o = o[o.index.end_time.normalize() < ASOF.to_period('W-FRI').start_time] if ASOF.weekday() != 4 else o[o.index.end_time.normalize() <= ASOF]
    return ind.add(o.reset_index(drop=True))

def b233(sym):
    fs = sorted(glob.glob(f'{M5_OLD}/{sym}/2026-0[6-9]*.csv.gz') + glob.glob(f'{M5_OLD}/{sym}/2026-1*.csv.gz'))
    fs = [f for f in fs if not f.endswith('2026-11-23.csv.gz')]   # partial week in the frozen cache; refetched
    fs += sorted(glob.glob(f'{M5_NEW}/{sym}/*.csv.gz'))
    dfs = [x for x in (pd.read_csv(f) for f in fs) if len(x)]
    if not dfs: return None
    df = pd.concat(dfs); df['date'] = pd.to_datetime(df['date'])
    df = df.drop_duplicates('date', keep='last').sort_values('date')
    t = df['date'].dt.hour * 60 + df['date'].dt.minute
    df = df[(t >= 570) & (t < 960) & (df['date'].dt.normalize() <= ASOF)]
    t = df['date'].dt.hour * 60 + df['date'].dt.minute
    df = df.assign(session=df['date'].dt.normalize(), slot=np.where(t <= 13 * 60 + 20, 'A', 'B'))
    g = df.groupby(['session', 'slot'])
    o = pd.DataFrame({'open': g['open'].first(), 'high': g['high'].max(), 'low': g['low'].min(), 'close': g['close'].last(),
                      'volume': g['volume'].sum(), 'n5': g['close'].size()}).reset_index()
    o = o[o['n5'] >= 6].reset_index(drop=True)
    return ind.add(o)

def last_is_asof_B(b):
    return b is not None and len(b) and b['session'].iloc[-1] == ASOF and b['slot'].iloc[-1] == 'B'

# market 233 SLI: any major index fresh SLI on the latest bar or one of the 2 before (V2 rule, 00-PREREG.md L67)
mkt = {1: False, -1: False}; mktd = {}
for s in IDX:
    b = b233(s)
    for sg in (1, -1):
        n = ind.sli(b, sg).values[-3:] if last_is_asof_B(b) else np.array([0])
        mktd[(s, sg)] = int(n[-1]); mkt[sg] |= bool((n >= 3).any())
syms = sorted(set(pd.read_csv(SCAN)['ticker'].dropna().astype(str)))
rows = []; mov = {}; skipped = []
for s in syms:
    try:
        d = ind.add(daily(s))
        if d.index[-1] != ASOF: skipped.append((s, 'no daily bar on asof')); continue
        mov[s] = d['close'].diff().abs().rolling(15).mean().shift(1).iloc[-1]   # as of prior close, V1 feat rule
        b = b233(s)
        if not last_is_asof_B(b): skipped.append((s, 'no 16:00 233 bar on asof')); continue
        b3 = block(daily(s), 3, A3); b8 = block(daily(s), 8, A8); w = weekly(daily(s))
        for sg in (1, -1):
            hs = int(ind.hard_support(d, sg).iloc[-1] + ind.hard_support(b3, sg).iloc[-1])
            rows.append(dict(ticker=s, side='calls' if sg > 0 else 'puts', close=round(float(d['close'].iloc[-1]), 2),
                             sli233=int(ind.sli(b, sg).iloc[-1]), dsli=int(ind.sli(d, sg).iloc[-1]), hs=hs, mkt233=mkt[sg],
                             wk_state=int(ind.state_score(w, sg).iloc[-1]), d8_state=int(ind.state_score(b8, sg).iloc[-1])))
    except Exception as e:
        skipped.append((s, repr(e)[:80]))
R = pd.DataFrame(rows)
mv = pd.Series(mov).dropna(); rank = mv.rank(pct=True)
R['mov15'] = R['ticker'].map(mv).round(2); R['shortlist'] = R['ticker'].map((rank >= 2 / 3) & (mv >= 2.0)).fillna(False)
R['ok_233'] = R['sli233'] >= 3; R['ok_dsli'] = R['dsli'] >= 3; R['ok_hs'] = R['hs'] >= 3; R['ok_mkt'] = R['mkt233']
R['fails'] = (~R['ok_dsli']).astype(int) + (~R['ok_hs']).astype(int) + (~R['ok_mkt']).astype(int)
def color(r):
    if not r['shortlist']: return 'NOT ON SHORT LIST'
    if not r['ok_233'] or r['fails'] >= 2: return 'RED'
    if r['fails'] == 0: return 'YELLOW (a)'   # would be Green only after Oliver's weekly candle call and autowave read
    return 'YELLOW (b)'
R['color'] = R.apply(color, axis=1)
def missing(r):
    m = [n for n, k in (('stock 233 SLI', 'ok_233'), ('Daily SLI', 'ok_dsli'), ('3+ hard support', 'ok_hs'), ('market 233 SLI', 'ok_mkt')) if not r[k]]
    return ', '.join(m) if m else 'none coded'
R['missing'] = R.apply(missing, axis=1)
R['align_8d_wk'] = np.where((R['wk_state'] >= 3) & (R['d8_state'] >= 3), 'both 3+', 'not both')
R.to_csv(f'{OUT}/shortlist-{ASOF.date()}.csv', index=False)
pd.DataFrame(skipped, columns=['ticker', 'why']).to_csv(f'{OUT}/out/shortlist-skipped-{ASOF.date()}.csv', index=False)
print(R['color'].value_counts().to_string()); print('market', mkt, mktd); print('skipped', len(skipped), skipped[:10])
print('shortlist names', R.loc[R['shortlist'], 'ticker'].nunique(), 'universe rows', R['ticker'].nunique())
