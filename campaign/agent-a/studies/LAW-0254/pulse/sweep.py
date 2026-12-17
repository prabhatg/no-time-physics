from math import log,sqrt,pi,exp,tanh,cosh,acosh
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import beta
from scipy.optimize import brentq
m=10.7819495619
v=1180484.28888
G=1500
H=G**2/(sqrt(3)*2.435e18*m)
decay=m*m/(64*pi*v*v)
amp=m/(2*pi*v)
pulse=2**.25/4*beta(.75,1.5)
coef=32*3/sqrt(8)*amp*pulse
def variables(u,l,g0):
    r=1/cosh(u);s=-2*r*tanh(u);c=1-2*r*r
    b=sqrt(1-l); y=(l/(1+b)+2*b*r*r)**.25
    p=b*s/4;g=g0[0]+g0[1]*y**6
    f=y**3*(1-y**4)/4-g*p
    return y,p,f,g,2*r/(y**3-g*s*c)
def solve(K,mode,yin,tol,cap):
    g0=[(0.,0.),(3*H,0.),(3*H,decay)][mode]
    l0=32*g0[0]*yin**3/(3*sqrt(8))
    start=-acosh(sqrt(2)*sqrt(sqrt(1-l0)/(yin**4-l0/(1+sqrt(1-l0)))))
    tau=-sqrt(8)/yin
    q=K*tau
    D=1-3j/q-3/q**2
    P=K*(-1j*D+3j/q**2+6/q**3)
    # Independent phase rotation of every Gaussian vacuum mode
    def rhs(u,w):
        y,p,f,g,h=variables(u,w[0].real,g0)
        d,r=w[2:].reshape(2,-1)
        out=w.copy()
        out[0]=32*g*p*p;out[1]=1
        out[2:2+len(K)]=r
        out[2+len(K):]=-g*r-(K*K+(7*y**6-3*y**2)/4+6*g0[1]*y**5*p)*d
        return out*h
    stop=(30 if mode else 8) if K[0]<.01 else 8
    S=solve_ivp(rhs,[start,stop],np.r_[l0,0.,D,P],method='DOP853',atol=tol*np.r_[1e-15,1,np.ones(2*len(K))*1e-3],rtol=tol,max_step=cap,dense_output=True)
    assert S.success
    def read(u):
        w=S.sol(u);l=w[0].real
        y,p,f,g,h=variables(u,l,g0)
        d,r=w[2:].reshape(2,-1)
        return y,p,l,d,r,w[1].real
    peak=brentq(lambda u:read(u)[0]-1,-3,0)
    end=brentq(lambda u:read(u)[0]-.05,0,8)
    y,p,l,d,r,t=read(end)
    _,_,_,dm,_,tm=read(peak)
    kick=32*amp*K*(p*r-y**3*(1-y**4)*d/4)
    power=lambda d:abs(amp*K*d)
    t0=read(0)[5]
    if len(K)>20:
        def contrast(u):
            y,_,_,d,_,_=read(u)
            return np.sqrt(np.trapezoid(power(d)**2,x=np.log(K)))/y
        for threshold in [.01,.1,1.]:
            U=brentq(lambda u:contrast(u)-threshold,end,17)
            Y,_,L,_,_,T=read(U)
            row('cross',len(K),threshold,Y,L,T-tm)
    turn=read(stop)
    yb,pb,lb,db,_,tb=turn
    return np.array([K,power(dm),power(d),abs(kick),kick.real/(K*coef),kick.imag/(K*coef),power(db)/yb if stop==30 else 0*K]),[l,t-tm,yb,lb,tb-tm]
def row(*cols):
    print(*[z if isinstance(z,str) else '%.10g'%z for z in cols],flush=True)
row('3H/mI gamma/mI amplitude integral coefficient',3*H,decay,amp,pulse,coef)
k=np.array([.0003,.001,.003,.01,.03,.1,.3])
for mode in [0,1,2]:
    for yin,tol,cap in [(3e-5,2e-10,.14),(2e-5,1e-11,.075)]:
        # Avoid making all low modes resolve many fast cycles.
        out=[]
        for K in [k[:3],k[3:5],k[5:]]:
            r,h=solve(K,mode,yin*(1 if K[0]<.01 else 25 if K[0]==.01 else 150),tol,cap)
            if K[0]<.01:header=h
            out.append(r)
        out=np.hstack(out)
        row('case',mode,yin,tol,cap,*header)
        for record in out.T:row(*record)
        if yin==3e-5:ref=out
        else:
            dif=abs(out-ref)/np.maximum(1.e-30,abs(out))
            row('refine',np.max(dif[[1,3],1:3]),np.max(dif[1]),np.max(dif[3]))
            assert np.max(dif[[1,3],1:3])<.01
for n in [33,65]:
    K=np.geomspace(.001,.003,n)
    r,h=solve(K,2,1.e-5,1e-11,.04)
    mass=np.sqrt(np.trapezoid(r**2,x=np.log(K),axis=1))
    row('band',n,*h,*mass,'kick_to_loss',mass[3]/h[3])
    for u in [6,10]:
        # Squeeze one quadrature after rotating its axis separately for each k.
        row('squeeze',u,np.sinh(u)**2,mass[3]*exp(-u),mass[3]*exp(u))
