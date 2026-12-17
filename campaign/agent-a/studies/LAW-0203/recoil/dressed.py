"""Verified off-grid extension to arbitrary Arb physical p. No context change."""
from flint import arb as A
from functools import lru_cache
from itertools import product
from math import fsum

def dot(x,y):return x[0]*y[0]+x[1]*y[1]+x[2]*y[2]
@lru_cache(None)
def modes(N):
    a=A(1)/N if N else A(0)
    for_n=[]
    for k in product(range(-8,9),repeat=3):
        if 0<dot(k,k)<=64:
            k=tuple(A(z)/4 for z in k)
            K=tuple(2*(a*z/2).sin()/a for z in k) if N else k
            d=dot(K,K)
            om=2*(a*d.sqrt()/2).asinh()/a if N else d.sqrt()
            Z=a*om/(a*om).sinh() if N else A(1)
            for_n.append((k,K,d,om,Z/(16*om*(8*A.pi())**3)))
    return for_n
def elements(p,N):
    a=A(1)/N if N else A(0)
    d=a.tanh()**2
    def band(p):
        e=(1+dot(p,p)).sqrt()
        if not N:return e,e
        b=sum(1-(x*a).cos() for x in p)
        s=sum((x*a).sin()*(x*a).sin() for x in p)
        c=(((1-d)*(1+s)+d*b*b).sqrt()-d*b)/(1-d)
        assert c>b
        return e,c.acosh()/a
    e,w=band(p)
    rows=[]
    for k,K,D,om,z in modes(N):
        r=tuple(x-y for x,y in zip(p,k))
        l,v=band(r)
        S=1-(1+dot(p,K)*dot(r,K)/D)/(e*l)
        assert S>0
        rows.append((v+om,1/l,z*S*((w/e+v/l)/2)**2))
    return e,w,rows
@lru_cache(None)
def bval(N):
    e,w,rows=elements((A(0),)*3,N)
    l=A(0);r=A(1)/8
    def F(b):return w+b/e-1-sum(z/(x+y*b-1) for x,y,z in rows)
    assert F(l)<0<F(r)
    for j in range(76):
        t=(l+r)/2
        z=F(t)
        if z>0:r=t
        else:
            assert z<0
            l=t
    return l.union(r)
scale=10**20
def box(z):return A(z,1)/scale
def dressed(p,a):
    N=0 if a==0 else int((1/a).unique_fmpz())
    t=tuple(abs(A(x)) for x in p)
    grid=tuple(int((x*scale).mid().floor().unique_fmpz()) for x in t)
    assert all(box(g).contains(x) for g,x in zip(grid,t))
    return _solve(tuple(sorted(grid)),N)
@lru_cache(None)
def _solve(grid,N):
    b=bval(N)
    e,w,rows=elements(tuple(map(box,grid)),N)
    W=w+b/e
    pairs=[(x+y*b,z) for x,y,z in rows]
    vals=[(float(x),float(z)) for x,z in pairs]
    E=float(W)
    for j in range(12):E=float(W)-fsum(z/(x-E) for x,z in vals)
    lo=A(E)-A(1)/10**13
    hi=A(E)+A(1)/10**13
    assert all(x>hi for x,z in pairs)
    def F(t):return W-t-sum(z/(x-t) for x,z in pairs)
    assert F(lo)>0>F(hi)
    return lo.union(hi)
if __name__=='__main__':
    from flint import ctx
    ctx.prec=128
    for P in range(4):
        w=dressed((0,0,A(P)/2),1/A(128))
        print(P,int((2*w*10**9+A('.5')).floor().unique_fmpz()))
