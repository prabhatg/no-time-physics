"""Independent scalar integrals in a convergence strip by ordered sectors."""
from itertools import permutations
from scipy.integrate import quad
from math import gamma
import heat as h
import sympy as S
eps=.83;D=2-eps
def numeric(p,m):
    total=0
    scale=3+sum(p)-2*D
    for i,j,k in permutations(range(3)):
        # a_i=l, a_j=l*t, a_k=l*t*u. Integrate l analytically.
        def inner(t):
            def integrand(u):
                den=(1+u+t*u)**D*(m[i]+t*(m[j]+u*m[k]))**scale
                return u**p[k]/den
            return quad(integrand,0,1,epsabs=2e-13,epsrel=2e-13)[0]
        # m_i=0 gives one more explicit t^(-scale) singularity
        if not m[i]:
            def inner(t):
                return quad(lambda u:u**p[k]/((1+u+t*u)**D*(m[j]+u*m[k])**scale),0,1,
                            epsabs=2e-13,epsrel=2e-13)[0]
        exponent=p[j]+p[k]+1-D-(scale if not m[i] else 0)
        assert exponent>-1
        total+=quad(inner,0,1,weight='alg',wvar=(exponent,0),epsabs=2e-12,epsrel=2e-12)[0]
    return gamma(scale)*total/gamma(eps)**2
for m in (4,0):
    for p in [(0,0,0),(3,0,0),(0,0,3),(2,1,1),(1,1,1)]:
        if not m and p[2]:continue
        x=numeric(p,(1,1,m))
        y=float(h.Qfield.to_sympy(h.sun(*p,0,m)).subs({'eps':eps,'L':4**(-eps)}))
        print(m,p,'%.12g %.12g'%(x,y))
        assert abs(x-y)<1e-10
