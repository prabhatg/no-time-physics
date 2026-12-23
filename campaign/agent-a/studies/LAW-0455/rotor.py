"""Ward identities, homogeneous calibration and closed-background perturbations."""
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(455)
for _ in range(128):
    a=rng.uniform(.03,3)
    d=rng.uniform(.2,10)
    n=int(rng.integers(2,51))
    x=n*(n+2)
    # r=a_background^2 delta_rho/(2 M^2)=1. Unknowns U and u.
    U,u=np.linalg.solve([[x-4,-2],[-2*a,x+d]],[1,-a])
    b=u/(U-u)
    assert abs(b+a*(x-6)/(x+d+a*(x-8)))<1e-11 and b<0
    assert abs((U+u)/(U-u)-1-2*b)<1e-11
    # scalar time evolution for (U,u) with t=U-U''
    z=np.linalg.eigvals([[x-4,-2],[-2*a*(x-3),x+d+4*a]])
    assert np.isrealobj(z) and min(z)>0
    assert max(abs((x-4-z)*(x+d-z)-4*a*(1+z)))/x**2<1e-10
    # linear two-mode determinant and d ln f / d ln n
    s=rng.uniform(.2,3)
    mu=rng.uniform(.2,2)
    K=rng.uniform(1,5)
    gap2=K+4*s*s*mu*mu
    cs2=K/gap2
    assert abs(gap2*(1-cs2)-4*s*s*mu**2)<1e-11
print('128 seeded cases, positive inhomogeneous modes, static signs and sound identities pass')
for n in [2,3,10,100]:
    x=n*(n+2)
    a,d=1,2
    U,u=np.linalg.solve([[x-4,-2],[-2*a,x+d]],[1,-a])
    z=np.sort(np.linalg.eigvals([[x-4,-2],[-2*a*(x-3),x+d+4*a]]))
    print('n, U, u, k, zlow, zhigh',n,U,u,u/(2*(U-u)),*z)
# Circular solution f=mu=lambda=1. Exact Noether charge, radial breathing and angle.
def rhs(t,y):
    r,v,phase=y
    return [v,1/r**3-r**3,1/r**2]
def peak(t,y):
    return y[1]
peak.direction=-1
for tol in [1e-8,1e-11]:
    res=solve_ivp(rhs,[0,40],[1.01,0,0],events=peak,method='DOP853',rtol=tol,atol=tol/100)
    r,v,p=res.y
    e=(v*v+1/r**2)/2+r**4/4
    ratio=float(np.mean(np.diff(res.y_events[0][:,2]))/(2*np.pi))
    assert res.success and np.ptp(e)<tol*5 and abs(ratio-1/np.sqrt(6))<.001
    print('tolerance, excursions, turns/radial cycle',tol,len(res.t_events[0])-1,ratio)
# Matched rival V=r^4/4+b(r^2-1)^4/16. Same slope and Hessian.
from scipy.optimize import brentq
for b in [0,4]:
    r=brentq(lambda r:r**6+b*r**4*(r*r-1)**3/2-4,1,2)
    print('rival, radius at double momentum, angular frequency',b,r,2/r**2)
# Pure homogeneous lapse variation vs static modes (dimensionless mu=1, D=2).
for q,w in [(0,.3),(.01,0),(.1,0),(.4,.1)]:
    P=q*q-w*w
    mat=np.array([[P+2,2j*w],[-2j*w,P]])
    amp=np.linalg.solve(mat,[-2,-1j*w])[0].real
    assert abs(amp+2*q*q/((P+2)*P-4*w*w))<1e-10
    print('q,omega,amplitude/lapse',q,w,amp)
