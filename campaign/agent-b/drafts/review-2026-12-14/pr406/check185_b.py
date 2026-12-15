# Agent B independent checks of LAW-0185 (written without A's scripts)
import numpy as np, math
from scipy.optimize import brentq
from scipy.integrate import quad
print("1. Positive quadratic response under opposite boosts")
rng=np.random.default_rng(3); worst=9
for _ in range(20000):
    L=rng.normal(size=(6,6)); Q=L@L.T          # random positive form on (E,B)
    E=np.array([1.,0,0]); v=.6; g=1/math.sqrt(1-v*v)   # cosh eta = 5/4
    def boosted(s):  # boost along y with velocity s*v: E'=g E, B'_z = -g s v E_x
        return np.r_[g*E, np.array([0,0,-g*s*v])]
    m=.5*(boosted(1)@Q@boosted(1)+boosted(-1)@Q@boosted(-1))/(np.r_[E,0,0,0]@Q@np.r_[E,0,0,0])
    worst=min(worst,m)
print(f"   min ratio over 20000 random positive forms {worst:.4f}; bound 25/16 = {25/16:.4f}; Maxwell E^2-B^2 gives {g*g*(1-v*v):.4f}")
print("\n2. Improved Euclidean scalar dispersion at spatial norm .4")
def speed(kind,dirn,norm=.4):
    d=np.array(dirn,float); p=norm*d/np.linalg.norm(d); xs=4*np.sin(p/2)**2
    def sym(x0):
        x=np.r_[x0,xs]
        return np.sum(x) if kind=="nn" else 6*(1-np.prod(1-x/6))
    x0=brentq(sym,-4,0)                 # x0 = -4 sinh^2(E/2)
    E=2*math.asinh(math.sqrt(-x0)/2); return E/norm-1
for dvec in [(1,0,0),(1,1,0),(1,1,1),(1,2,3)]:
    print(f"   {dvec}: nearest {speed('nn',dvec):+.6f}  new scalar {speed('new',dvec):+.8f}")
print("\n3. Polarization matching in the complementary-axis family")
import sympy as sp
u,b=sp.symbols('u b',positive=True)
lm=2*u/(1-u/4); lz=2*u*(1-u/12)/(1-u/3+3*b*u**2)
print("   lambda_- = lambda_z  <=>  b =",sp.solve(sp.Eq(lm,lz),b))
print("\n4. OPAL interval, one-loop leptonic Delta alpha (units 1e-5)")
al=1/137.035999
for name,m in [("e",.000511),("mu",.10566),("tau",1.777)]:
    f=lambda x: x*(1-x)*math.log((m*m+6.07*x*(1-x))/(m*m+1.81*x*(1-x)))
    print(f"   {name}: {2*al/math.pi*quad(f,0,1,limit=200)[0]*1e5:.2f}")
eps=.23758
for fr,lab in [(1,"full weight"),(202/460,"lepton share")]:
    z=3*eps/fr; print(f"   r bound at {lab}: {1+(z+math.sqrt(z*z+4*z))/2:.3f}")
