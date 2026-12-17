from math import *
from rate import alpha,gamma,gstar,f2,Mpl
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
G=1555848.307;m=9059.32;g0=m**3/(32*pi*f2);rho0=.5*G**4
Hi=sqrt(rho0/3)/Mpl;stop=log(5e7)
def interp(N,hybrid):
    # Tabulate both rest frames at fixed T. Stress dot product transfer 2T only.
    T=np.unique(np.r_[np.geomspace(20,1e6,N),30000.,100000.])
    a=alpha(T,hybrid)
    light=54*1.202056903159594*T**3/pi**2*a**3/(4*pi**2*f2)*(2*log(3)-.75)/6*(np.arcsinh(T/100000)/(T/100000))**4
    heavy=np.array([gamma(x,hybrid) for x in T])
    g,s=np.array([gstar(x,hybrid) for x in T]).T
    v=pi*pi/30*g*T**4
    it=PchipInterpolator(np.log(v),np.stack([np.log(T),g,4*(1-s/g),np.log(heavy+light)],axis=1))
    def fn(V):
        if V<v[0]:return 0.,106.75,0.,0.
        t,g,xi,r=it(log(V))
        return exp(t),g,xi,exp(r)
    return fn
def run(fn,seed,eta,mode='hot',wi=.2581,tol=1e-8):
    # y=ln(rho0/rho), v,r,a are visible, radial and angular fractions.
    w0=(wi-.6/3)/.4
    P0=m*sqrt(3*w0/(1-3*w0))
    def rhs(y,state,out=False):
        v,r,a,n,t,tau=state
        # Barrier on Newton trials only. Accepted states are checked separately.
        n=min(max(n,0.),stop/2)
        rho=rho0*exp(-y);H=Hi*exp(-y/2)
        T,g,xi,rate=fn(v*rho)
        P=P0*exp(-n);E=hypot(P,m);b=(m/E)**2
        ta=(30*max(a,1e-50)*rho/pi**2)**.25
        def l(k):return log(-expm1(-k/ta))
        # isotropic two-body decay into Bose-distributed angular daughters
        occ=ta/P*(l((E+P)/2)-l((E-P)/2))
        inv=P**3/(2*pi**2)*E/(expm1(E/ta)*rho) if E/ta<500 else 0.
        if mode=='vac':occ=inv=0.
        if mode=='thin':inv*=.1
        s=g0/H*(m/E)*(r-inv)*(1+2*occ)
        gammaA=eta*rate/H
        q=gammaA*(a-v/g)
        trace=xi*v+b*r
        if out:return T,(1-trace)/3,gammaA
        return np.array([q+(xi-trace)*v, (b-trace)*r-s, s-q-trace*a,1,Hi/H,gammaA])/(4-trace)
    def event(y,state):return state[0]-.9
    event.direction=1
    ini=[seed,.4,.6-seed,0,0,0]
    sol=solve_ivp(rhs,[0,stop],ini,method='Radau',rtol=tol,atol=[max(min(seed*1e-6,tol*1e-3),1e-20),tol*1e-5,tol*1e-5,tol*1e-3,tol*1e-3,tol*1e-3],max_step=.15,events=event)
    assert sol.success and min(sol.y[:3].flatten())>=-2e-7
    assert min(sol.y[3])>=0 and max(sol.y[3])<stop/2
    assert np.max(abs(sol.y[:3].sum(0)-1))<2e-6
    v,r,a,n,t,tau=sol.y[:,-1]
    T,w,ra=rhs(stop,sol.y[:,-1],True)
    if len(sol.t_events[0]):
        k=sol.y_events[0][0]
        start=[k[3],k[4],rhs(sol.t_events[0][0],k,True)[0]]
    else:start=[-1.,-1.,-1.]
    return np.array([*start,n,n-stop/4,t,v,r,a,w,T,ra,tau])
if __name__=='__main__':
    print('hybrid seed eta mode wi | N90 t90Hi T90 N excess tHi visible radial angular w T Gamma/H tau')
    for hybrid in [True,False]:
        fn=interp(200,hybrid)
        for seed,eta,mode,wi in [(0.,1,'hot',.2581),(1e-12,1.,'hot',.2581),(.01,1.,'hot',.2581),(.01,.01,'hot',.2581),(.01,1e-4,'hot',.2581),(.01,0.,'hot',.2581),(.01,1.,'vac',.2581),(.01,1.,'thin',.2581),(.01,1.,'hot',.21),(.01,1.,'hot',.30)]:
            print(hybrid,seed,eta,mode,wi,*['%.8g'%x for x in run(fn,seed,eta,mode,wi)],flush=True)
