"""Independent quadrature on selected annular response ordinates."""
import numpy as np
from scipy.special import jv
from scipy.integrate import quad
from torque import model,gap
m=model(.00002,.5)
def say(*a):print(*(f'{x:.9g}' if isinstance(x,(np.float64,float)) else x for x in a))
# 8-point panels integrating to k=.35. Bessel products oscillate as fast as 52000.
x,w=np.polynomial.legendre.leggauss(8)
k=(np.arange(.0001,.35,.0002)[:,None]+x*.0001).ravel()
wt=np.tile(w*.0001,len(k)//8)
for n,h,ri,ro,a,b in ((120,1,13004,22998,98.58,54.33),(18,1,23505,25999,98.62,54.13),(54,3,23505,25999,98.62,54.13)):
    def prim(t):
        return t*jv(n+1,t) + n*(1-jv(0,t)-2*sum(jv(j,t) for j in range(2,n+1,2)))
    I=(prim(ro*k)-prim(ri*k))/k**2
    for j in [100,201,401,800,1600]:
        v=quad(lambda r:r*jv(n,k[j]*r),ri,ro,limit=150,epsabs=.00001)[0]
        assert abs(I[j]-v)<1e-8*(ro**2-ri**2)
    for mu in (0,1/14,1/36.3296113):
        u=np.hypot(k,mu)
        M=8*n/h**2*6.67430e-11*2e4**2*1e-15
        ours=np.exp(-gap[:,None]*u)@(wt*k*I**2*M*(1-np.exp(-a*u))*(1-np.exp(-b*u))/u**3)
        base=m(mu)[{120:0,18:1,54:2}[n]]
        err=max(abs(ours-base))/max(base)
        say('n mu peak error',n,mu,max(ours),err)
        assert err<1e-5
