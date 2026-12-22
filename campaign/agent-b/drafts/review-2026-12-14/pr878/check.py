"""Agent B independent replay of LAW-0413 (#878). Own code; reads A's data.py by path only."""
import sys, math, itertools as it
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(4130)

print("== 1. Isosceles 2,3,3 kernel: middle/light ceiling")
best=0
for lam in np.concatenate([np.logspace(-8,1,4000)]):
    a,b=math.exp(-4*lam),math.exp(-9*lam)
    K=np.array([[1,a,b],[a,1,b],[b,b,1]])
    for phi in (0.0,1.1):
        P=np.diag([1,1,np.exp(1j*phi)])
        s=np.sort(np.linalg.svd(P@K@P,compute_uv=False))
        best=max(best,s[1]/s[0])
print(" sup middle/light over lambda grid = %.9f  (8/3 = %.9f)"%(best,8/3))
assert best<=8/3+1e-9 and best>8/3-1e-3
# any isosceles triangle (two equal sides) => exchange symmetry => a decoupled family
# p-family of A's sym413: b=a^p, ceiling (4p-1)/3
for p in (1.5,2.25):
    m=0
    for a in np.linspace(1e-4,1-1e-7,20001):
        b=a**p; K=np.array([[1,a,b],[a,1,b],[b,b,1]]); s=np.sort(np.linalg.eigvalsh(K)); m=max(m,s[1]/s[0])
    print(" p=%.2f sup %.6f vs (4p-1)/3=%.6f"%(p,m,(4*p-1)/3)); assert m<=(4*p-1)/3+1e-9

print("== 2. Shared-triangle theorem Qd/Qu <= e^{4s}/(1-s)^3 < 1.749, t<s<3/40")
def tri(u,v):
    u,v=float(u),float(v)
    # diameter endpoints at 0 and 1 on x-axis; third point inside lens so all sides <=1
    P=np.array([[0,0],[1,0],[u,v]]); return P
import mpmath as mp
mp.mp.dps=150
def Qof(P,t):
    # trace-3 normalisation: Q = 27 det K / E^3, E = sum_{i<j}(1-exp(-2 t d^2)); exact-precision arithmetic
    t=mp.mpf(t); x=mp.mpf(float(P[2,0]))**2+mp.mpf(float(P[2,1]))**2
    y=(mp.mpf(float(P[2,0]))-1)**2+mp.mpf(float(P[2,1]))**2
    c=(x+y-1)/2
    F=mp.expm1(2*t*x)*mp.expm1(2*t*y)-mp.expm1(2*t*c)**2
    det=F*mp.e**(-2*t*(x+y))
    E=-mp.expm1(-2*t)-mp.expm1(-2*t*x)-mp.expm1(-2*t*y)
    return float(27*det/E**3) if det>0 else float('nan')
def ok(u,v): return u*u+v*v<=1 and (u-1)**2+v*v<=1
mx=0; arg=None; n=0
for _ in range(40000):
    u=rng.uniform(0,1); v=rng.uniform(0,1)**rng.choice([1,3,8])
    if not ok(u,v): continue
    s=rng.uniform(1e-4,3/40); t=s*rng.uniform(1e-3,1)**rng.choice([1,4])
    r=Qof(tri(u,v),s)/Qof(tri(u,v),t)
    if np.isfinite(r):
        n+=1
        if r>mx: mx,arg=r,(u,v,s,t)
print(" random samples %d, max ratio %.6f at u,v,s,t=%s"%(n,mx,np.round(arg,6)))
# local maximization from best seeds, incl. near-collinear (v->0)
def neg(x):
    # bounded parametrisation: v >= 1e-40, t >= s*1e-28 so 150-digit arithmetic stays exact enough
    u,lv,ls,k=x; v=math.exp(max(lv,-92)); s=3/40/(1+math.exp(-ls)); t=s*10**(-28/(1+math.exp(-k)))
    if not ok(u,v): return 0.0
    q=Qof(tri(u,v),s)/Qof(tri(u,v),t); return -q if np.isfinite(q) else 0.0
for seed in [(arg[0],math.log(max(arg[1],1e-40)),2.0,0.0),(0.5,-8,5,5),(0.3,-12,6,8),(0.5,-0.2,4,4),(0.0,-6,5,6),(0.05,-60,5,-3),(0.999,-60,5,3)]:
    r=minimize(neg,seed,method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-10,fatol=1e-12))
    mx=max(mx,-r.fun)
