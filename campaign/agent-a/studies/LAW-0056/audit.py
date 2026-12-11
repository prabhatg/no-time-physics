"""Independent checks by potential, path reflections and rational first passage moments."""
import csv
from collections import defaultdict,Counter
from math import comb,ceil,sqrt
from fractions import Fraction as Q
data=defaultdict(Counter)
for r in csv.DictReader(open('raw.csv')):
    idx=r['route'],r['clock'],r['variable']
    data[idx][int(r['hit']),int(r['value']),int(r['heading'] or 0)]=int(r['integer_mass'])

def E(tbl,func):
    return Q(sum(w*func(*k) for k,w in tbl.items()),sum(tbl.values()))

def inspect(key,t,L,cap,p):
    R,F,X=[data[key,t,var] for var in ['reading','fuel','position']]
    m=L if t=='A' else L//2
    assert sum(F.values())==sum(X.values())==2*(2 if t=='A' else p)**cap
    assert sum(R.values())==sum(F.values())*(2**cap if t=='A' else 1)
    assert len({E(d,lambda ok,x,h:ok) for d in (R,F,X)})==1
    assert all(X[ok,-x,-h]==v and (not ok or x==m*h) for (ok,x,h),v in X.items())
    fuel=E(F,lambda ok,n,h:n)
    reading=E(R,lambda ok,n,h:n)
    beta=0 if t=='A' else p-2
    pot=E(X,lambda ok,x,h:x*x+beta*x*h)
    assert pot==(1+beta)*fuel
    if t=='A':
        assert reading==fuel
        # total second moment via independent motor noise
        assert E(R,lambda ok,x,h:x*x)==E(F,lambda ok,n,h:n*n+4*n)
    else:
        assert reading==(4 if p==2 else 6)*fuel
    # Recover entire ordinary exit law from paths with each first-hit prefix removed.
    if beta==0:
        first={}
        for n in range(m,cap+1,2):
            paths=comb(n,(n+m)//2)
            for j,num in first.items():
                k=n-j
                paths-=num*(comb(k,k//2)+comb(k,k//2+m))
            first[n]=paths
            assert F[1,n,0]==4*paths*2**(cap-n)
    return R

def tolerance_counts(A,B,radius):
    def valid(d):
        return {v:w for (ok,v,h),w in d.items() if ok}
    a,b=valid(A),valid(B)
    return Q(sum(wa*b.get(x+y,0) for x,wa in a.items() for y in range(-radius,radius+1)),sum(a.values())*sum(b.values()))
for row in csv.DictReader(open('cases.csv')):
    key=row['route']
    L,S,k,ca,cb,p=map(int,list(row.values())[1:])
    a=inspect(key,'A',L,ca,p)
    b=inspect(key,'B',L,cb,p)
    if key=='eight':
        for r in [0,1,3,6,16,32]:
            print('eight within',r,'turns given both docked',format(float(tolerance_counts(a,b,r)),'.9f'))
print('All fuel, symmetry, stopped-potential and reflection checks passed')
for r in csv.DictReader(open('scores.csv')):
    if r['route'] in ('six','eight','far','depleted'):
        cutoff={'six':.36,'eight':.64,'far':1.44,'depleted':.64}[r['route']]
        # Additional analysis: copies needed for a 1% RMS target, per delivered pair.
        var,bias=float(r['H']),float(r['D'])
        d=cutoff**2-bias
        print(r['route'],'RMS goal',cutoff,'independent deliveries required',ceil(var/d) if d>0 else 'impossible')
