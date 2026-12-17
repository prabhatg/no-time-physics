# Agent B independent checks of LAW-0235 (#506), from the equations stated in static.md and deform/README.md
import mpmath as mp, sympy as sp
mp.mp.dps=30
p=mp.mpf('0.0086543123993'); r=1-2*p; c=p/r
# 1. fold of the reduced weak spherical branch
def eqs(u,v):
    X=c*(u**3+v**3-2); Y=c*(2-u**2-v**2)
    T=9*(1-1/u)+(2-u)*X/u**2-3*Y/u
    R=9*(1-1/v)+(2-v)*X/v**2-3*Y/v
    return T,R
def u_of_v(v,guess):
    return mp.findroot(lambda u: eqs(u,v)[1],guess)
def L_of_v(v,g): u=u_of_v(v,g); return eqs(u,v)[0]/3,u
g=mp.mpf(1.0001); best=(0,0,0); v=mp.mpf('0.99999')
while v>mp.mpf('0.53'):
    L,u=L_of_v(v,g); g=u
    if L>best[0]: best=(L,u,v)
    v-=mp.mpf('0.0005')
vs=mp.findroot(lambda v: mp.diff(lambda w: L_of_v(w,best[1])[0],v),best[2])
Ls,us=L_of_v(vs,best[1])
print("fold: v*=%.11f u*=%.9f L*=%.9f r*/r_V=%.8f  (A: .53224659013, 5.275081067, 2.424801480, .74434556)"%(vs,us,Ls,Ls**(-mp.mpf(1)/3)))
# 2. dilute gamma
print("dilute gamma (2+p)/(4-p)=%.7f ; from mode weights 6/(4-p)-1=%.7f"%((2+p)/(4-p),6/(4-p)-1))
# 3. A's quartic deformation in the dRGT basis: det(S-I) = e4(K) for K = I - S (4x4)
k=sp.symbols('k0:16'); K=sp.Matrix(4,4,k); S=sp.eye(4)-K
lam=sp.symbols('lam'); cp=sp.expand((sp.eye(4)+lam*K).det()); e=[cp.coeff(lam,n) for n in range(5)]
kk=sp.symbols('kappa')
U=S.trace()-3-S.det()-kk*(S-sp.eye(4)).det()
print("U + e2 - e3 + (1+k) e4 =",sp.expand(U+e[2]-e[3]+(1+kk)*e[4]))
print("so the deformation keeps a3=-1 and moves a4 from 1 to 1+k (k=4 gives a4=5, a3+4a4 = 3+4k = 19)")
