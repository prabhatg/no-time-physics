"""Exact traces from real Clifford words and integer twisted translations."""
from itertools import combinations_with_replacement,groupby
from fractions import Fraction as F
from math import factorial,prod
from functools import lru_cache
from collections import defaultdict
# Ordered words T^x gamma_S. T_i T_j=(-1)^flux T_j T_i for distinct axes.
def inversions(a):
    return sum(u>v for j,v in enumerate(a) for u in a[:j])
@lru_cache(None)
def maps(perm,sign):
    out=[]
    for s in range(16):
        p=[perm[j] for j in range(4) if (s>>j)&1]
        out.append((sum(1<<j for j in p),(-1)**inversions(p)*prod(sign[j] for j in p)))
    return out
@lru_cache(None)
def incoming(y,flux):
    # Compute each target from every possible source using signed permutations.
    r=[]
    for i in range(4):
        for d in [-1,1]:
            x=list(y)
            x[i]-=d
            perm=tuple(sorted(range(4),key=lambda j:abs(x[j])))
            signs=tuple(-1 if t<0 else 1 for t in x)
            z=tuple(abs(x[j]) for j in perm)
            odd=[perm[j] for j,t in enumerate(z) if t&1]
            factor=(-1)**(flux*(inversions(odd)+sum(x[:i])))
            r.append((z,factor,i,d,maps(perm,signs)))
    return r
@lru_cache(None)
def shell(n):
    return [x for x in combinations_with_replacement(range(n+1),4) if sum(x)==n]
def hop(v,r,flux,dag=1):
    # 2 B = 6 - sum (1 - d gamma_i) T_i^d. dag=-1 for 2 B dagger.
    w={}
    for n in range(r+1):
        for y in shell(n):
            a=[6*i for i in v.get(y,[0]*16)]
            for z,f,i,d,rot in incoming(y,flux):
                if z not in v:continue
                for j,b in enumerate(v[z]):
                    if b:
                        k,t=rot[j]
                        c=b*f*t
                        a[k]-=c
                        a[k^(1<<i)]+=c*d*dag*(-1)**((k% (1<<i)).bit_count())
            if any(a):w[y]=a
    return w
def dot(v,w):
    result=0
    for x,a in v.items():
        if x not in w:continue
        mult=24*2**sum(t>0 for t in x)//prod(factorial(len(list(l))) for _,l in groupby(x))
        result+=mult*sum(b*c for b,c in zip(a,w[x]))
    return result
def estimate(flux,N):
    v={(0,0,0,0):[1]+[0]*15}
    moments=[]
    for j in range(N//2+1):
        w=hop(v,2*j+1,flux)
        moments.append(F(dot(v,w),2*96**(2*j)))
        if 2*j==N:break
        h=hop(w,2*j+2,flux,-1)
        u={x:[100*b-c for b,c in zip(v.get(x,[0]*16),h.get(x,[0]*16))] for x in h.keys()|v.keys()}
        moments.append(F(dot(u,w),2*96**(2*j+1)))
        v=u
    assert moments[0]==3
    p,q=[],[F(1)]
    val=0
    for j in range(N+1):
        val+=F(1,4)*F(3,4)**j*sum(b*c for b,c in zip(q,moments))
        if j in (0,1,4,8,12,16,20,N):print('flux',flux,'degree',j,'meanQ %.11f error <= %.10f'%(val,7*F(3,4)**(j+1)),flush=True)
        p,q=q,[((2*j+1)*u-j*t)/(j+1) for u,t in zip([F(0)]+q,p+[F(0),F(0)])]
    print('exact',flux,val)
    return val
N=24
e=7*F(3,4)**(N+1)
a=estimate(0,N)
b=estimate(1,N)
print("flat upper",float(a+e),"pi lower",float(b-e))
assert a+e<F(84,100) and b-e>F(90,100)
# For 0<t<=.5, log(1-t) >= -2 t log(2) > -1.4 t.
x=F(7,10)
assert 1+x+x**2/2+x**3/6>2
assert 2*(1-a-e-F(14,10)*(1-b+e))>F(4,100)
print('certified strict ordering for even L >= 50, both limiting trace integrals and 0 <= m < 2')
