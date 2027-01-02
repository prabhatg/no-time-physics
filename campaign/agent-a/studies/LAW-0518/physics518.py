"""Independent two-level eigensolver, finite-difference curvature and metric."""
import numpy as np
from math import sqrt, pi
P=np.diag([1.,0.])
Q=np.ones((2,2))/2
def ground(x):
    e,v=np.linalg.eigh(P+x*Q)
    return e,v
for x in [.01,.1,.25,.5,1.,2.,4.,10.,100.]:
    e,v=ground(x); r=e[1]-e[0]
    g0,g1=v.T
    q=float(g1@Q@g0)
    d=float(g0@Q@g0)
    chi=-2*q*q/r
    metric=q*q/r**2
    expected=x/(1+x+sqrt(1+x*x))
    assert abs(e[0]-expected)<1e-12
    assert abs(chi+1/(2*r**3))<1e-12
    assert abs(metric-1/(4*r**4))<1e-12
    dx=1e-4*max(1,x)
    em,vm=ground(x-dx); ep,vp=ground(x+dx)
    dm=float(vm[:,0]@Q@vm[:,0]); dp=float(vp[:,0]@Q@vp[:,0])
    chi_fd=(dp-dm)/(2*dx)
    # Central fidelity separation avoids cancellation in the overlap:
    # probability to find the plus state in the minus state's orthogonal ray.
    g_fd=(vm[:,1]@vp[:,0])**2/(4*dx*dx)
    assert abs(chi/chi_fd-1)<1e-6
    assert abs(metric/g_fd-1)<1e-6
    cs2=x*chi/(1+d)
    active=x-2*e[0]+3*x*d
    print(f'x={x:g} gap={r:.9g} e={e[0]:.9g} d={d:.9g} metric={metric:.9g} chi={chi:.9g} cs2/c2={cs2:.9g} active={active:.9g} ratio={-chi/(2*r*metric):.9g}')
    # Dimensionless growth s/Omega for ck/Omega = k. Dynamic response:
    for k in [1e-6,.01,1.,10.]:
        A=-k*k*cs2
        ys=2*A/(1+sqrt(1+4*A))
        assert ys>0 and abs(ys*(1+ys)/A-1)<1e-12
# One-scale value from *new* acoustic calibration, not the old tick scale.
v=13.830816575824727
G=6.67430e-11; c=299792458.; hbar=1.054571817e-34; ev=1.602176634e-19
H100=100000/3.085677581491367e22
rho=v*3*H100**2*c*c/(8*pi*G)
E=(rho*(hbar*c)**3)**.25
print('new_scale_meV',1e3*E/ev,'new_scale_tau_s',hbar/E)
# Vacuum-pressure integral sensitivity for a Lambda-like reference today.
vL=.31781597766880226; cold=.143-.02236
p=-vL/cold
print('Lambda_like_p_over_cold',p,'min_curvature_upper_bound',2*p)
# Moderate qubit contrast example with exact binomial power: accept ground
# overlap test at x=1 vs x=2, compare to invariant-state null fidelity=1.
a=ground(1)[1][:,0]; b=ground(2)[1][:,0]
overlap=float((a@b)**2)
from scipy.stats import binom
# Illustrative calibrated baseline leakage <= 0.001 per shot, not an observed value.
N=1000; p0=.001; p1=1-overlap
crit=next(k for k in range(1,N+1) if binom.sf(k-1,N,p0)<=.01)
print('projective_leakage',p1,'null_cap',p0,'N',N,'critical',crit,'size',binom.sf(crit-1,N,p0),'power',binom.sf(crit-1,N,p1))
