# Agent B independent checks of LAW-0243 (PR #525)
import numpy as np
from math import pi, exp, sqrt
print("== A. Diatomic chain: A's counterexample to my position bound ==")
m1,m2,d,k1,k2=1.,2.,.2,1.,9.
mu=m1*m2/(m1+m2); Om2=(k1+k2)/mu
tau=np.array([0,d]); tau-= (np.array([m1,m2])@tau)/(m1+m2)
print(f" my bound Om^2 sum m tau^2 = {Om2*(m1*tau[0]**2+m2*tau[1]**2):.4f}; exact g^2/(k1+k2) = {(k1*d-k2*(1-d))**2/(k1+k2):.4f}")
print(f" clamped {k1*d*d+k2*(1-d)**2:.4f} - relaxed {k1*k2/(k1+k2):.4f} = {k1*d*d+k2*(1-d)**2-k1*k2/(k1+k2):.4f}")
for first in (0,1):
  N=512; ms=[];X=[];ks=[]
  for c in range(N):
    for b in ((0,1) if first==0 else (1,0)):
      ms.append((m1,m2)[b]); X.append(c+(0,d)[b] if first==0 else c+(0,d)[b]-(d if b==1 else 0))
  X=np.array(sorted(X)); ms=np.array([m1 if abs((x%1))<1e-9 or abs((x%1)-1)<1e-9 else m2 for x in X]) if first==0 else None
  if first==1: break
  n=len(X); K=np.zeros((n,n))
  for i in range(n-1):
    kk=k1 if abs((X[i+1]-X[i])-d)<1e-9 else k2
    K[i,i]+=kk;K[i+1,i+1]+=kk;K[i,i+1]-=kk;K[i+1,i]-=kk
  Xc=X-(ms@X)/ms.sum()
  Wh=np.diag(1/np.sqrt(ms)); ev,V=np.linalg.eigh(Wh@K@Wh); x=V.T@(np.sqrt(ms)*Xc)
  hi=ev>Om2/2; lo=(ev>1e-9)&~hi
  print(f" free chain N={N}: optical-band strength per cell {np.sum(ev[hi]*x[hi]**2)/N:.5f} (A 4.89077); total B={Xc@K@Xc:.3f}, sum b={np.sum(ev[ev>1e-9]*x[ev>1e-9]**2):.3f}")
print("== B. The 5.43 meV candidate ==")
hbarc=1.97327e-7; h=4.135667696e-15; G=6.674e-11
for mm in (20e-3,5.43157e-3):
  lam=hbarc/mm; nu=mm/h; kin=mm*1e-6/2/h
  P=2*pi*G*(1/3)*19000*15000*lam**2*exp(-20e-6/lam)*(1-exp(-20e-6/lam))**2
  print(f" m={mm*1e3:.5f} meV: range {lam*1e6:.5f} um, line {nu/1e12:.5f} THz, kinetic width {kin/1e6:.3f} MHz, slab pressure at 20 um {P:.3e} Pa")
print(f" 5-sigma factor 5/(alpha sqrt(I)) with I=7.294: {5/((1/3)*sqrt(7.294)):.3f}; with I=2.625e-6: {5/((1/3)*sqrt(2.625e-6)):.0f}")
rl=2.52e-11
print(f" dark-energy scale rho_L^(1/4)={rl**.25*1e3:.3f} meV; m/rho_L^(1/4)={5.43157e-3/rl**.25:.3f}; dark-energy length {hbarc/rl**.25*1e6:.1f} um")
print("== C. Joint test measures the scalar's own limiting speed ==")
import sympy as S
r,mS,cf,Q=S.symbols('r m c_f Q',positive=True)
phi=Q*S.exp(-mS*r/cf)/r   # static solution of (c_f^2 lap - m^2) phi = 0, omega^2 = m^2 + c_f^2 k^2
print(" residual of c_f^2 lap(phi) - m^2 phi:",S.simplify(cf**2*S.diff(r*phi,r,2)/r-mS**2*phi))
print(" so range = c_f/m (hbar=1) and line frequency = m, giving h nu * range = hbar c_f")
