from math import pi,sqrt,exp,sin,atan,log
import numpy as np
from scipy.special import kve
from scipy.integrate import solve_ivp
G=106.75
H=lambda t:sqrt(pi*pi*G/90)*t*t/2.435e18
m=4000.; Lam=5e6;gam=H(50); Yb=8.6e-11
z=gam/m
print('width, kappa in each channel, eps hierarchical, TR50 pair yield bound if .001, eps req')
kap=sqrt(gam*1024*pi**3*Lam**4/(2*m**5))
bound=.001*3*50/(4*m)
print(*['%.9g'%x for x in [gam,kap,sin(atan(z/3)),bound,Yb/bound]])
def out(*s):print(*['%.9g'%x for x in s])
def test(cold=.24,br=.5,fac=1,step=.04):
    def avg(t,bath):
        r=m/t
        K=kve(1,r)/kve(2,r)
        E=m*K+3*t
        E2=m*m+3*m*t*K+12*t*t
        k=192*(bath/m)**3*fac
        rate=K+k*(1+(8*E-2*m*K)*bath/m**2)
        weight=m+k*(E+(8*E2-2*m*m)*bath/m**2)
        return rate,weight
    def eq(t):
        r=m/t
        return 45*4/(4*pi**4*G)*r*r*kve(2,r)*exp(-r)
    def ode(n,Y,monitor=False):
        t=1e5*exp(-n)
        u=t*cold
        r,s=avg(t,t)
        a,b=avg(t,u)
        c,d=avg(u,u)
        y=Y[0];v=eq(t);w=eq(u)*cold**3;f=gam/H(t)
        if monitor:return t,y,v,4*m*y/(3*t),f*(1-br)*r
        return [f*((1-br)*r*(v-y)+br*(c*w-a*y)),4*br*f*(b*y-d*w)/(3*t)]
    def gate(n,y):return y[1]-.01
    s=solve_ivp(ode,[0,log(1e5/5)],[0.,0.],method='Radau',atol=1e-11,rtol=1e-7,max_step=step,events=gate,dense_output=True)
    assert s.success
    tgate=1e5*exp(-s.t_events[0][0]) if len(s.t_events[0]) else 0
    return [tgate,s.y[1,-1],s.sol(log(1e5/m))[0],s.sol(log(1e5/100))[0],ode(0,[0],True)[-1]]
print('Tprime/T Brprime crossedFraction Tgate formalEnergy YatM Yat100 earlyVisibleRateOverH')
for c,b,F in [(.24,.5,1),(.05,.5,1),(.24,.5,0),(.24,.5,.01),(.24,.001,1),(.24,1e-5,1)]:
    q=test(c,b,F)
    assert np.allclose(q,test(c,b,F,.02),rtol=1e-6,atol=1e-12)
    out(c,b,F,*q)
