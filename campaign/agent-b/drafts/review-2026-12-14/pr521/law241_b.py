# Agent B independent checks of LAW-0241 (PR #521)
import numpy as np
from math import comb, pi, cos, sin, sqrt, log
from scipy.integrate import quad
from scipy.optimize import brentq
print("== A. Reused reference: sine token, N=256, delta=pi/3 ==")
d=pi/3; c=cos(d/2); s=sin(d/2); N=256
q=s/(c+s); b=2*q*(1-q); pstar=(1+2*c*s)/2
W=np.array([comb(N,j)*q**j*(1-q)**(N-j) for j in range(N+1)])
def Cj(r,j): return float(np.dot(r[:len(r)-j],r[j:])) if j<len(r) else 0.0
for L in (4,16,64):
    r=np.array([sqrt(2/(L+1))*sin((j+1)*pi/(L+1)) for j in range(L)])
    V=cos(pi/(L+1)); p=(1+2*c*s*V)/2
    T=np.array([[sum(W[k]*W[k+i-j] for k in range(N+1) if 0<=k+i-j<=N) for j in range(L)] for i in range(L)])
    ratio=r@T@r; best=np.linalg.eigvalsh(T).max()
    var=N*p*(1-p)+N*(N-1)*(c*s)**2*((1+Cj(r,2))/2-V**2); vr=var/(N*p*(1-p))
    PB=[comb(N,B)*(s*s)**B*(c*c)**(N-B) for B in range(N+1)]
    fid=sum(PB[B]*Cj(r,B)**2 for B in range(N+1))
    print(f"L={L}: p={p:.6f} all/ideal={ratio:.5f} best={best:.5f} var/indep={vr:.4f} fidelity={fid:.3e} Pall={ratio*pstar**N:.4e}")
    lo=1-N*b*(1-V); hi=min(1,L*sqrt(pi)/(2*sqrt(2*b*N)))
    print(f"   bounds {lo:.4f} <= {ratio:.4f} <= {hi:.4f}")
print("== B. Return bound saturation: leading coefficient ==")
import sympy as S
lam,w,cc,ss=S.symbols('lam w c s',positive=True)
eps=lam**2*cc**2*ss**2*w*(1-w); acc=2*cc*ss*lam*(1-w)
print("2 sqrt((1-w)eps/w) - |2p-1| =",S.simplify(2*S.sqrt((1-w)*eps/w)-acc))
print("== C. Diamond count vs radar by direct integration (not A's identity) ==")
def run(x,eps,odd=0.0):
    f=lambda e: eps*np.cos(e)+odd*eps*e
    a=lambda e: 1+f(e)
    t=lambda e: quad(a,0,e,epsabs=1e-14,epsrel=1e-13)[0]
    ep=brentq(lambda e: t(e)-x,0,3*x); em=brentq(lambda e: t(e)+x,-3*x,0)
    rr=lambda e: min(e-em,ep-e)
    Vol=quad(lambda e: a(e)**4*4*pi/3*rr(e)**3,em,ep,points=[(em+ep)/2],epsabs=1e-16,epsrel=1e-13)[0]
    n=Vol/(2*pi/3*x**4)-1
    # radar: emit eta_e, reflect eta_m, receive eta_r; centered t(e_r)=-t(e_e)
    def radar(sup):
        def g(ee):
            def h(em_):  # reflection at em_, mirror coord X(em_)
                X=x*(1-f(em_)) if sup else x
                return em_-ee-X
            emr=brentq(h,ee,ee+3*x); X=x*(1-f(emr)) if sup else x
            er=emr+X; return t(er)+t(ee), er
        ee=brentq(lambda ee: g(ee)[0],-3*x,0); er=g(ee)[1]
        return (t(er)-t(ee))/2/x-1
    return n,radar(False),radar(True)
e=1e-5
print(" x   count/eps   free/eps   supported/eps   ratio(sup/count)")
for x in (.5,1,1.5,2,.05):
    p=run(x,e); m=run(x,-e)
    sl=[(p[i]-m[i])/(2*e) for i in range(3)]
    print(f"{x:4} {sl[0]:.6f} {sl[1]:.6f} {sl[2]:.6f} {sl[2]/sl[0]:.6f}")
p=run(1,e,odd=1); m=run(1,-e,odd=1)
print(" with odd term at x=1:",[round((p[i]-m[i])/(2*e),6) for i in range(3)])
print("== D. Li holographic dark energy at c=1 ==")
for Om in (.69991,.73215):
    print(f" Omega={Om}: w0={-1/3-2*sqrt(Om)/3:.4f}  R/rho_crit=(2pi/ln2)Omega={2*pi/log(2)*Om:.5f}")
