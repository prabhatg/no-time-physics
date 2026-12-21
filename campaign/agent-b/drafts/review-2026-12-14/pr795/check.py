# Agent B independent checks of LAW-0376
import sympy as sp, numpy as np
r8=sp.sqrt(8)
A=sp.Matrix([[5,-r8,0,0],[-r8,5,-2,0],[0,-2,5,-r8],[0,0,-r8,5]])
print("1 grounded caps:",[sp.nsimplify(A[i,i]+sum(A[i,j] for j in range(4) if j!=i)) for i in range(4)])
print("1 eigenvalues:",sorted(A.eigenvals().keys()),"(Chebyshev extrema of [1,9], d=3: 1,3,7,9)")
Ai=A.inv(); P=sp.simplify(Ai[0,0]); r=sp.simplify(Ai[3,0]/sp.sqrt(Ai[0,0]*Ai[3,3]))
m,w=5,4; delta=1/sp.chebyshevt(3,sp.Rational(m,w))
print("1 P =",P," r =",r," delta = 1/T3(5/4) =",delta," saturated:",sp.simplify(r-delta)==0)
s=sp.symbols('s',positive=True)
def Y(s0,G=sp.eye(4)):
    M=(A+s0*G).inv(); return M[3,0]
for s0 in (1,4):
    yh=Y(s0); yr=Y(s0,sp.diag(1,2,2,1))
    print("2 s=%d normalized target %.8f  weighted V (1 pC, 1 nF): %.3f uV  rival (inner conductances doubled): %.3f uV"%(s0,float(yh/P),float(yh*1e3),float(yr*1e3)))
print("2 C_s r at s=1:",sp.nsimplify(sp.Rational(189,640)*r),"=",float(sp.Rational(189,640)*r))
kB=1.380649e-23; print("2 thermal rms at 300 K: %.4f uV"%(np.sqrt(kB*300*float(P)/1e-9)*1e6))
# 3 Chebyshev bound on random matrices with spectrum in [1,9] and graph distance 3 (path of 4 nodes)
rng=np.random.default_rng(1); worst=0
from numpy.polynomial import chebyshev as C
T3=np.cos(3*np.arccosh(1.25)*1j).real if False else 4*1.25**3-3*1.25
for _ in range(20000):
    off=rng.uniform(-3,3,3); d=rng.uniform(0,6,4)
    M=np.diag(d)+np.diag(off,1)+np.diag(off,-1)
    ev=np.linalg.eigvalsh(M); M=(M-ev[0]*np.eye(4))*(8/(ev[-1]-ev[0]))+np.eye(4)
    Mi=np.linalg.inv(M); rr=abs(Mi[3,0])/np.sqrt(Mi[0,0]*Mi[3,3]); worst=max(worst,rr*T3)
print("3 max |r|/delta over 20000 random tridiagonal [1,9] matrices: %.6f (bound says <= 1)"%worst)
# 4 hidden-population rival
T=7; a=sp.Rational(7,3); Sp=sp.Matrix([[a+sp.Rational(1,T),sp.Rational(1,T)],[sp.Rational(1,T),a+sp.Rational(1,T)]])
print("4 released transfer of the Gaussian look-alike:",sp.simplify(Sp.inv()[1,0]),"(A: -9/385; true frozen-label transfer 0)")
ek=-2/(T*a+1)**2; print("4 excess kurtosis:",ek,"; samples for 5 standard errors with var 24/N: %.3g"%float(24*25/ek**2))
