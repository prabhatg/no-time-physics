"""Independent finite count recursion plus robustness and post-score identifiability checks."""
from collections import Counter
from itertools import product
from math import tau,pi
import csv,cmath
import apparatus as rig

def count(d):
    # Pull a word off from the left. Each newly prefixed X adds every remaining Z.
    cache={(0,0):Counter({0:1})}
    for i,j in product(range(d+1),repeat=2):
        if i+j:
            c=Counter()
            if i:
                for r,n in cache[i-1,j].items():
                    c[(r+j)%d]+=n
            if j: c.update(cache[i,j-1])
            cache[i,j]=c
    return dict(cache[d,d])

def sig(t):
    pp,pm,mp,mm,pl,ml,lp,lm,ll=t[:9]
    return complex(pp+pm+pl-mp-mm-ml,pp+mp+lp-pm-mm-lm)

a,b=count(2),count(3)
assert a=={0:4,1:2} and b=={0:8,1:6,2:6}
gaps=Counter()
for u,v in product(a,b):
    gaps[(2*v-3*u)%6]+=a[u]*b[v]
print('private phase multiplicity',sorted(a.items()),sorted(b.items()))
print('B minus A in sixths',sorted(gaps.items()))
seen=Counter()
with open('scores.csv') as f:
    for row in csv.DictReader(f):
        if row['mode']=='private' and row['v']=='1':
            seen[round(6*(float(row['phaseB'])-float(row['phaseA'])))%6]+=1
assert seen==gaps
assert max(gaps.values())==32
print('best matches with a fixed zero',max(gaps.values()),'of 120')
# Only identical residues can match without an offset. Both marginals fixed.
witness=[[48,32,0],[0,4,36]]
assert list(map(sum,witness))==[80,40] and list(map(sum,zip(*witness)))==[48,36,36]
print('best matches under arbitrary pairing with fixed uniform word marginals',min(80,48),'of 120')
with open('observations.csv') as f:
    r=list(csv.DictReader(f))
n=0
for i,args in enumerate(rig.inputs()):
    for x,y in product([0,1],repeat=2):
        j=4*i+2*x+y
        out=[float(r[j][key]) for key in rig.PORTS+rig.METERS]
        changed=rig.run(*args,x,y,gauge=(.713,-1.127))
        assert all(abs(u-v)<1e-11 for u,v in zip(out,changed))
        assert abs(out[9]+out[11]-sum(out[k] for k in (6,7,8)))<1e-11
        # Compare conditional output signals at changed absolute efficiencies
        eff=rig.run(*args,x,y,eta=(.37,.61))
        l,t=sig(out),sig(eff)
        assert abs(l.real/.9-t.real/.37)<1e-11 and abs(l.imag/.8-t.imag/.61)<1e-11
        assert abs((out[0]+out[3]-out[1]-out[2])/.72-(eff[0]+eff[3]-eff[1]-eff[2])/(.37*.61))<1e-11
        n+=1
print(n,'settings survive independent basis changes and port-independent efficiency changes')
# Independent checks of signs and N/(N+1) versus square, before loss
for k in range(0,len(r),4):
    row=r[k]
    mode=row['mode']
    if mode=='private':
        continue
    N=int(row['N'])
    q=N/(N+1)
    same=(float(row['pp'])+float(row['mm']))/.72
    opposite=(float(row['pm'])+float(row['mp']))/.72
    assert abs(same+opposite-(q*q if mode=='independent' else q))<1e-11
    if row['A']=='XXZZ' and row['B']=='XXXZZZ':
        contrast=int(row['c'])*float(row['v'])*{'joint':1,'reverse':-1}.get(mode,0)
        assert abs((same-opposite)/(same+opposite)-contrast)<1e-11
print('boundary and sign controls passed')
