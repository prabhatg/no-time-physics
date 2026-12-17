"""Einstein gravity, independent scalar and entropy after conditional instantaneous release."""
from flow import bath, M, target
import math as m
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from functools import lru_cache

G=1500.; mass=5e-12; A=G**4; u=G**2/(m.sqrt(3)*M*mass)
a=1.88772118613e-9; b=.0174897780892; C=8.70407796426e-5
def g(z): return 1+b*z+C*z**3
def F(z):return 1-.5*(a/M)**2*(z+.5*b*z*z+.25*C*z**4)
zmin=brentq(F,1.,1.e20)
def out(*v):print(*[s if isinstance(s,str) else '%.12g'%s for s in v])
def fall(d,step):
    # N in expansion e-folds. Independent variable log(1+z), p=dz/d(H0t).
    # D/d=1+r, W=d(D/d)/d(mt), eps=m²d²/2A
    eps=(d*mass)**2/(2*A)
    def rhs(s,x):
        lp,N,r,w=x
        z=m.expm1(s);p=m.exp(lp);J=F(z); t=m.exp(s)/p
        h=m.sqrt(J*J+(a*p/M)**2/6+eps*((1-J+r)**2+w*w))
        return [3*t*((J-eps*(1-J+r))*g(z)/p-h),t*h,t*w/u,t*((J-1-r)/u-3*h*w)]
    # Pivot attractor value from LAW-0252
    sol=solve_ivp(rhs,(0,m.log1p(zmin)),[m.log(.994219137579),0,0,0],method='DOP853',
                  max_step=step,rtol=1.e-11,atol=[1.e-13,1.e-13,1.e-25,1.e-24])
    assert sol.success
    lp,N,r,w=sol.y[:,-1]
    K=(a*m.exp(lp)/M)**2/6
    return N,r,w,K

@lru_cache(None)
def pressure(mode):return bath(mode)[:2]
def run(d,step,mode=0,repair=True,verbose=False):
    N,r,w,K=fall(d,min(step,.10)) if repair else (0,0,0,1)
    eps=(d*mass)**2/(2*A)
    tr,temp=pressure(mode)
    T0=float(temp(K*A));s0=(4*K*A-float(tr(K*A)))/(3*T0)
    def rhs(x,t):
        f,y,v,l=t
        h=u*m.sqrt(f+eps*(y*y+v*v))
        return -h*(4*f-float(tr(A*f))/A),v,-y-3*h*v,h
    z=solve_ivp(rhs,(0,1200),[K,1+r,w,0],method='DOP853',max_step=step,
                atol=[1.e-18,1.e-15,1.e-15,1.e-12],rtol=1.e-11)
    assert z.success
    f,y,v,l=z.y[:,-1]
    h=u*m.sqrt(f+eps*(y*y+v*v))
    T=float(temp(f*A));s=(4*f*A-float(tr(f*A)))/(3*T)
    Q=eps*A*(y*y+v*v+3*h*y*v)*m.exp(3*l)/(target*s0)
    if verbose:
        out('fall step mode d N delta W K',step,mode,d,N,r,w,K)
        out('end h Tpre Tpost scale entropy Q tailLow tailHigh',h,T0,T,m.exp(l),s*m.exp(3*l)/s0,Q,Q*(1-1.5*h),Q/(1-1.5*h))
    return Q
d0=m.sqrt(2*target*4*A/(3*620))/mass
d=d0/m.sqrt(run(d0,.25))
out('fit',d,d/M)
for step in (.2,.1):
    for mode in (0,-1,1):
        Q=run(d,step,mode,verbose=True)
        assert abs(Q-1)<.009
run(d,.20,repair=False,verbose=True)
for rescale in (.9,1.1):
    out('amplitude stress',rescale,run(d*rescale,.20))
for T in (.155,.005):
    tr,temp,energy,_=bath()
    rho=float(energy(T))
    out('cold/plasma nominal',T,target*(4*rho-float(tr(rho)))/(3*T*rho))
out('H/m F0 slope',u,F(zmin),-.5*a/M**2*g(zmin))
