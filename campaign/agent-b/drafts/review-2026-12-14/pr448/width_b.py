"""Agent B, LAW-0206 review. Independent check of A's lower bound on the shallow width, Gamma/(2-m) > 1.03696 %, and a numerical
search for the TRUE minimum over positive spectra (how much margin the clipped-product bound gives away).
A's width (width.md):  Gamma = [e^2/(2 pi^2)]^2 Int Int 1_open C(t,u)^2 lam^{3/2} dnu(t) dnu(u) / (64 pi m^3 d),
  C(t,u) = Int_triangle dx dy / [1 - (1-x-y)(t x + u y) - n x y],  n = m^2,  m = 1.99,  lam = Kallen(n,t,u),
  constraints: t >= 1/4, W = Int dnu <= 17/16, D(0) = Int dnu/t >= .99*65/16, d = inverse projected residue (A's enclosure).
NUMERICAL (Gauss-Legendre on the triangle, SciPy SLSQP for the minimum); the bound itself is reproduced in floating point only."""
import numpy as np, mpmath as mp
from scipy.optimize import minimize
m=1.99; n=m*m; e2=16*np.pi**2/316.018149876; gap=2-m
xs,ws=np.polynomial.legendre.leggauss(80)
# triangle x=v s, y=v(1-s), Jacobian v
V=(xs+1)/2; S=(xs+1)/2; Wv=ws/2; Ws=ws/2
VV,SS=np.meshgrid(V,S,indexing='ij'); WW=np.outer(Wv,Ws)*VV
X=VV*SS; Y=VV*(1-SS)
def C(t,u): return np.sum(WW/(1-(1-X-Y)*(t*X+u*Y)-n*X*Y))
def lam(t,u): return n*n-2*n*(t+u)+(t-u)**2
def K(t,u):
    if np.sqrt(t)+np.sqrt(u)>=m: return 0.0
    return C(t,u)**2*lam(t,u)**1.5
pref=(e2/(2*np.pi**2))**2/(64*np.pi*m**3)
dres={6:.206885238,10:.204502775,14:.204708255,0:.204683811}   # A's upper enclosures of d (pair/resolution.log, tag 199)
mpC=mp.quad(lambda v: mp.quad(lambda s: v/(1-(1-v)*v/4-n*v*v*s*(1-s)),[0,1]),[0,1])
print("C(1/4,1/4): GL = %.12f  mpmath = %s  (A: >= 1.17387740663, quadratic antiderivative 1.1739015591)"%(C(.25,.25),mp.nstr(mpC,13)))
J=(4*.99*65/16-5*17/16)/11
print("J floor = %.6f (A: 431/440 = %.6f)"%(J,431/440))
for k,d in dres.items():
    lb=pref*C(.25,.25)**2*(n*(n-1))**1.5*J*J/d/gap
    print("  nodes %2s: bound Gamma/gap >= %.5f%%"%(k,100*lb))
# the actual two-mode model (weights 1 at t=1/4, 1/16 at t=1)
two=K(.25,.25)+2*(1/16)*K(.25,1)+(1/16)**2*K(1,1)
print("two-mode model width/gap at d(10 nodes): %.4f%%  (A scan table mu=.5: 1.164%%)"%(100*pref*two/dres[10]/gap))
# true minimum over positive spectra on a grid (points beyond (m-.5)^2 never radiate; add them as a free D source)
ts=np.concatenate([np.linspace(.25,.8,23),np.linspace(.85,2.2,10),[2.2201]])
N=len(ts); Kmat=np.array([[K(a,b) for b in ts] for a in ts])
Dt=1/ts; Wmax=17/16; Dmin=.99*65/16
from scipy.optimize import LinearConstraint, Bounds
lc=LinearConstraint(np.vstack([np.ones(N),Dt]),[-np.inf,Dmin],[Wmax,np.inf])
best=None
for start in range(8):
    x0=np.zeros(N); x0[0]=Dmin*ts[0]+1e-3
    if start: x0=0.5*x0+0.5*np.random.default_rng(start).dirichlet(np.ones(N))*(Wmax-x0.sum()/2)
    res=minimize(lambda w: w@Kmat@w, x0, jac=lambda w: 2*Kmat@w, hess=lambda w: 2*Kmat, bounds=Bounds(0,np.inf),
                 constraints=[lc], method='trust-constr',options={'maxiter':5000,'gtol':1e-12,'xtol':1e-14})
    ok=res.x.min()>-1e-9 and res.x.sum()<=Wmax+1e-9 and res.x@Dt>=Dmin-1e-9
    if ok and (best is None or res.fun<best.fun): best=res
    print("  start %d: value %.6e feasible %s"%(start,res.fun,ok))
w=best.x
print("grid minimum of the positive double integral (trust-constr, %d points):"%N)
for k,d in dres.items(): print("  nodes %2s: min Gamma/gap = %.4f%%"%(k,100*pref*best.fun/d/gap))
print("  minimiser support:",[(round(t,4),round(x,4)) for t,x in zip(ts,w) if x>1e-4], " W=%.5f D=%.5f"%(w.sum(),w@Dt))
# same minimum without the t>=1/4 floor: A's rival (81/2128 at t=.01, rest at t=4)
z=81/2128; print("rival t=.01: width/gap upper ~ %.6f%% (A: < .003101%%)"%(100*pref*z*z*K(.01,.01)/dres[6]/gap))
