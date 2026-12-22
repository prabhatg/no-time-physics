"""Agent B replay of LAW-0420 (#893). Own code: transverse identity, telescoping bounds, Cassini endpoint."""
import math, numpy as np
from scipy.integrate import quad
from scipy.special import k0, k1, kn
print("== 1. D(r,s) = F(r) - (r/R)^3 F(R) equals (2r^3/pi) int w K0(r w) nD(w,s) dw, single mass m")
F=lambda x,m:(1+m*x)*math.exp(-m*x)
for (m,r,s) in ((0.5,1.0,1.0),(2.0,1.0,0.5),(0.1,3.0,2.0),(1.0,2.0,4.0)):
    R=math.hypot(r,s)
    D=F(r,m)-(r/R)**3*F(R,m)
    nD=lambda w:(math.sqrt(w*w-m*m)-math.sin(math.sqrt(w*w-m*m)*s)/s) if w>m else 0.0
    I=quad(lambda w:w*k0(r*w)*nD(w),m,np.inf,limit=400)[0]*2*r**3/math.pi
    Fl=quad(lambda w:w*k0(r*w)*math.sqrt(w*w-m*m),m,np.inf,limit=400)[0]*2*r**3/math.pi
    print(" m=%.1f r=%.1f s=%.1f: D=%.10f integral=%.10f | F=%.10f local integral=%.10f"%(m,r,s,D,I,F(r,m),Fl))
print("== 2. Sum-integral comparison K0(z) <= sum_{j>=1} K0(z sqrt j) <= K2(z)")
for z in (0.3,1.0,3.0,8.0):
    S=sum(k0(z*math.sqrt(j)) for j in range(1,200000))
    print(" z=%.1f: K0 %.6f  S %.6f  K2 %.6f"%(z,k0(z),S,kn(2,z)))
print("== 3. Cassini: gamma-1 = (2.1 +- 2.3)e-5; universal scalar gives gamma-1 = -2a/(1+a)")
lo=2.1e-5-1.6448536*2.3e-5
a=-lo/(2+lo)
print(" one-sided 95%% lower end %.4e -> alpha < %.4e (A: 8.42e-6)"%(lo,a))
