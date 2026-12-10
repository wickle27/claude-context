"""Module 2 re-scoped backtest. Prereg: /workspace/gw-backtest/00-PREREG-MODULE2-RETEST-2026-12-04.md
Reads the frozen V1 engine output (data/work/full.pkl) and frozen caches READ ONLY. Imports V1 bars.py / ind.py read only
(bytecode writing disabled so nothing is written into the frozen code folder). Leads, not trade signals."""
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/gw-backtest/code')
import pickle, numpy as np, pandas as pd
import bars, ind
W = '/workspace/gw-backtest/data/work'
OUT = '/workspace/gw-backtest/module2-retest-2026-12-04/out'
import os; os.makedirs(OUT, exist_ok=True)
NS = [1, 3, 5, 10, 15]
out = pickle.load(open(f'{W}/full.pkl', 'rb'))
ok = [o for o in out if 'error' not in o]
cat = lambda k: pd.concat([o[k] for o in ok if k in o and len(o[k])], ignore_index=True)
unc = cat('unc'); v1 = cat('v1')
feat = pd.concat([o['feat'].rename_axis('date').reset_index() for o in ok], ignore_index=True)
feat['mrank'] = feat.groupby('date')['mov15'].rank(pct=True)
feat['movers'] = (feat['mrank'] >= 2 / 3) & (feat['mov15'] >= 2.0)       # same as frozen analyze.py
base = unc.groupby(['date', 'slot'])[[f'r{n}' for n in NS]].mean()
# ---- Daily SLI on the last closed Daily bar as of each 233 bar ----
dsli = []
for sym, g in v1.groupby('sym'):
    d = ind.add(bars.daily(sym))
    s_up = ind.sli(d, 1).values; s_dn = ind.sli(d, -1).values
    di = np.where(g['slot'].values == 'A', g['si'].values - 1, g['si'].values)
    v = np.where(g['dir'].values > 0, s_up[np.clip(di, 0, None)], s_dn[np.clip(di, 0, None)])
    v = np.where(di >= 0, v, 0)
    dsli.append(pd.Series(v, index=g.index))
v1['dsli_n'] = pd.concat(dsli).reindex(v1.index).astype(int)
v1['dsli'] = v1['dsli_n'] >= 3
v1 = v1.merge(feat[['sym', 'date', 'movers', 'mov15', 'spx_up']], on=['sym', 'date'], how='left')
b = base.reindex(pd.MultiIndex.from_arrays([v1['date'], v1['slot']])).values
for j, n in enumerate(NS): v1[f'e{n}'] = v1[f'r{n}'] - v1['dir'] * b[:, j]
scan = pd.read_csv('/workspace/gw-backtest/data/gw_scan_2026-11-24_123pm.csv')
CORE = set(scan.loc[scan['source'].isin(['core', 'hitlist']), 'ticker'].astype(str))
v1['core'] = v1['sym'].isin(CORE)

def dedupe(df, gap=5):
    df = df.sort_values(['sym', 'dir', 'date', 'slot']); keep = []; last = {}
    for idx, s, dr, si in zip(df.index, df['sym'], df['dir'], df['si']):
        k = (s, dr)
        if k in last and si - last[k] < gap: continue
        last[k] = si; keep.append(idx)
    return df.loc[keep]
def dw(df, col):
    g = df.groupby('date')[col].mean().dropna(); return g.mean(), (g > 0).mean(), len(g)
def verdict(n, nd, e, pos):
    if n < 40 or nd < 15: return 'TOO FEW'
    if e >= 0.7 and pos >= 0.55: return 'PASS'
    if e < 0.3: return 'DROP'
    return 'WATCH'

hs3 = v1['hs'] >= 3; mv = v1['movers'] == True
V = {
 'M2': dedupe(v1[v1['dsli'] & hs3 & v1['mkt233'] & mv]),
 'M2-nomkt': dedupe(v1[v1['dsli'] & hs3 & mv]),
 'M2-noDSLI': dedupe(v1[hs3 & v1['mkt233'] & mv]),
 'M2-core': dedupe(v1[v1['dsli'] & hs3 & v1['mkt233'] & mv & v1['core']]),
 'M2-core-nomkt': dedupe(v1[v1['dsli'] & hs3 & mv & v1['core']]),
}
rows = []
for name, df in V.items():
    for dr, lab in ((1, 'calls'), (-1, 'puts')):
        x = df[df['dir'] == dr]
        r = dict(variant=name, side=lab, n=len(x), dates=x['date'].nunique() if len(x) else 0)
        if len(x):
            for n in (5, 10, 15):
                e, p, nd = dw(x, f'e{n}')
                r[f'hit{n}'] = (x[f'r{n}'] > 0).mean() * 100; r[f'mean{n}'] = x[f'r{n}'].mean()
                r[f'edge{n}'] = e; r[f'pos{n}'] = p * 100; r[f'dates{n}'] = nd
                r[f'verdict{n}'] = verdict(len(x), nd, e, p)
            r['reach4_15'] = x['reach4_15'].mean() * 100; r['adv_med'] = x['adverse'].median()
        rows.append(r)
