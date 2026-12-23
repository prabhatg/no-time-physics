"""Agent B replay of LAW-0440 (#934). Own code."""
from fractions import Fraction as Fr
from math import comb, pi, sqrt
import numpy as np
from scipy.integrate import quad
from scipy.special import ive
print("== 1. return sums S_d(t) = sum_k P(walk at origin after k steps) on Z^d, threshold 1")
def p1(n): return Fr(comb(2*n,n),4**n)                       # Z^1, 2n steps
def p2(n): return p1(n)**2                                    # Z^2 (rotated product)
from math import factorial as f
def p3(n):                                                     # Z^3: C(2n,n)/36^n * sum over j+k+l=n of (n!/(j!k!l!))^2
    return Fr(comb(2*n,n),36**n)*sum((f(n)//(f(j)*f(k)*f(n-j-k)))**2 for j in range(n+1) for k in range(n+1-j))
for d,p in ((1,p1),(2,p2)):
    S=Fr(0); n=0
    while S<1: n+=1; S+=p(n)
    print("   d=%d: first reaches 1 at depth %d, S = %.10f"%(d,2*n,float(S)))
S=Fr(0)
for n in range(1,9): S+=p3(n)
print("   d=3: S(16) = %.10f (A: 0.3587216373)"%float(S))
u=quad(lambda t: ive(0,t/3)**3*1.0,0,np.inf,limit=500)[0]   # u = int e^{-t} I0(t/3)^3 dt = expected visits incl. start
print("   d=3: total expected returns u-1 = %.6f < 1, Polya return probability 1-1/u = %.7f (A: 0.3405373)"%(u-1,1-1/u))
v4=quad(lambda t: ive(0,t/4)**4,0,np.inf,limit=500)[0]
print("   d=4: total expected returns %.6f; so the stop at 3 needs a threshold above %.4f (A uses 1)"%(v4-1,u-1))
print("== 2. scalar radiation / GR quadrupole radiation, orbit-averaged, own Kepler integration")
def ratio(e,N=20000):
    E=np.linspace(0,2*pi,N,endpoint=False); w=1-e*np.cos(E)       # dt proportional to (1-e cos E) dE
    # unit a, GM=1: x=cosE-e, y=sqrt(1-e^2) sinE; mean motion 1 -> derivatives by spectral differentiation in time
    t=E-e*np.sin(E); tt=np.linspace(0,2*pi,N,endpoint=False)
    Et=np.interp(tt,t,E,period=2*pi)
    for _ in range(50): Et=Et-(Et-e*np.sin(Et)-tt)/(1-e*np.cos(Et))
    x=np.cos(Et)-e; y=np.sqrt(1-e*e)*np.sin(Et)
    k=np.fft.fftfreq(N,1/N)
    d3=lambda f: np.real(np.fft.ifft((1j*k)**3*np.fft.fft(f)))
    Ixx,Iyy,Ixy=d3(x*x),d3(y*y),d3(x*y)
    tr=Ixx+Iyy; II=Ixx**2+Iyy**2+2*Ixy**2
    scal=np.mean(tr**2+2*II)/60; gr=np.mean(II-tr**2/3)/5
    return scal/gr
for e,a in ((0,'1/6'),(0.087777023,'0.1667321416'),(0.617133,'0.1683018291'),(0.9,'0.1689416030')):
    print("   e=%-11s ratio %.10f (A: %s)"%(e,ratio(e,2**15 if e<0.8 else 2**18),a))
for name,y,sd in (("J0737",0.999963,6.3e-5),("B1913",0.9983,1.6e-3)):
    r=ratio(0.087777023 if name=="J0737" else 0.617133,2**15)
    print("   %s: scalar predicts %.4f of GR decay; observed %.6f, z = %.0f"%(name,r,y,(r-y)/sd))
print("== 3. grain length relative to the Planck length")
lp=1.616255e-35; print("   A's grain 3.3881459e-35 m = %.4f Planck lengths; 52 um force anisotropy ~ (grain/52um)^2 = %.1e"%(3.3881458980729625e-35/lp,(3.3881458980729625e-35/52e-6)**2))
