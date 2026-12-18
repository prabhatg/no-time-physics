"""Two simple hypotheses. Certify exact binomial design via monotone blocks."""
from flint import arb as A,ctx
from scipy.stats import binom
import numpy as np
import sympy as s
ctx.prec=180
r,d,T=s.symbols('r d T',positive=True)
lens=s.pi*(4*r+d)*(2*r-d)**2/12
ratio=s.factor(2*s.integrate(lens,(r,d/2,T/2))/(s.pi*T**4/24))
assert s.simplify(ratio-(1-d/T)**3*(1+d/T))==0
print('spatial lens ratio',ratio)
z=s.symbols('z')
print('derivative',s.factor(s.diff((1-z)**3*(1+z),z)))
lo=A(0);hi=A(1)
for _ in range(115):
    v=(lo+hi)/2
    if (1-v)**3*(1+v)>A(1)/2:lo=v
    else:
        assert (1-v)**3*(1+v)<A(1)/2
        hi=v
print('temporal and spatial offsets at half overlap',(1-(A(1)/2)**(A(1)/4)).str(14),lo.union(hi).str(14))
alpha=(A(5)/A(2).sqrt()).erfc()/2
goal=A(9)/10
p0=A(-4).exp();p1=A(-3).exp()
print('alpha and silent pair rates',*(v.str(15) for v in (alpha,p0,p1)))
def cdf(n,k,p):
    if k<0:return A(0)
    if k>=n:return A(1)
    t=(1-p)**n
    ans=t
    for j in range(k):
        t=t*(n-j)*p/((j+1)*(1-p))
        ans+=t
    return ans
def prob(n,k,p,upper):
    return 1-cdf(n,k-1,p) if upper else cdf(n,k,p)
for upper,null,alt in [(True,p0,p1),(False,p1,p0)]:
    # Numerical proposal only, followed by an exact search certificate.
    ns=np.arange(1,5001)
    if upper:
        ks=binom.isf(float(alpha),ns,float(null)).astype(int)+1
        idx=np.flatnonzero(binom.sf(ks-1,ns,float(alt))>=.9)[0]
    else:
        ks=binom.ppf(float(alpha),ns,float(null)).astype(int)-1
        idx=np.flatnonzero(binom.cdf(ks,ns,float(alt))>=.9)[0]
    n=int(ns[idx]); k=int(ks[idx])
    f=prob(n,k,null,upper);power=prob(n,k,alt,upper)
    assert f<alpha and power>goal
    groups=0
    for h in set(ks[:idx]):
        a=1+int(np.where(ks[:idx]==h)[0].min())
        b=1+int(np.where(ks[:idx]==h)[0].max())
        # For upper rejection the size and power grow in n, so even a
        # more permissive cut fails size at a and this cut fails power at b.
        l,u=(a,b) if upper else (b,a)
        assert prob(l,int(h)+(-1 if upper else 1),null,upper)>alpha
        assert prob(u,int(h),alt,upper)<goal
        groups+=1
    print('reject',('independent if K>=' if upper else 'shared if K<='),k,'n',n,
          'size',f.str(13),'power',power.str(13),'smaller n blocks',groups)
for p in [p0,p1]:
    print('Fisher per exposure for log joint count probability',(p/(1-p)).str(12))
