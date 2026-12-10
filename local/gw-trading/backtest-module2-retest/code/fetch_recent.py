"""Fetch recent 5-minute bars (weeks of 2026-11-23 and 2026-11-30) into THIS test's own folder.
The FMP key is read from /home/box/secrets/fmp_api_key in code only. It is never printed, logged or written."""
import os, sys, json, gzip, csv, time, threading, urllib.request, urllib.parse
import pandas as pd
from concurrent.futures import ThreadPoolExecutor, as_completed
OUT = '/workspace/gw-backtest/module2-retest-2026-12-04/data/m5'
SCAN = '/workspace/gw-backtest/data/gw_scan_2026-11-24_123pm.csv'
BASE = 'https://financialmodelingprep.com/stable/'
_lock = threading.Lock(); _times = []; MAXPM = 250
def _key(): return open('/home/box/secrets/fmp_api_key').read().strip()
def _throttle():
    with _lock:
        now = time.time()
        while _times and now - _times[0] > 60: _times.pop(0)
        if len(_times) >= MAXPM: time.sleep(max(0, 60 - (now - _times[0])) + 0.05)
        _times.append(time.time())
def get(endpoint, **p):
    k = _key(); q = dict(p); q['apikey'] = k
    url = BASE + endpoint + '?' + urllib.parse.urlencode(q)
    for a in range(4):
        _throttle()
        try:
            with urllib.request.urlopen(url, timeout=40) as r: return json.loads(r.read().decode())
        except Exception as e:
            if getattr(e, 'code', None) in (429, 500, 502, 503, 504) and a < 3: time.sleep(5 * (a + 1)); continue
            raise RuntimeError(f'FMP error {endpoint} {p.get("symbol")}: ' + str(e).replace(k, '***')) from None
WEEKS = [('2026-11-23', '2026-11-27'), ('2026-11-30', '2026-12-04')]
syms = ['^DJI', '^IXIC', '^GSPC'] + sorted(set(pd.read_csv(SCAN)['ticker'].dropna().astype(str)))
def one(job):
    s, (a, b) = job
    out = f'{OUT}/{s}/{a}.csv.gz'
    if os.path.exists(out): return 0
    os.makedirs(os.path.dirname(out), exist_ok=True)
    d = get('historical-chart/5min', symbol=s, **{'from': a, 'to': b})
    with gzip.open(out + '.tmp', 'wt', newline='') as f:
        w = csv.writer(f); w.writerow(['date', 'open', 'high', 'low', 'close', 'volume'])
        for r in sorted(d if isinstance(d, list) else [], key=lambda r: r['date']):
            w.writerow([r['date'], r['open'], r['high'], r['low'], r['close'], r['volume']])
    os.replace(out + '.tmp', out); return 1
jobs = [(s, w) for s in syms for w in WEEKS]
n = errs = 0; t = time.time()
with ThreadPoolExecutor(12) as ex:
    for f in as_completed([ex.submit(one, j) for j in jobs]):
        try: n += f.result()
        except Exception as e:
            errs += 1; print('ERR', str(e)[:160], flush=True)
print(f'fetch done: {len(jobs)} jobs, fetched {n}, errors {errs}, {time.time()-t:.0f}s', flush=True)
