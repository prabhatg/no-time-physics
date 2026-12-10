"""Exploratory calibration diagnostic only, after both openings."""
import json,statistics,math,sys
from pathlib import Path
p=Path(sys.argv[1])
energy=json.loads((p/'energy.json').read_text())
rows=json.loads((p/'count.json').read_text())['trips']
print('n   clocks-legs   geometric stretch   log-ratio lower/upper from ledger endpoints only')
for n in (1,2,3):
    d=[(r[s]['a_out']*r[s]['b_out'])**.5 for r in rows if r['n_out']==n for s in 'XY']
    d+=[(r[s]['a_back']*r[s]['b_back'])**-.5 for r in rows if r['n_back']==n for s in 'XY']
    mid=statistics.median(d)
    lo,hi=energy['ledger_ratio'][str(n)]
    print(n,len(d),'%.7f'%mid,'%.5f'%(math.log(mid)/math.log(hi)),'%.5f'%(math.log(mid)/math.log(lo)))
for split in [False,True]:
    d=[(r[s]['b_out']/r[s]['a_out'])**.5 for r in rows if r['split']==split for s in 'XY']
    print('split',split,len(d),'%.7f'%statistics.median(d),'%.7f'%min(d),'%.7f'%max(d))
