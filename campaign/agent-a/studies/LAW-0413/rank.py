"""Independent calculation on B #857. Historical decision support, no new likelihood fit."""
import csv
from fractions import Fraction as F
from math import prod,sqrt
from statistics import NormalDist
from pathlib import Path
import z3 as z
rows=list(csv.DictReader((Path(__file__).resolve().parent/'B-inventory.tsv').read_text().splitlines(),delimiter='\t'))
prob=dict(mech=F(1,2),failed=F(1,5),none=F(1,10),nogo=F(1,50))
T=F(1,22)
def ranking(r):
    ps=[] if r['premises']=='-' else [prob[i] for i in r['premises'].split(',')]
    w=F(r['W'])
    mult=F(r['h'])*F(len(r['sectors'].split(',')),11)
    def score(k):
        return mult*prod(min(1,p*(1+F(k,2))) for p in ps)*(min(1,max(0,w+F(k,10))) if w else 0)
    return score(0),r['id'],score(-1),score(1)
audit=list(csv.DictReader(open('audit.tsv'),delimiter='\t'))
assert [r['LAW'] for r in audit]==[f'LAW-{i:04d}' for i in range(1,413)]
assert len(rows)==22
print('claims and follow-up rows',sum(int(r['entries']) for r in audit[:400]),sum(int(r['entries']) for r in audit[400:]))
for k in range(0,412,50):
    a=audit[k:k+50]
    print(a[0]['LAW'],a[-1]['LAW'],'screen hits',sum(r['hits']!='-' for r in a))
def show(data):
    print('id baseline low high generous required_P_at_W=h=1')
    for b,i,l,h in sorted(map(ranking,data),reverse=True):
        r=next(r for r in data if r['id']==i)
        u=len(r['sectors'].split(','))/11
        ps=[] if r['premises']=='-' else [prob[q] for q in r['premises'].split(',')]
        w=float(r['W'])
        generous=prod(min(1,2*p) for p in ps)*min(1,w+.2)*sqrt(u) if w else 0
        print(i,*('%.6f'%s for s in (b,l,h,generous,T/u)), 'go' if b>=T and l>=T/2 else '-')
        assert b<T or l<T/2
show(rows)
print('mechanism proxies, pre-family')
proxies=[r for r in rows if r['id'] in 'Gshare Lambda gdagz drift xi_g xi_m yuk rho0 probe'.split()]
for name,p,w,h,s in [('record-family','mech,none','1','.5','distance,gauge,QFT,particles,measurement'),
                     ('hidden-hop','nogo','0','1','distance,measurement'),
                     ('recoil-copy','nogo','0','.5','clocks,particles,measurement'),
                     ('ruler-only','mech','0','1','distance,clocks')]:
    proxies.append(dict(id=name,premises=p,W=w,h=h,sectors=s))
show(proxies)
