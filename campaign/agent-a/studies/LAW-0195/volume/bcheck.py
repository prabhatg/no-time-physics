"""Recheck B's 18 cases without adopting its bare truncation as an error bound."""
from flint import arb as R,ctx
from scipy.optimize import brentq
import numpy as np
from functools import lru_cache
ctx.prec=152
K=8192
def find(g,k,p):
    q=np.arange(K+1)/k
    a=np.hypot(1,q+p)
    b=np.hypot(1,q-p)
    s=a+b
    u=s/(a*b); u[0]/=2
    tail=float(R(3).zeta(K+1)*k**3/2)
    return brentq(lambda E:g*(np.sum(u/(s*s-E*E))+tail)-2*np.pi*k,0,2*np.sqrt(1+p*p)-1e-10,xtol=1e-15)
@lru_cache(None)
def table(k,p):
    assert K>=4*k and p in (0,1)
    C=[]
    for j in range(K+1):
        q=R(j)/k
        a=(1+(q+p)*(q+p)).sqrt()
        b=(1+(q-p)*(q-p)).sqrt()
        s=a+b
        C.append((s/(a*b*(2 if j==0 else 1)),s*s))
    return C,R(R(3).zeta(K+1)*k**3/2,3*R(5).zeta(K+1)*k**5)
def verify(k,p,g,E):
    assert E>0 and E*E<4+4*p*p
    c,t=table(k,p)
    z=E*E
    return g*(sum(a/(b-z) for a,b in c)+t)-2*R.pi()*k
def level(k,p,u):
    g=R(u)/10000
    z=round(find(u/10000,k,p)*10**14)
    for t in range(24):
        a,b=R(z-2**t)/10**14,R(z+2**t)/10**14
        if verify(k,p,g,a)<0 and verify(k,p,g,b)>0:
            return R((a+b)/2,(b-a)/2)
    raise ValueError
def output(x):
    return [int((x*10**6).lower().floor().unique_fmpz()),int((x*10**6).upper().ceil().unique_fmpz())]
print('k,g1e4,E0lo,E0hi,E2lo,E2hi,kappaLlo,kappaLhi,scoreLo,scoreHi')
for k in (2,8,32):
    for g in (1,100,3000,10000,30000,80000):
        a,b=(level(k,p,g) for p in (0,1))
        t=R(8).sqrt()
        kL=(4-a*a).sqrt()*k*R.pi()
        y=(t-b)/(t-(a*a+4).sqrt())
        if kL>10:assert abs(y-1)<R(1)/100
        if g==1:assert abs(y*R(2).sqrt()-1)<R(2)/10000
        print(k,g,*output(a),*output(b),*output(kL),*output(y),sep=',')
