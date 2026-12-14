"""Integer weights throughout. Compute full support without sampling."""
from fractions import Fraction as Q
from collections import defaultdict,Counter
from itertools import product
from math import pi,cos,sin
from cmath import exp
import csv

def step_law(n,e,initial):
    p,q=e.numerator,e.denominator
    weights=(p,2*(q-p),p)
    joint={(r,0):w for r,w in enumerate(initial) if w}
    for _ in range(n):
        new=defaultdict(int)
        for (r,k),mass in joint.items():
            for d,w in enumerate(weights,4):
                if w:
                    h=int(d>7-r)
                    new[r+d-8*h,k+h]+=mass*w
        joint=new
    out=Counter()
    for (r,k),w in joint.items():out[k]+=w
    return out

def poly(n,m,e,delta):
    # coefficients indexed by S-N*5+N
    a=[1]
    for t in range(n):
        v=e if t<m else delta
        p,q=v.numerator,v.denominator
        b=[0]*(len(a)+2)
        for i,w in enumerate(a):
            b[i]+=p*w
            b[i+1]+=2*(q-p)*w
            b[i+2]+=p*w
        a=b
    return {4*n+i:w for i,w in enumerate(a) if w}

def count_law(P,initial):
    out=Counter()
    for total,w in P.items():
        for r,f in enumerate(initial):
            if f:out[(r+total)//8]+=w*f
    return out

def stats(y,n):
    z=sum(y.values())
    mu=Q(sum(k*w for k,w in y.items()),z)
    var=Q(sum(k*k*w for k,w in y.items()),z)-mu**2
    return mu,var,Q(y[5*n//8],z),Q(sum(y[5*n//8+j] for j in [-1,0,1]),z),Q(sum(w for k,w in y.items() if 25*n+6*k<=29*64),z)

def check_hidden(n,m,delta):
    c=Counter()
    for b in product(range(2),repeat=n+m):
        for err in product(range(2),repeat=n):
            t=sum(err)
            weight=delta.numerator**t*(delta.denominator-delta.numerator)**(n-t)
            word=tuple(5+b[j+m]-(b[j]^err[j]) for j in range(n))
            c[word]+=weight
    z=sum(c.values())
    if n<=m:
        assert all(Q(w,z)==Q(2**s.count(5),4**n) for s,w in c.items()) and len(c)==3**n
    if n>m:
        assert Q(sum(w*(s[0]-5)*(s[m]-5) for s,w in c.items()),z)==(1-2*delta)*Q(-1,4)
    sums=Counter()
    for s,w in c.items():sums[sum(s)]+=w
    a=poly(n,m,Q(1,2),delta)
    assert set(a)==set(sums) and all(a[j]*z==sums[j]*sum(a.values()) for j in a)

def test():
    for delta in [Q(1,128),Q(127,128)]:
        for m in range(1,4):
            for n in range(1,6):check_hidden(n,m,delta)
    print("30 exact latent-bit enumerations incl covariance")
    stationary=[1]*8
    postlow=[0,0,0,0,1,3,4,4]
    with open('laws.csv','w') as f,open('support64.csv','w') as g:
        tab=csv.writer(f,lineterminator='\n')
        raw=csv.writer(g,lineterminator='\n')
        tab.writerow('N process epsilon m delta min max mean variance center band1 W29'.split())
        raw.writerow('process epsilon m delta K mass total'.split())
        def score(n,name,e,m,delta,initial):
            P=poly(n,m,e,delta)
            y=count_law(P,initial)
            if name!='memory':
                assert step_law(n,e,initial)==y
            mu,var,p0,band,complete=stats(y,n)
            if name!='after_low':
                assert mu==Q(5*n,8)
                noise=e*min(n,m)+delta*max(0,n-m)
                boundary=Q(sum(w*(s%8)*(8-s%8) for s,w in P.items()),64*sum(P.values()))
                assert var==noise/64+boundary
                b=21/128
                for i in range(1,8):
                    t=pi*i/4
                    z=exp(5j*n*t)*(1-float(e)*(1-cos(t)))**min(n,m)*(1-float(delta)*(1-cos(t)))**max(0,n-m)
                    b-=z.real/(128*sin(t/2)**2)
                assert abs(b-float(boundary))<1e-10
            tag=[name,str(e),m if name=='memory' else '-',str(delta) if name=='memory' else '-']
            if n==64:
                for k in sorted(y):raw.writerow(tag+[k,y[k],sum(y.values())])
            row=[n]+tag+[min(y),max(y)]+[format(float(x),'.13g') for x in (mu,var,p0,band,complete)]
            tab.writerow(row)
            if n==64:print(*row)
            return float(p0),float(band)
        for e in map(Q,['0','1/16','1/4','1/2','3/4','1']):
            a,b=score(64,'iid',e,64,e,stationary)
            assert (b==1)==(e==0)
            if e==Q(1,2):assert abs(b-.9513271)<1e-6
        score(64,'after_low',Q(1,2),64,Q(1,2),postlow)
        for n in [64,128,1024]:
            if n!=64:score(n,'iid',Q(1,2),n,Q(1,2),stationary)
            for m in [8,32,64]:
                for delta in [Q(1,128),Q(127,128)]:
                    a,b=score(n,'memory',Q(1,2),m,delta,stationary)
                    if n==64 and m==8:assert abs(a-(.793128358 if delta<.5 else .379519238))<1e-6
if __name__=='__main__': test()
