# Adapted from LAW-0258/pivot/modes.py and LAW-0252/primordial/model.py.
from math import sqrt,log,exp,pi
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,root
M=2.435e18
f=sqrt(M*.938272)
def emit(*v):print(*[x if isinstance(x,str) else '%.10g'%x for x in v],flush=True)
def solve(par,fixed=False,full=False,K=80,step=.25,prep=.2,delta=.1,anom=False):
    b,la=par[:2]
    a=exp(la)
    G=1500 if fixed else exp(par[2])
    H=G**2/(sqrt(3)*M)
    Nrad=log(H/(.05*1.973269804e-16/3.08567758e22)*2.34865e-13/(G*(30/(106.75*pi*pi))**.25)*(3.91/106.75)**(1/3))
    zm=f/a;sm=log(1+zm)
    C=8*M**2*a*a/f**4*(1-(a*f+b*f*f/2)/(2*M*M))
    chi=.0755**4
    eta=3*H**2*a/(2*.1**3*.001)
    e=(a/f)**2/eta
    t=3*H**2*a*a/(2*chi)
    if anom:
        C=8*M**2*a*a/f**4*(1-b*f*f/(4*M*M))
        emit('eta e t',eta,e,t)
    def P(z):return z+e*z**3
    def slope(z):return (1+3*e*z*z)/(1+(t*P(z))**2)**1.5
    def curve(z):return (6*e*z-3*t*t*P(z)*(1+3*e*z*z)**2/(1+(t*P(z))**2))/(1+(t*P(z))**2)**1.5
    def trcurve(z):return z*(2*e-t*t*(1+e*z*z)**3)/(1+(t*P(z))**2)**1.5
    def g(z):return (slope(z) if anom else 1)+b*z+C*z**3
    def F(z):return 1-a*a/(2*M*M)*((0 if anom else z)+b*z*z/2+C*z**4/4)
    z0=brentq(g,-1e4,0)
    def bg(t,y):return y[1],3*(g(y[0])-y[1])
    def pivot(t,y):return y[0]
    pivot.terminal=True
    def late(s,y):
        lp,N=y
        p=exp(lp);z=exp(s)-1;kin=(a*p/M)**2/6
        h=sqrt(F(z)**2+kin+(2*chi/G**4*(1-t*P(z)/sqrt(1+(t*P(z))**2)) if anom else 0))
        force=F(z)*(b*z+C*z**3)+slope(z) if anom else F(z)*g(z)
        d=exp(s)/p
        return [3*d*(force/p-h),d*h]
    def sol(fn,t0,t1,y,event=None,dense=False):
        s=solve_ivp(fn,[t0,t1],y,events=event,dense_output=dense,max_step=step,rtol=2e-10,atol=2e-12,method='DOP853')
        assert s.success
        return s
    B=sol(bg,0,600,[z0+prep,prep*(sqrt(9+12*(b+3*C*z0*z0))-3)/2],pivot,True)
    tp=B.t[-1];vp=B.y[1,-1]
    assert abs(B.y[0,-1])<1e-6
    A=sol(bg,0,14,[0,vp],dense=True)
    L=sol(late,0,sm,[log(vp),0],dense=True) if full or not fixed else None
    N=L.y[1,-1] if L else 0
    def mode(k):
        def rhs(t,y):
            z=(B.sol(t+tp) if t<0 else A.sol(t))[0]
            w=3*b-exp(2*(k-t))
            return [y[1],(w+9*C*z*z+(3*curve(z) if anom else 0))*y[0]-3*y[1],y[3],(w+3*C*z*z+(3*trcurve(z) if anom else 0))*y[2]-3*y[3]]
        p=1-1j*K;w=-K*K+0j
        start=k-log(K)
        assert -tp<start<0
        half=sol(rhs,start,0,[p,w,p,w]).y[:,-1]
        end=10+k
        val=sol(rhs,0,end,half).y[:,-1]
        power=(H/(2*pi*a)*abs(val[0])/A.sol(end)[1])**2
        if not full:return power,0
        def transverse(s,y):
            lp,N=L.sol(s)
            z=exp(s)-1;p=exp(lp);d=exp(s-lp)
            force=F(z)*(b*z+C*z**3)+slope(z) if anom else F(z)*g(z)
            return y[1],(1-3*d*force/p)*y[1]+d*d*(3*(F(z)*(b+C*z*z)+(trcurve(z) if anom else 0))-exp(2*(k-N)))*y[0]
        D,J=sol(transverse,0,sm,[half[2],half[3]/vp]).y[:,-1]
        ang=H/(2*pi*a)*abs(D/zm)
        emit('mode ln_k power deltaY0_GeV transfer angular_rms',k,power,H/(2*pi)*abs(half[2]),abs(D/half[2]),ang)
        return power,ang
    vals={k:mode(k) for k in [-delta,0,delta]}
    def shape(i):
        l,h=[log(vals[k][i]/vals[0][i]) for k in [-delta,delta]]
        return 1+(1+i)*(h-l)/(2*delta),(1+i)*(l+h)/delta**2
    n,r=shape(0);power,ang=vals[0]
    if not full:
        return [(n-.965)*30,log(power/2.1e-9)]+([] if fixed else [(N-Nrad)/10])
    m=sqrt(1.5)*H*a*g(zm)/M
    emit('fit K step prep delta G H a b C v mI m2v2/G4 slope',K,step,prep,delta,G,H,a,b,C,f,m,(m*f)**2/G**4,3*H**2*a)
    emit('Npre N Nrad power tilt running tensor rms n_ang running_ang Tcrit',tp,N,Nrad,power,n,r,2*(H/(pi*M))**2/power,ang,*shape(1),sqrt(.031/.969*power)/ang)
    assert abs(n-.965)<.001 and abs(power/2.1e-9-1)<.01 and abs((m*f)**2/G**4-32)<1e-6
    assert N>Nrad+100 if fixed else abs(N-Nrad)<.1
    return ang
for fixed in (True,False):
    guess=[.0175,log(1.9e-9)] if fixed else [.0175,log(.0024),log(1.7e6)]
    fit=root(lambda p:solve(p,fixed),guess,tol=1e-8)
    assert fit.success and np.linalg.norm(fit.fun)<1e-6
    u=solve(fit.x,fixed,True)
    w=solve(fit.x,fixed,True,400,.1,.04,.05)
    emit('relative angular change',w/u-1)
    assert abs(w/u-1)<.01
emit('replacement anomaly')
solve(fit.x,False,True,400,.1,.04,.05,True)
