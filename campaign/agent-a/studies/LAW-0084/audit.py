"""Check conservation on all available carrier and detector transitions."""
from itertools import product
import json
from fractions import Fraction as R
def energy(n,P):
    a=(R(P,2)+1)**2/10
    b=(R(P,2)-1)**2/10
    e=8*n+10-R(P**2,20)-R(1,5)
    assert e>=0
    return e+a+b
total=0
for start,o,g in product([3,6],[-1,1],[1,2]):
    for n in range(g,10):
        p=o*(n-start)
        out=o*(n-g-start)
        assert energy(n,p)==energy(n-g,out)+8*g and p==out+o*g
        total+=1
print('Verified resonant shell energy and momentum identities',total)
for k,l in product(range(2),repeat=2):
    for j in range(3):
        a,b=6-j,3+j-k-l
        assert energy(a,a-6)+energy(b,b-3)+8*(k+l)+1==93
        assert (a-6)+(b-3)+(k+l)==0
print('Mean writer energy deposited',sum(R(3 if k==l else 1,8)*8*(k+l) for k,l in product(range(2),repeat=2)))
def load(f):return json.load(open(f+'.json'))
assert len(load('raw-score')['fail'])==73
assert not load('score')['fail'] and not load('echo-score')['fail']
assert len(load('results')['fail'])==12
for s in ['raw-score','score']:
    r=load(s)
    print(s,'detected, missed, charge, total trials',r['acceptedEvents'],r['missedEvents'],72*2**26,
          r['acceptedEvents']+r['missedEvents']+72*2**26)
for k,v in load('results')['summary'].items():
    print('projection',k,'total trials',v['success']+v['lost']+v['charge'])
print('recurrence unique trials',sum(v['uniqueHits']+v['uniqueMisses'] for v in load('echo-score')['summary'].values()))
for mode in ['repeat','replace']:
    rows=[row for row in load('echo-targets') if row['rule']==mode]
    print(mode,'radius and error')
    for key in ['radius','error']:print(key,min(r[key] for r in rows),max(r[key] for r in rows))
print('actual counts of sampled means',72*25,40*26*3)
