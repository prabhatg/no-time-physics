import numpy as np
from scipy.integrate import quad
M,R=1.0,10.0;rho=3*M/(4*np.pi*R**3);Ns=np.sqrt(1-2*M/R)
def lnN(r,a):
    f=lambda s:(M*s**3/R**3+4*np.pi*s**3*a*rho*(1-s**2/R**2))/(s*(s-2*M*s**3/R**3))
    I,_=quad(f,max(r,1e-12),R,epsabs=1e-14,epsrel=1e-13)
    return np.log(Ns)-I
grr=lambda r:1/np.sqrt(1-2*M*r**2/R**3)
def excess(a):
    g=lambda r:grr(r)*(np.exp(-lnN(r,a))-np.exp(-lnN(r,0)))
    I,_=quad(g,0,R,epsabs=1e-12,epsrel=1e-11,limit=200)
    return Ns*2*I
print("1. Interior diameter delay (surface-clock units) relative to zero radial pressure, LAW-0326 star M=1, R=10")
for a,lab in [(0.05,"alpha=.05 (q=1)"),(0.03,"alpha=.03 (q=.6)")]:
    print(f"   {lab}: {excess(a):.8f}")
print("   A reports .04681072 (q=1) and .02806914 (q=.6)")
print()
print("2. Variance correction: halving .0000297931 gives",0.0000297931/2,"; stochastic .0000153560 +- .0000003383 ->",round((0.0000153560-0.0000148966)/0.0000003383,2),"SE")