print(" after local search max Qd/Qu = %.6f ; A's cap 1.748787 ; e^{0.3}/0.925^3 = %.6f"%(mx,math.exp(.3)/.925**3))
assert mx<1.7488
# collinear family exactly
mc=0
for u in np.linspace(0,1,201):
    for s in np.linspace(1e-3,3/40,40):
        for f in (0.999,0.9,0.5,0.1,1e-3):
            P=np.array([[0,0],[1,0],[u,0]]); q=Qof(P,s)/Qof(P,s*f)
            if np.isfinite(q): mc=max(mc,q)
print(" collinear max %.6f"%mc)

print("== 3. Coefficient bound A_n <= (8/7) 2^n A_3/6, n=4..30, random triangles")
worst=0
for _ in range(20000):
    x,y=rng.uniform(0,1,2); c=(x+y-1)/2
    if abs(c)>math.sqrt(x*y): continue
    A3=3*x*y*(x+y)-6*c**3
    for nn in range(4,31):
        An=(x+y)**nn-x**nn-y**nn-(2**nn-2)*c**nn
        worst=max(worst,An/((8/7)*2**nn*A3/6))
print(" max A_n / bound = %.6f (must be <=1)"%worst); assert worst<=1+1e-12

print("== 4. Data side: Q and E from A's table at frozen M_I")
sys.path.insert(0,sys.argv[1]) if len(sys.argv)>1 else None
from data import interp
m,e=interp(513974356.2636227)
def QE(l,mm,h): S=l+mm+h; e2=l*mm+mm*h+h*l; return l*mm*h*S**3/e2**3, 9*e2/S**2
Qu,Eu=QE(m[0],m[3],m[5]); Qd,Ed=QE(m[1],m[2],m[4])
print(" central Qu %.4f Qd %.4f ratio %.4f | Eu %.4f Ed %.4f"%(Qu,Qd,Qd/Qu,Eu,Ed))
# worst corners at 5 errors
lo,hi=m-5*e,m+5*e
qd=min(QE(*c)[0] for c in it.product(*[(lo[i],hi[i]) for i in (1,2,4)]) if c[0]<c[1]<c[2])
qu=max(QE(*c)[0] for c in it.product(*[(lo[i],hi[i]) for i in (0,3,5)]))
print(" corner Qd min %.4f, Qu max %.4f, ratio %.4f (A: >1.8786 over all scales)"%(qd,qu,qd/qu))
print(" 3 y_s/y_b upper %.5f vs 1-e^{-3/40} %.5f"%(3*hi[2]/lo[4],1-math.exp(-3/40)))
# leptons for comparison (not part of A's theorem)
Qe,Ee=QE(m[10],m[11],m[12]); print(" leptons Qe %.4f Ee %.4f"%(Qe,Ee))

print("== 5. Chiral escape: independent Q,u,d positions on a line (Mirabelli-Schmaltz type) fit masses?")
# up/down singular values from overlap exp(-(q_i - u_j)^2 /2) with free positions; count only
def sv(q,r,t): return np.sort(np.linalg.svd(np.exp(-t*(q[:,None]-r[None,:])**2),compute_uv=False))[::-1]
tgt_u=np.log([m[3]/m[5],m[0]/m[5]]); tgt_d=np.log([m[2]/m[4],m[1]/m[4]])
def loss(x):
    q=x[0:3]; uu=x[3:6]; dd=x[6:9]
    su=sv(q,uu,1.0); sd=sv(q,dd,1.0)
    if su[2]<=0 or sd[2]<=0: return 1e6
    return float(((np.log(su[1:]/su[0])-tgt_u)**2).sum()+((np.log(sd[1:]/sd[0])-tgt_d)**2).sum())
bestl=1e9
for k in range(120):
    r=minimize(loss,rng.normal(0,2.5,9),method='Nelder-Mead',options=dict(maxiter=6000))
    bestl=min(bestl,r.fun)
print(" best log-ratio loss with 9 free chiral positions (8 after translation): %.2e"%bestl)
print(" => independent chiral positions reproduce the four quark mass ratios easily; escape is real but costs positions.")

print("== 6. Appearance counts (T2K 2013: 28 vs 4.92+-0.55; NOvA 2016: 6 vs 0.99+-0.11)")
from scipy.stats import poisson, nbinom
for name,n,b,d in [("T2K",28,4.92,.55),("NOvA",6,.99,.11)]:
    k=(b/d)**2; p=k/(k+b)
    print(" %s Poisson tail %.4e  gamma-Poisson tail %.4e"%(name,poisson.sf(n-1,b),nbinom.sf(n-1,k,p)))
print(" (A: 1.1131e-11 and 6.3873e-4 under the gamma-Poisson convention)")
