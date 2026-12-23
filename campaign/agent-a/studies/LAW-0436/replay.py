"""Count arc histograms with integer square-root enclosures, then test exchange."""
from math import factorial,comb,isqrt,prod,ceil,log
from itertools import product
import numpy as np
from scipy.stats import binom
def hist(L,n):
    for r in product(range(L+1),repeat=n):
        if sum(r)<=L:
            v=r+(L-sum(r),)
            def mass(s):
                return prod(comb(n,t+s)**a if 0<=t+s<=n else 0 for t,a in enumerate(v) if a)
            yield v,factorial(L)//prod(map(factorial,v)),{s:mass(s) for s in range(-n,n+3)}
def bound(n,L):
    den=2**(19*n)
    scale=10**24
    norm=num=lo=hi=0
    for a,i,A in hist(L,n):
        for b,j,B in hist(19-L,n):
            if a[0]+b[0]==0:continue
            num+=i*j
            P=sum(A[s]*B[s] for s in range(-n,n+1))
            Q=sum(A[s+2]*B[s] for s in range(-n,n+1))
            norm+=i*j*P
            t=P*Q*scale**2
            u=isqrt(t)
            lo+=i*j*u
            hi+=i*j*(u+(u*u<t))
    assert norm==den and num==(n+1)**19-n**19
    print(n,L,lo,hi,den*scale,'%.15f'%(lo/(den*scale)))
    if n==1:assert hi==lo==scale
    return lo,hi
print("layers offset lower upper denominator approximate")
for n in (1,2):
    v=[bound(n,L) for L in range(1,10)]
l,u=v[0][0],v[6][1]
assert l*100000>17419673*u and v[0][1]*100000<17419674*v[6][0]
print('ratio %.10f'%(l/u))
A=np.array([[-2,0],[-2,1],[-1,-2],[-1,0],[1,0],[1,2],[2,-1]])
def pad(a):
    return np.column_stack((a+3,4-a.sum(axis=1)))
a,b=pad(A),pad(A*[1,-1])
assert np.array_equal(np.sort(a,axis=0),np.sort(b,axis=0))
assert np.array_equal(a.T@a,b.T@b)
def hits(c,x,y):
    mat=np.all(c[:,None,:]-c[None,:,:]==[x,y,-x-y],axis=-1)
    return int(mat.sum())
for t in range(-10,11):
    for x,y in ((t,0),(0,t)):
        assert hits(a,x,y)==hits(b,x,y)
assert [hits(c,1,-1) for c in (a,b)]==[2,0]
print("joint shift counts",hits(a,1,-1),hits(b,1,-1))
assert ceil(2*49**2*log(100))==22115 and 22115//49+1==452
for n,k in ((22115,452),(7000,143),(6488,133)):
    x=np.arange(n+1)
    size=binom.sf(n+k-1,2*n,.5)
    miss=binom.pmf(x,n,.5)@binom.cdf(n+k-1-x,n,.5+2/49)
    assert max(size,miss)<.01
    print(n,k,'size %.12g miss %.12g'%(size,miss))
