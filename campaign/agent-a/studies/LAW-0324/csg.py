from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import sympy as sy
@lru_cache(None)
def volume(P):
    n=len(P);K=sy.zeros(n)
    for j in range(n):
        for i in range(j):
            if i in P[j]:K[i,j]=sy.Rational(1,2)-sum(K[i,h] for h in P[j])/12
    return F((sy.eye(n)+K*K.T).det(method='bareiss'))
def reduce(P,S):
    S=sorted(S)
    return tuple(frozenset(i for i,a in enumerate(S) if a in P[j]) for j in S)
def change(P,j):
    a=list(range(len(P)));a[j:j+2]=[j+1,j]
    return tuple(frozenset(a[t] for t in P[i]) for i in a)
def enum():
    flat={():F(1)};stop=flat;retry=flat;odds={}
    for n in range(6):
        x={};y={};z={};bad=0;tot=0
        for P in flat:
            steps={}
            for bits in product((0,1),repeat=n):
                D=frozenset(i for i in range(n) if bits[i])
                below=frozenset().union(*(P[i] for i in D))
                if not below<=D:continue
                q=F(1,2**(n-len(below)))
                R=P+(D,)
                assert all(i<j for j,V in enumerate(R) for i in V)
                assert all(R[i]<=V for V in R for i in V)
                x[R]=flat[P]*q
                s=q*volume(P)/volume(R)
                assert s<=q
                y[R]=stop[P]*s
                assert y[R]==x[R]/volume(R)
                steps[D]=s
            den=sum(steps.values());assert 0<den<=1
            assert sum(x[P+(d,)] for d in steps)==flat[P]
            for d,s in steps.items():
                z[P+(d,)]=retry[P]*s/den
                odds[P,d]=s/steps[frozenset()]
                for e in steps:
                    if d==e:continue
                    U=d|e
                    if len(U)==n:continue
                    M=reduce(P,U)
                    def rel(w):return frozenset(i for i,t in enumerate(sorted(U)) if t in w)
                    a=odds[M,rel(d)]/odds[M,rel(e)]
                    tot+=1
                    if a!=s/steps[e]:
                        bad+=1
                        if bad==1 and n<=2:print('Bell',P,d,e,s/steps[e],a)
        cov=0
        for P in x:
            for j in range(n):
                if j in P[j+1]:continue
                R=change(P,j)
                assert x[P]==x[R] and y[P]==y[R]
                if z[P]!=z[R]:
                    cov+=1
                    if cov==1 and n==2:print('retry',P,R,z[P],z[R])
        assert sum(z.values())==1
        print('size histories comparisons BellBad retrySwapBad',n+1,len(x),tot,bad,cov)
        flat,stop,retry=x,y,z
enum()
