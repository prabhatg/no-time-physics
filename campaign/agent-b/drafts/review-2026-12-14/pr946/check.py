"""Agent B replay of LAW-0446 (#946). Own code."""
import numpy as np
from math import sqrt, pi, cos
print("== 1. mass gaps from a six-cycle of exchange channels: sqrt of graph Laplacian eigenvalues")
L6=2*np.eye(6)-np.roll(np.eye(6),1,0)-np.roll(np.eye(6),-1,0)
ev=sorted(set(np.round(np.sqrt(np.clip(np.linalg.eigvalsh(L6),0,None)),10)))
print("   distinct gaps", ev, "-> 1 : sqrt3 : 2 (A: 1, 1.7320508076, 2)")
w1,w2=(1+sqrt(2))/2,(2-sqrt(2))/4
lam=[2*w1*(1-cos(2*pi*k/8))+2*w2*(1-cos(4*pi*k/8)) for k in range(8)]
g=sorted(set(np.round(np.sqrt(lam),10)))
print("   A's eight-cycle rival (weights (1+sqrt2)/2, (2-sqrt2)/4): gaps", g, "(A: 1, 1.732, 2.101003)")
print("== 2. one-graviton exchange B = 2 T.T' - T T' (trace coefficient 1/2, the massless Fierz-Pauli form)")
eta=np.diag([-1,1,1,1.0])
def T(u): u=np.array(u,float); return np.outer(u,u)
def B(Ta,Tb):
    up=lambda X: eta@X@eta
    return 2*np.sum(Ta*up(Tb))-np.trace(eta@Ta)*np.trace(eta@Tb)
rest=T([1,0,0,0])
for c,lab in ((1,"light along x"),(0,"light along y"),(-1,"light along -x")):
    k=[1,0,0,0]; kk=[1,c,sqrt(1-c*c),0]; print("   rest mass vs %-20s B = %.3f"%(lab,B(rest,T(kk))))
print("   light couples with twice the mass-mass strength (B=2 vs 1 at rest): GR light bending")
print("   rest-rest B = %.1f"%B(rest,rest))
print("== 3. annual Yb+ E3/E2 ratio with d = dln(alpha)/du = 2")
GM=1.32712440018e20; a=1.495978707e11; e=0.0167086; c=299792458.0
amp=e*GM/(a*c*c)
dbeta=2*((-5.95+2)-(1+2))
print("   solar potential cosine amplitude e GM/(a c^2) = %.4e; beta(E3)-beta(E2) = %.2f; predicted %.4e (A: 2.2935e-9) vs (-16 +- 13)e-18"%(amp,dbeta,abs(dbeta)*amp))
print("== 4. Ti-Pt fall difference ~ d x (charge difference) = %.5f (A: -0.003863)"%(2*(0.002243467064-0.004187570147)))
print("== 5. alpha_1 = -8 against LAGEOS ~2e-5: off by %.0e"%(8/2e-5))
