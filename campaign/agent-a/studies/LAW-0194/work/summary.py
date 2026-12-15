"""Count decisions from independently enclosed rows. All summaries outward."""
import csv
from decimal import Decimal as D
from collections import defaultdict
assert __debug__
q=D('0.0000001')
with open('readings.csv') as f:
    rows=[{k:D(v) for k,v in row.items()} for row in csv.DictReader(f)]
assert len(rows)==64
cells=defaultdict(list)
for r in rows:
    assert all(r[k]==0 or r[k]>q for k in ('uncut_gap0','uncut_gap2'))
    assert r['trial0']>q and r['weight0']>q
    assert r['trial2']==r['weight2']==0 or min(r['trial2'],r['weight2'])>q
    cells[r['face'],r['eta'],r['e2x8']].append(r)
print("face eta e2x8 rows tail10 speed1 trial0 trial2 speed1+trial2 uncut0 uncut2")
for key,rs in sorted(cells.items()):
    print(*key,len(rs),sum(r['tail10'] for r in rs),sum(r['speed1'] for r in rs),
          sum(r['trial0']>q for r in rs),sum(r['trial2']>q for r in rs),
          sum(r['speed1']*(r['trial2']>q) for r in rs),sum(r['uncut_gap0']>q for r in rs),sum(r['uncut_gap2']>q for r in rs))
changes=[]
for a,b in zip(rows[::2],rows[1::2]):
    assert a['eta']==0 and b['eta']==1
    assert all(a[k]==b[k] for k in ('face','W','L','e2x8','U1','Ur','force','omega_min','cph2','C','free_edge'))
    changes.append(a['edge']-b['edge'])
print('edge(0)-edge(1)',min(changes)-2*q,max(changes)+2*q)
assert min(changes)>2*q
for k in ('U1','force','alpha_ratio','Z_at_1','edge','trial0','trial2','weight0','weight2'):
    vals=[r[k] for r in rows if r[k]>q]
    print('positive',k,min(vals)-q,max(vals)+q)
