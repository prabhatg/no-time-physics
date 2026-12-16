"""Dose-response gain sensitivity, conditioning only on off/on counts."""
from offset import Q,interval,math,fmt
import csv,sys
def bands(obs):
    r={}
    for side in [-1,1]:
        a,b=interval(*obs[side,0])
        c,d=interval(*obs[side,1])
        if not a or not c:return None
        r[side]=(a/d,b/c)
    return r[1][0]/r[-1][1],r[1][1]/r[-1][0]
def verdict(data):
    r=bands(data)
    if r is None:return 'open'
    a,b=r
    lo=max(Q(1),a,1/b)
    hi=max(b,1/a)
    tests=' '.join('reject' if lo>Q(k,100)**2 else 'open' for k in [102,105,107,110])
    return fmt(math.sqrt(lo))+'..'+fmt(math.sqrt(hi))+' '+tests
def read(path):
    records={}
    with open(path) as s:
        for row in csv.DictReader(s):
            idx=row['case'],int(row['log10'])
            k=int(row['side']),int(row['dose'])
            records.setdefault(idx,{})[k]=tuple(int(row[t]) for t in ['first_half','second_half','full'])
    return records
print('case, log10 expected flat count, L_min range, exclusions at 1.02,1.05,1.07,1.10')
for idx,data in read(sys.argv[1] if len(sys.argv)>1 else 'counts.csv').items():
    print(*idx,verdict(data))
# Construct an exact co-centered rival. r_i are the observed off/on ratios.
r0=Q(9,29);r1=Q(11,31)
u=math.sqrt(r0*r1)
print('sharp noiseless off/on threshold',r1/r0,fmt(math.sqrt(r1/r0)))
for r in [r0,r1]:
    a=r/u
    assert abs(a*u-r)<1e-14
    print('co-centered fraction, gain off/on',fmt(u),fmt(a))
# A positive hidden copy that yields co-centered hidden energy in the ON state.
visible=Q(2,3)
target=Q(11,30)
for side in (-1,1):
    H=(1+Q(side,10))/3
    g=Q(16+3*side,20)
    beta=(target-H)/(H+visible)
    G=g/(1+beta)
    base=(1+beta)*H
    assert min(beta,G,base)>=0 and base+beta*visible==target
    for v in [0,visible,1,Q(1,2)]:
        assert G*(v+base+beta*v)==g*(H+v)
    print('hidden copy side, gain, off-hidden, conversion, on-hidden',side,G,base,beta,target)
