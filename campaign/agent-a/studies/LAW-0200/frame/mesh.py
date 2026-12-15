"""Arb grid and independent floating-pole proposal."""
from flint import arb as A,ctx
import numpy as np
ctx.prec=140
def trial(w,l):
    d=np.arange(l//2+1)
    e=np.sin(np.pi*d/l)**2*(w/np.pi)**2
    z=np.ones_like(d,dtype=np.float64)*2
    z[0]=z[-1]=1
    i,j=np.triu_indices(len(e))
    g=1+e[i]+e[j]
    h=z[i]*z[j]*(1+(i!=j))
    def sums(s,rest=False):
        f=t=0.
        for k in d:
            a=np.sqrt(g+e[k])
            b=np.sqrt(g+e[abs(k-1)]) if not rest else a
            u=a+b
            den=1/(u*u-s)
            m=h*u*den/(2*a*b)
            # sum the links 0->1,1->2,...,L/2-1->L/2 twice
            fac=z[k] if rest else (2 if k else 0)
            f+=fac*np.sum(m)
            t+=fac*np.sum(m*den)
        return f,t
    for e0 in (1.50,1.99):
        b=sums(e0**2,True)[0]
        x=e0**2+(w/l)**2
        for j in range(6):
            m,t=sums(x)
            if abs((m-b)/t)<1.e-12:break
            x-=(m-b)/t
        yield round(x*10**10)

for w,l in [(8,32),(16,64),(32,128),(64,256),(16,128),(16,256),(16,512)]:
    a=2*A.pi()/w
    def tick(x):
        t=int((x*10**12+A(1)/2).floor().unique_fmpz())
        assert abs(t-x*10**12)<1
        return t
    print(w,l,tick(a),*(list(trial(w,l)) if w==16 else []))
    for i in range(l//2+1):
        print(tick((2*(i*A.pi()/l).sin()/a)**2))
