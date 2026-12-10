"""Agent A. Run using the pinned commissioning and held files, with assertions on."""
from pathlib import Path
from collections import Counter
import csv,json,runpy,hashlib
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
for name,expected in [('public.csv','4209fd6af5628a67126cc3b2de734de9ed7befc3ee8695c19a06a653b013878c'),('calls.csv','13775118c9cd698190c06fce9e7d6bc363b5be6ff4bab848a91d2e5da33c7ad8'),('calls-summary.json','b6352749fd7813b8671ae93d46915315c55ad6e7b10783b3c951fa08c6f16810')]:
    assert sha('held/'+name)==expected
rc=runpy.run_path(str(Path(__file__).with_name('commission.py')))['rc']
obs=[Counter(),Counter()]
cells=Counter()
rows=lambda name:csv.DictReader(open('held/'+name+'.csv'))
for line,(p,r) in enumerate(zip(rows('public'),rows('calls'),strict=True),1):
    n=25-int(p['fuel_b'])
    j,c,e,f=(int(p[x]) for x in 'jcef')
    # CRT inverses 175 mod 6, 120 mod 7, 126 mod 5 are all 1.
    t=(175*j+120*c+126*e)%210
    assert int(r['t'])==t
    cell=(min(t//6,3),min((n-t)//6,3)) if t<=n else None
    cells[cell]+=1
    for i,key in enumerate(['V','VF']):
        status='I' if cell is None or (i and (n-t)%11!=f) else 'C' if rc[i][cell]>=1500 else 'O'
        assert r[key]==status,(line,key)
        obs[i][status]+=1
assert line==36000
summary=json.load(open('held/calls-summary.json'))
for i,key in enumerate(['V','VF']):
    assert obs[i]==summary['status_counts'][key]
    print(key,dict(obs[i]))
base=rc[0].copy()
base[None]=60000-sum(base.values())
assert set(base)==set(cells)
x=sum((cells[k]-.6*b)**2/(.6*b) for k,b in base.items())
y=sum((cells[k]-.6*b)**2/(.6*(cells[k]+b)) for k,b in base.items())
print('Fixed commissioning frequencies, pooled two-sample, df:', x,y,len(base)-1)
assert abs(y-summary['population_gate']['chi_square'])<1e-5
assert y>summary['population_gate']['limit'] and summary['population_gate']['fires']
