# Agent B independent checks of LAW-0242 (PR #523)
import numpy as np
from math import pi, sqrt, exp, ceil, sin
rng=np.random.default_rng(7)
print("== A. Monopole sum rules on random free chains (translation removed) ==")
for t in range(4):
    n=12; w=rng.uniform(.5,3,n); k=rng.uniform(.5,4,n-1)
    K=np.zeros((n,n))
    for i in range(n-1):
        K[i,i]+=k[i];K[i+1,i+1]+=k[i];K[i,i+1]-=k[i];K[i+1,i]-=k[i]
    X=np.cumsum(rng.uniform(.5,1.5,n)); X-=np.dot(w,X)/w.sum()
    Wh=np.diag(1/np.sqrt(w)); ev,V=np.linalg.eigh(Wh@K@Wh); U=Wh@V
    x=U.T@np.diag(w)@X; keep=ev>1e-9
    print(f" chain {t}: sum b={np.sum(ev[keep]*x[keep]**2):.12f} B={X@K@X:.12f} | sum b/Om^2={np.sum(x[keep]**2):.12f} I={X@np.diag(w)@X:.12f}")
j=np.arange(1,200001,2)
print(f" uniform rod: sum 8/(pi j)^2={np.sum(8/(pi*j)**2):.6f}, sum 96/(pi j)^4={np.sum(96/(pi*j)**4):.9f}, first-line share={8/pi**2:.6f}")
print("== B. Halo absorption ceiling ==")
M=2.435e27; m=.02; kg=5.60959e35; cs=5000/299792458; yr=3.15576e7; hb=6.582119569e-16
rho=.4e9*(1.97327e-5)**3; n=rho/m; v=1e-3; W=m*v*v/2; B=kg*cs**2
flat=pi*B*(n/W)/(12*M*M)/hb*yr
gmax=sqrt(1/(2*pi))*exp(-.5)
print(f" flat band {flat:.7f}/kg/yr (A .0050761); Gaussian {flat*gmax:.7f} (A .0012283); first rod line {flat*8/pi**2:.7f} (A .0041145)")
eps=sqrt(rho/(3*M*M*m*m)); t=2*pi/(m*v*v); S=eps**2*t**2*m*B/8
print(f" coherent exposure S={S:.3e}, phase Fisher 4S={4*S:.3e} (A 6.65e-17); kg for one unit {1/(4*S):.2e}")
print(f" rod length pi c_s/m = {pi*cs/m*1.97327e-7*1e9:.3f} nm (A .517)")
print("== C. A's counterexample to my exhaustion argument ==")
lam=4.76474e12; d=2.07836e-29; N=ceil(16/d**2); s2=sin(d/2)**2
V=1-1/(2*lam); a=1/(N*sin(d)**2*V**2)+(1/V**2-1)
print(f" N={N:.3e}, mean shift={N*s2:.4f}, majority error<= {a/(1+a):.4f}, return loss<= {(N*s2+(N*s2)**2)/lam:.3e}")
print("== D. Same-spectrum rivals: admissible interval at q=.25 ==")
Om=np.array([1,2.]); q=.25; F=1/(Om**2-q); p=np.array([.2,.8]); Bv,J=5,.2125
mu=p@F; half=sqrt((Bv*J-1)*(p@(F-mu)**2))
print(f" p=(.2,.8): [{mu-half:.6f}, {mu+half:.6f}] (A [.373333,.586667])")
print("== E. Elastic correction in real materials ==")
for name,vs in (("benchmark 5000 m/s",5000),("silicon 8433 m/s",8433),("diamond 18000 m/s",18000)):
    c=vs/299792458; print(f" {name}: ratio = -5/16 (1+2/c_s^2) = {-5/16*(1+2/c**2):.3e}")
print("== F. Scales for experiments ==")
lamb=1.97327e-7/m
print(f" Yukawa range hbar c/m = {lamb*1e6:.3f} um, strength 1/3; line energy {m*1e3:.1f} meV = {m/4.135667696e-15/1e12:.3f} THz, fractional width ~v^2/2={v*v/2:.0e}")
rl=2.52e-11
print(f" dark-energy length (hbar c)/rho_L^(1/4) = {1.97327e-7/rl**.25*1e6:.1f} um; m/rho_L^(1/4) = {m/rl**.25:.2f}")
