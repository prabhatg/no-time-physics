"""Characters of SU(3) by repeated fundamental and antifundamental products."""
from flint import arb as A,ctx
from collections import Counter
from math import comb
from functools import lru_cache
ctx.prec=240
def show(*xs): print(*(x.str(11) if isinstance(x,A) else x for x in xs))
def dim(p,q):return (p+1)*(q+1)*(p+q+2)//2
@lru_cache(None)
def tensor(k):
    if k==0:return {(0,0):1}
    s=Counter()
    for (p,q),m in tensor(k-1).items():
        for i,j in [(1,0),(-1,1),(0,-1),(-1,0),(1,-1),(0,1)]:
            if p+i>=0 and q+j>=0:s[p+i,q+j]+=m
    assert sum(dim(*x)*m for x,m in s.items())==6**k
    return dict(s)
def f(x):return 1-(-x).exp()
def parts(R,T):
    B=R*f(T)+T*f(R)-f(R)*f(T)
    return B,R*T-B
@lru_cache(None)
def coeff(k):
    d=Counter()
    for j in range(k+1):
        for (p,q),m in tensor(j).items():
            a,b=max(p,q),min(p,q)
            d[a,b]+=comb(k,j)*(-1)**j*6**(k-j)*m*dim(p,q)
    assert sum(d.values())==0
    return dict(d)
def moment(k,B,Z):
    v=A(0)
    for (p,q),m in coeff(k).items():
        cas=A(p*p+q*q+p*q+3*p+3*q)/4
        v+=m*(-cas*B-Z*int((p-q)%3!=0)).exp()
    return v/9**k
def masks(B,Z):
    t=moment(3,B,Z);s=moment(4,B,Z)
    return 3*s-2*t,173*t-172*s
if __name__=='__main__':
    for k in [1,2,3,4]:print('coeff',k,coeff(k))
    for k in [3,4]:
        for j in range(k):
            assert sum(m*(p*p+q*q+p*q+3*p+3*q)**j for (p,q),m in coeff(k).items())==0
        assert 3*sum(-m for (p,q),m in coeff(k).items() if (p-q)%3!=0)==2*9**k
    for j in range(10):
        T=A(1)/10**j
        for name,law in [('candidate',lambda t:parts(A(1),t)),('heat',lambda t:(t,A(0))),('center',lambda t:(A(0),t)),('mixed',lambda t:(t/2,t/2))]:
            l=masks(*law(T))[0];u=masks(*law(T/2))[1]
            gap=l-2*u
            assert gap>0 or gap<0
            show(name,j,'full lower, half upper, gap, gap/T²',l,u,gap,gap/(T*T))
            if name!='candidate':assert gap<0
            if name=='candidate' and j==9:assert gap>0
    show('limit',(-A(1)).exp()/6)
