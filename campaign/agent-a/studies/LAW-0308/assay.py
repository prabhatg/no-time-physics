from certificate import *
from collections import Counter
from functools import lru_cache
import contextlib,io
from math import comb
from fractions import Fraction as F
def log(*xs):
    print(*(format(x if abs(x)>1e-11 else 0.,'.9g') if isinstance(x,(float,np.floating)) else x for x in xs))
@lru_cache(None)
def metrics(r):
    n=len(r);b=comb(n,2)
    tally=Counter(sum(x.bit_count() for x in induced(r,s)) for s in combinations(range(n),3))
    return [F(b-marks(r)[1],b)]+[F(tally[i],comb(n,3)) for i in range(4)]+[int(twolabs(r))]
target=[F(1,10),F(53,70),F(33,175),F(9,175),F(1,350)]
def score(weight):
    t=[sum(v*metrics(r)[j] for r,v in weight.items()) for j in range(6)]
    t.append(sum(abs(t[i]-target[i]) for i in range(1,5))/2)
    return t
def extend(r,k):
    if len(r)==3 and k<=3 and canon[3][r]==canon[3][triple]:
        isolated=next(i for i,v in enumerate(r) if not v and not any(a>>i&1 for a in r))
        return r+(1<<isolated,)
    return r+((1<<len(r))-1,)
def stem(k):
    with contextlib.redirect_stdout(io.StringIO()):Y=certify(k)
    # a[P] is the history amplitude; the unit record is chi_P / sqrt(stem count).
    a={};h={};N=max(k,3)
    for n in range(N+1):
        for r,y in zip(multiplicity[n],Y[n]):
            a[r]=y.x*A(len(stems(r,k))).sqrt()/Y[0][0].x
            assert not a[r].contains(0)
    for n in range(1,7):
        if n>N:
            for r in multiplicity[n-1]:
                u=extend(r,k)
                assert stems(r,k)==stems(u,k)
                if r in a:
                    t=canon[n][u];assert t not in a
                    a[t]=a[r]
        for r in hist[n]:
            if n>N:
                here=canon[n][r] in a
                assert here==(canon[n-1][r[:-1]] in a and extend(r[:-1],k)==r)
        reps=[r for r in multiplicity[n] if r in a]
        g={r:stems(r,k) for r in reps}
        tot={};contrib={}
        for r in reps:
            z=a[r]*multiplicity[n][r]/A(len(g[r])).sqrt()
            contrib[r]=z
            for v in g[r]:tot[v]=tot.get(v,A(0))+z
        assert abs(sum(x*x for x in tot.values())-1)<A('0.00001')
        for r in reps:
            z=contrib[r];m=z*z*len(g[r])
            cross=z*sum(tot[v]-z for v in g[r])
            if twolabs(r):
                assert not cross.contains(0)
                log('lab class',k,n,r,float(m),float(cross))
            if n==3 and canon[3][r]==canon[3][triple]:
                log('isolated',k,n,float(m),float(cross))
        print('support',k,n,len(reps),sum(twolabs(x) for x in reps),len(set(map(frozenset,g.values()))))
        if n in (4,6):
            for t in range(1,k+1):
                p={v:z*z for v,z in tot.items() if len(v)==t}
                w=sum(p.values())
                assert w>0
                line=score({r:float(s/w) for r,s in p.items()}) if t>=3 else []
                log('stem readout',k,n,t,float(w),*[float(x) for x in line])
                if t==4:
                    for r in reps:
                        assert len(g[r])>=1
            # New prepared diagonal ensemble of completed histories with squared class weights.
            # Not an allowed perfect copier of nonorthogonal input vectors.
            s={r:float(contrib[r])**2*len(g[r]) for r in reps}
            log('changed class closing',k,n,sum(s.values()),*score({r:w/sum(s.values()) for r,w in s.items()}))
        if n==4:h={r:a[r] for r in reps}
    return h
def join(p,q):
    return p+tuple((x<<len(p))+(1<<len(p))-1 for x in q)
for k in (2,3,4):
    H=stem(k)
    for t in [2,5,10,30]:
        for tail in ['chain','antichain']:
            q=tuple((1<<i)-1 if tail=='chain' else 0 for i in range(t))
            test=[join(r,q) for r in H]
            assert all(stems(x,k)==stems(x[:4],k) for x in test)
            vals=[metrics(x)[:5] for x in test]
            log('tail',k,t,tail,*[float(x) for pair in zip(*vals) for x in [min(pair),max(pair)]])
    # Arbitrary transitive-percolation tail at p=1/2. Same stem vector, all paths.
    for n in [1,2,3,4,5,6]:
        total=sum(F(1,2**sum(marks(s))) for s in hist[n])
        assert total==1
        for s in multiplicity[n]:
            for r in H:
                # Every tail event already has at least four predecessors.
                assert min(j.bit_count() for j in join(r,s)[4:])>=k
        print('hidden tail class support',k,n+4,len(H)*len(multiplicity[n]))
    assert all(twolabs(join(r,lab)) for r in H)
# Measure-only version: diagonal law on all natural histories. Signed phases can differ freely.
def measure(n,p):
    w={r:c*p**marks(r)[0]*(1-p)**marks(r)[1] for r,c in multiplicity[n].items()}
    assert abs(sum(w.values())-1)<1e-8
    return w
prob={():F(1)}
for n in range(1,7):
    # Class tree. Earliest deletion class in canonical code, positives split equiprobably.
    parents={q:set() for q in multiplicity[n]}
    for r in hist[n]:parents[canon[n][r]].add(canon[n-1][r[:-1]])
    pick={q:min(v) for q,v in parents.items()}
    copies=Counter(pick.values())
    prob={q:prob[p]/copies[p] for q,p in pick.items()}
    assert sum(prob.values())==1
    if n<3:continue
    for label,w in [('tree',prob),('half',measure(n,F(1,2))),('tenth',measure(n,F(1,10)))]:
        print('probability',n,label,len(w),sum(map(twolabs,w)),*score(w))
        if n==5:print('mask86',label,w[canon[n][lab]])
    print('flat reference',n,*target)
# monotone coupling by common uniform link draws implies unique pair calibration
lo,hi=F(0),F(1)
for _ in range(50):
    m=(lo+hi)/2
    if score(measure(6,m))[0]<F(1,10):lo=m
    else:hi=m
print('calibration bracket',lo,hi)
P=A(str(lo.numerator))/lo.denominator+A(0,'1e-15')
weights={r:c*P**marks(r)[0]*(1-P)**marks(r)[1] for r,c in multiplicity[6].items()}
def evaluate(w):
    return [sum(v*int(metrics(r)[j].numerator)/int(metrics(r)[j].denominator) for r,v in w.items()) for j in range(6)]
vals=evaluate(weights)
print('calibrated predictions',*[x.str(10) for x in vals])
print('calibrated total variation',(sum(abs(vals[i]-A(target[i].numerator)/target[i].denominator) for i in range(1,5))/2).str(10))