T = pd.DataFrame(rows)
# ---- funnel (before dedupe) ----
fun = []
for dr, lab in ((1, 'calls'), (-1, 'puts')):
    x = v1[v1['dir'] == dr]
    steps = [('stock 233 SLI 3/4+', x), ('+ movers top third $2+', x[x['movers'] == True]),
             ('+ 3+ hard support', x[(x['movers'] == True) & (x['hs'] >= 3)]),
             ('+ Daily SLI 3/4+', x[(x['movers'] == True) & (x['hs'] >= 3) & x['dsli']]),
             ('+ market 233 SLI (= M2)', x[(x['movers'] == True) & (x['hs'] >= 3) & x['dsli'] & x['mkt233']])]
    for nm, g in steps:
        dd = dedupe(g); fun.append(dict(side=lab, step=nm, bars=len(g), leads=len(dd), dates=dd['date'].nunique()))
F = pd.DataFrame(fun)
# ---- exploratory splits: calendar, elephant, half-year (M2 and M2-nomkt) ----
cal = pd.DatetimeIndex(bars.calendar())
tpos = pd.Series(np.arange(len(cal)), index=cal)
ym = cal.to_period('M')
first3 = set(); last3 = set()
for p in ym.unique():
    days = cal[ym == p]; first3 |= set(days[:3]); last3 |= set(days[-3:])
def tags(d):
    d = pd.Timestamp(d)
    return dict(fallwinter=d.month >= 10, dec_pt=(d.month == 12 and d.day <= 8), super6=(d in first3 or d in last3), yr6=(d.year % 10 == 6))
sp = []
for name in ('M2', 'M2-nomkt'):
    df = V[name].copy()
    tg = pd.DataFrame([tags(d) for d in df['date']], index=df.index); df = df.join(tg)
    df['half'] = df['date'].dt.year.astype(str) + 'H' + np.where(df['date'].dt.month <= 6, '1', '2')
    df['eleph_with'] = (df['w'] >= 3)
    for dr, lab in ((1, 'calls'), (-1, 'puts')):
        x = df[df['dir'] == dr]
        for col, nm in (('fallwinter', 'Fall/Winter Oct1-Jan1'), ('dec_pt', 'Dec 1-8 profit taking'), ('super6', 'SUPER 6 (trading days)'),
                        ('yr6', 'Year ending in 6 (2026)'), ('eleph_with', 'Weekly state 3+ trade way')):
            for val in (True, False):
                g = x[x[col] == val]
                e, p, nd = dw(g, 'e5') if len(g) else (np.nan, np.nan, 0)
                sp.append(dict(variant=name, side=lab, split=nm, value=val, n=len(g), dates=nd, edge5=e, pos5=p * 100 if nd else np.nan,
                               hit5=(g['r5'] > 0).mean() * 100 if len(g) else np.nan))
        for h, g in x.groupby('half'):
            e, p, nd = dw(g, 'e5')
            sp.append(dict(variant=name, side=lab, split='half-year', value=h, n=len(g), dates=nd, edge5=e, pos5=p * 100, hit5=(g['r5'] > 0).mean() * 100))
S = pd.DataFrame(sp)
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 50); pd.set_option('display.max_rows', 500)
T.to_csv(f'{OUT}/variants.csv', index=False); F.to_csv(f'{OUT}/funnel.csv', index=False); S.to_csv(f'{OUT}/splits.csv', index=False)
for k, df in V.items(): df.to_csv(f'{OUT}/leads_{k}.csv', index=False)
with open(f'{OUT}/tables.txt', 'w') as f:
    f.write(T.round(2).to_string(index=False) + '\n\n' + F.to_string(index=False) + '\n\n' + S.round(2).to_string(index=False) + '\n')
print(T.round(2).to_string(index=False)); print(); print(F.to_string(index=False)); print(); print(S.round(2).to_string(index=False))
print('tickers ok', len(ok), 'v1 bars', len(v1), 'baseline rows', len(unc), 'dates', unc['date'].nunique())
