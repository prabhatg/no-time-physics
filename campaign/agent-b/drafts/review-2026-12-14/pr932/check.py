"""Agent B replay of LAW-0439 (#932). Own code."""
import sympy as sp, numpy as np
from math import pi, sqrt
from scipy.integrate import quad
from scipy.special import ive
print("== 1. energy law W = C(N q^2/4 - q)")
N,q,C,N0,N1=sp.symbols('N q C N0 N1',positive=True)
W=C*(N*q**2/4-q); qs=sp.solve(sp.diff(W,q),q)[0]
print("   q* =",qs,"  W_min =",sp.simplify(W.subs(q,qs)))
Q=sp.simplify(W.subs({N:N1,q:2/N0})-(-C/N1))
print("   exported Q (q frozen at q*(N0), then relaxed at N1) =",sp.factor(Q))
print("== 2. unit square, four unit conductances")
L=np.array([[2,-1,0,-1],[-1,2,-1,0],[0,-1,2,-1],[-1,0,-1,2]],float); Lp=np.linalg.pinv(L)
R=lambda i,j:Lp[i,i]+Lp[j,j]-2*Lp[i,j]
print("   R side %.6f, R diag %.6f, diag/side %.6f (A: 1.33333); sqrt-resistance ratio %.6f; Euclid %.6f"%(R(0,1),R(0,2),R(0,2)/R(0,1),sqrt(R(0,2)/R(0,1)),sqrt(2)))
print("== 3. cubic-lattice Green function G(x)=int e^{-6t} I_x I_y I_z (2t) dt, own integral")
def G(x,y,z):
    T=400.0*max(x,y,z)**2+400
    br=np.concatenate([[0],np.geomspace(1e-3,T,200)])
    f=lambda t: ive(x,2*t)*ive(y,2*t)*ive(z,2*t)
    s=sum(quad(f,a,b,limit=200)[0] for a,b in zip(br[:-1],br[1:]))
    r2=x*x+y*y+z*z
    return s+quad(lambda t:(4*pi*t)**-1.5*np.exp(-r2/(4*t)),T,np.inf)[0]
print("   control: G(0,0,0) = %.6f (Watson 0.252731)"%G(0,0,0))
for n in (4,8):
    gs,gd=G(n,0,0),G(n,n,0)
    print("   spacing %d: G_side/G_diag %.6f (A: %s), 4 pi n G_side %.6f (A: %s)"%(n,gs/gd,{4:'1.444533',8:'1.420686'}[n],4*pi*n*gs,{4:'1.019830',8:'1.004108'}[n]))
print("   spacing 16 and up: my integral did not converge reliably; not confirmed")
print("== 4. pulsar ratios A (area) and V (volume) from timing.md formulas, own inputs")
Gc=6.67430e-11; c=299792458.; Ms=1.98847e30; d=86400.
def AV(m1,m2,e,P):
    M=(m1+m2)*Ms; eta=m1*m2/(m1+m2)**2; k=Gc*M
    F=1+73*e**2/24+37*e**4/96; x=(2*pi*k/P)**(2/3)/c**2
    A=5*e**2*(1+e**2/4)/(64*eta*F); V=A*x/(1-e**2)*(1+3*e**2/4)/(1+e**2/4)
    return A,V,x,eta
for name,m1,m2,e,P,y,sd,a_ in [("J0737",1.338185,1.248868,0.087777023,0.1022515592973*d,0.999963,6.3e-5,"1.00235991 / 1.0000000104"),
                               ("B1913",1.438,1.390,0.617133,0.322997*d,0.9983,1.6e-3,"1.05888281 / 1.0000002392")]:
    A,V,x,eta=AV(m1,m2,e,P)
    print("   %s: area 1+A = %.8f, volume 1+V = %.10f (A: %s); area residual %.2f SD, volume %.3f SD"%(name,1+A,1+V,a_,(1+A-y)/sd,(1+V-y)/sd))
print("== 5. the 1/eta lever: extra loss per unit mass of the light body is independent of its mass")
A,V,x,eta=AV(1e6,10,0.35,2/1e-3)
print("   EMRI 1e6+10, e .35, 1 mHz GW: x %.4f, eta %.3e, area A %.3e, volume V %.2f x GR"%(x,eta,A,V))
# S2 around Sgr A*: M 4.30e6, star ~14 Msun, e .884, P 16.05 yr
yr=3.15576e7
A,V,x,eta=AV(4.30e6,14,0.884,16.05*yr)
k=Gc*4.30e6*Ms; a=(k*(16.05*yr/(2*pi))**2)**(1/3); e=0.884
F=1+73*e**2/24+37*e**4/96
Pdot=-(192*pi/5)*eta*x**2.5*F/(1-e**2)**3.5
for tag,amp in (("area",A),("volume",V)):
    dP=amp*Pdot; de=(1-e**2)/(3*e)*dP/(16.05*yr)
    print("   S2: %s amplitude %.3e x GR; extra dP/dt %.3e; extra de/dt %.3e per yr; over 30 yr de %.2e"%(tag,amp,dP,de*yr,de*yr*30))
