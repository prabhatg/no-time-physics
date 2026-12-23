"""Eliminate the connection momentum in two ways; evolve the scalar with its metric."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import root,brentq
from scipy.special import ndtr
from math import sqrt,log,exp,pi
def show(key,*values):
    print(key,*(f'{v:.10g}' for v in values))
def closed(x,d=.5):
    R=np.sqrt(1+(d*x)**2)
    D=d*d*x/R
    K=1-D
    T=K-2*d*d*x/R**3
    return np.array([(1+2*(d*x)**2)/R-2*x,1/R,x-R,K,T,1+D])
def invert(x,d):
    a=np.array([1-d,1+d])
    def eq(pair):
        u,b=pair
        r=np.sqrt(u+2*a*x)
        return np.array([b**1.5*np.mean(1/r)-1,np.sqrt(b)*np.mean(r)-1])
    sol=root(eq,[1-2*x if x<=.5 else .1,1],tol=1e-12)
    u,b=sol.x
    assert np.max(abs(eq(sol.x)))<2e-11 and min(u+2*a*x)>0
    r=np.sqrt(u+2*a*x)
    P=b**1.5*np.mean(r)-.5*(u+3*b)
    K=b**1.5*np.mean(a/r)
    S=np.sqrt(b)*np.mean(a*r)
    return np.array([u,b,P,K,S])
def numeric(x,d):
    u,b,P,K,S=invert(x,d)
    h=2e-5
    dk=(invert(x+h,d)[3]-invert(x-h,d)[3])/(2*h)
    return np.array([u,b,P,K,K+2*x*dk,S])
print('d x u b P/V K T S')
for d,x in [(d,x) for d in [0,.5] for x in [0,.01,.1,.25,.5]]+[(.9,1/.9)]:
    oracle=closed(x,d)
    assert max(abs(numeric(x,d)-oracle))<1e-8
    show('metric',d,x,*oracle)
    if d==.9:
        assert oracle[4]<0
        continue
    K,T,S=oracle[3:]
    cp,ct=sqrt(K/T),sqrt(S/K)
    assert abs((1-1/cp**2)*(1+(d*x)**2)-(ct**2-1))<1e-12
    show('speeds times',cp,ct,1/cp,1/ct)
def speed(x):
    K,T,S=closed(x)[3:]
    return np.array([np.sqrt(K/T),np.sqrt(S/K)])
for x in [.125,.25]:
    h=1e-5
    deriv=(speed(x+h)-speed(x-h))/(2*h)
    direct=speed(x+1e-20j).imag/1e-20
    assert max(abs(deriv-direct))<1e-9
    show('pump and recoil per normalized action',x,*(-direct))
sep=1-1/speed(.25)[0]
error=ndtr(-(.5*sep-.005)*sqrt(24)/.04)
show('separation midpoint conditional-error power',sep,1-sep/2,error,.998*(1-error))
assert sep>=.064 and error<=.01 and .998*(1-error)>=.99
# Dimensionless e-fold N, proper time tau=sqrt(V)/M * t, scalar phi/M.
for d in [0,.5]:
    def params(x):
        P,K,T=closed(x,d)[2:5]
        rho=2*x*K-P
        return K,T,sqrt(rho/3),sqrt(K/T)
    def rhs(n,z):
        x=z[0]
        K,T,H,c=params(x)
        return [-6*x*K/T,1/H,sqrt(2*x)/H,exp(-n)/H,c*exp(-n)/H,-x*K/H]
    end=log(2)
    sol=solve_ivp(rhs,[0,end],[.25,0,0,0,0,params(.25)[2]],method='DOP853',
                  rtol=1e-12,atol=1e-14,max_step=.04)
    assert sol.success
    def charge(x): return sqrt(x)*params(x)[0]
    def independent(n):
        x=brentq(lambda z:charge(z)-charge(.25)*exp(-3*n),0,.251,xtol=1e-15)
        K,T,H,c=params(x)
        return [1/H,sqrt(2*x)/H,exp(-n)/H,c*exp(-n)/H]
    checks=[quad(lambda n:independent(n)[i],0,end,epsabs=1e-12)[0] for i in range(4)]
    residuals=[abs(charge(x)*exp(3*n)/charge(.25)-1) for n,x in zip(sol.t,sol.y[0])]
    residuals.extend(abs(3*(H**2-params(x)[2]**2)) for x,H in zip(sol.y[0],sol.y[5]))
    residuals.extend(abs(sol.y[1:5,-1]-checks))
    assert max(residuals)<1e-8
    show('d x_end time scalar metric-range signal-range H_end',d,*sol.y[:,-1])
    print('charge Friedmann quadrature checks below 1e-8')
# Exploratory past obstruction at d=.9
xstar=brentq(lambda X:closed(X,.9)[4],0,1/.9)
f=lambda X:X*closed(X,.9)[3]**2
show('exploratory d=.9 xstar Qstar zmax from .1',xstar,f(xstar),(f(xstar)/f(.1))**(1/6)-1)
# Two spatial harmonics and measured reciprocal source. Unit F and coupling.
for eps in [0,.125]:
    for k in [1,2]:
        g=(1-eps*k*k)/(1-eps)
        h=1e-5
        interaction=lambda q,f:q*f*g
        q,f=.2,.4
        a=(interaction(q,f+h)-interaction(q,f-h))/(2*h)/q
        b=(interaction(q+h,f)-interaction(q-h,f))/(2*h)/f
        assert abs(a-b)<1e-10 and abs(g-b)<1e-10
        show('improvement mode reciprocal gains static exchange ratio',eps,k,a,b,g*g)
