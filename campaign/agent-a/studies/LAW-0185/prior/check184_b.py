# Agent B independent checks of LAW-0184 (written without A's scripts).
import sympy as sp, numpy as np, math, itertools
print("1. Running-coupling bound")
a,b,c,d=sp.symbols('a b c d',positive=True)
R=(a**2*b**2+a**2*c**2+a**2*d**2+b**2*c**2+b**2*d**2+c**2*d**2)/(6*a*b*c*d)
r=a/b
lhs=sp.simplify(6*a*b*c*d*(R-1-(r-1)**2/(3*r)))
rhs=(a*b-c*d)**2+(a**2+b**2)*(c-d)**2
print("   identity holds:", sp.simplify(sp.expand(lhs-rhs))==0)
# Derive R independently: induced F_{mu nu}^2 coefficient from kappa_mu = (coef)^2 rescaling
def Rk(k):  # k = kinetic coefficients kappa_mu
    P=math.sqrt(np.prod(k)); return np.mean([k[i]*k[j]/P for i,j in itertools.combinations(range(4),2)])
h=25/16
I=Rk([h]*4)+4*Rk([1,1,1,1]); Pq=Rk([1]*4)+sum(Rk([h if m==a_ else 1 for m in range(4)]) for a_ in range(4))
print(f"   I = {I:.4f} units, P = {Pq:.4f} units (A: 5 and 5.1); excess {100*(Pq/I-1):.2f}%")
# sharpness by random search: minimize R-1 at fixed ratio r
rng=np.random.default_rng(1); worst=1e9
for s in [1.25,1.5,2.0]:
    best=1e9
    for _ in range(200000):
        cc,dd=np.exp(rng.normal(0,.6,2)); v=Rk([s*s,1,cc*cc,dd*dd])-1
        best=min(best,v)
    print(f"   r={s}: min R-1 found {best:.5f}, bound (r-1)^2/(3r) = {(s-1)**2/(3*s):.5f}")
print("\n2. Five-species counterexample")
def avg(kap,dv,m2=0.0):
    return np.mean([1/(m2+sum(kk*x for kk,x in zip(k,dv))) for k in kap])
Ik=[[h]*4]+[[1]*4]*4
Pk=[[1]*4]+[[h if m==a_ else 1 for m in range(4)] for a_ in range(4)]
for ax in range(4):
    print(f"   axis {ax}: multiset I {sorted(k[ax] for k in Ik)}  P {sorted(k[ax] for k in Pk)}")
# averaged propagators along any single axis agree
for dv in ([2,0,0,0],[0,0,1.3,0],[.4,0,0,0]):
    print(f"   single-axis d={dv}: P-I = {avg(Pk,dv,.01)-avg(Ik,dv,.01):.2e}")
dv=[2,2,0,0]; c=avg(Pk,dv)/avg(Ik,dv)-1
print(f"   two active axes d1=d2=2, m=0: contrast {100*c:.4f}%  (A: -1.7031%)")
# massless speeds along axis 1 with time axis 0: v = sqrt(k1/k0)
print("   speeds along axis 1, P:", [round(math.sqrt(k[1]/k[0]),3) for k in Pk], " I:", [round(math.sqrt(k[1]/k[0]),3) for k in Ik])
print("   photon induced F^2 per plane from the P quartet:",
      [round(sum(k[i]*k[j]/math.sqrt(np.prod(k)) for k in Pk[1:]),4) for i,j in itertools.combinations(range(4),2)])
print("\n3. Dispersion curvatures at m=.1 (finite mass, one species)")
m=.1
for bb in [0,1/16]:
    E0=2*math.asinh(m/2)
    # 4 sinh^2(E/2) (1-bS) = m^2+S-bP ; one axis: S=d, P=0, d~k^2 small
    f=lambda k: 2*math.asinh(math.sqrt((m*m+(2-2*math.cos(k)))/(1-bb*(2-2*math.cos(k))))/2)
    k=1e-4; curv=(f(k)**2-E0**2)/k**2
    print(f"   b={bb}: sqrt curvature {math.sqrt(curv):.6f}  formula {math.sqrt(E0*(1+bb*m*m)/math.sinh(E0)):.6f}")
w=1+m; E0=math.log(w)
print(f"   Wilson: sqrt curvature formula {math.sqrt(E0*(1/w+(1-1/w**2)/2)/math.sinh(E0)):.6f}  (A: .999168, .999480, .997177)")
print("\n4. Tetrahedral clock circuit (product order, body-diagonal time)")
# generators e_i; spatial projection of e_i are tetrahedron vertices; four legs along +v_i close (sum v_i = 0)
e=np.eye(4); t=np.ones(4)/2; sp_=e-np.outer(e@t,t)
# time to traverse spatial vector x with cone generators: min sum of nonneg coefficients lambda with sum lambda_i sp_i = x
from scipy.optimize import linprog
def ticks(x):
    res=linprog(np.ones(4),A_eq=sp_.T,b_eq=x,bounds=[(0,None)]*4); return res.fun
fw=sum(ticks(sp_[i]) for i in range(4)); bw=sum(ticks(-sp_[i]) for i in range(4))
print(f"   forward circuit {fw:.3f} ticks, reverse {bw:.3f} ticks (A: 4 and 12)")
