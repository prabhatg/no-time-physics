"""Agent B, LAW-0207 review. Adversarial test of A's certified bracket for the minimum leading width over positive spectra,
1.07739086249% <= inf Gamma/gap <= 1.07739536526% (six radial nodes, old coupling). Reuses Agent B's LAW-0206 kernel (width_b.py):
two- and three-point spectra with the same D(0) = .99*65/16 and W = 17/16 constraints, mpmath-quality triangle via 120-point
Gauss-Legendre. If any witness fell below A's lower end, the certificate would be wrong. NUMERICAL."""
import numpy as np
from scipy.optimize import minimize_scalar, minimize
src=open('width_b.py').read().split('# true minimum over positive spectra')[0]
src=src.replace('leggauss(80)','leggauss(120)').replace('print(','(lambda *a,**k: None)(')
exec(src)
d6=.206885238; Wm=17/16; Dm=.99*65/16
rate=lambda val: 100*pref*val/d6/gap
def two(u):
    w1=(Dm-Wm/u)/(4-1/u); w2=Wm-w1
    return w1*w1*K(.25,.25)+2*w1*w2*K(.25,u)+w2*w2*K(u,u)
print("A's witnesses (six nodes, d upper enclosure .206885238):")
for u in (2.2201,2.22,2.2151,1.0): print("  u = %-7s width/gap = %.10f%%"%(u,rate(two(u))))
r=minimize_scalar(lambda u: two(u),bounds=(2.0,2.2201),method='bounded',options={'xatol':1e-9})
print("best two-point second mass u* = %.6f  width/gap = %.10f%%"%(r.x,rate(r.fun)))
# three-point: weight at 1/4, at 1/4+s (s>0) and at u; D and W saturated; free (s,u,share)
def three(p):
    s,u,f=p
    if s<0 or u<1.5 or u>2.6 or not (0<=f<=1): return 1e9
    t2=.25+s
    # weights: total light L = w1+w2 with w2 = f*L; solve D and W saturated for L and heavy h
    inv=(1-f)*4+f/t2
    L=(Dm-Wm/u)/(inv-1/u); h=Wm-L
    if L<0 or h<0: return 1e9
    w=[(.25,(1-f)*L),(t2,f*L),(u,h)]
    return sum(a*b*K(x,y) for x,a in w for y,b in w)
best=None
for s0 in (.001,.01,.05):
    for f0 in (.05,.2):
        res=minimize(three,[s0,2.2151,f0],method='Nelder-Mead',options={'xatol':1e-8,'fatol':1e-16,'maxiter':4000})
        if best is None or res.fun<best.fun: best=res
print("best three-point (t=1/4, 1/4+s, u): s=%.5f u=%.5f light share at 1/4+s=%.4f  width/gap = %.10f%%"%(best.x[0],best.x[1],best.x[2],rate(best.fun)))
print("A's certified lower end: 1.07739086249%")
