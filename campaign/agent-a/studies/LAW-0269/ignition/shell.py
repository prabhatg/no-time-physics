from math import log,exp,sqrt,pi
import numpy as np
from scipy.integrate import solve_ivp
M=2.435e18;f=sqrt(.938272*M);G=1555848.307;rho=.5*G**4
H=sqrt(rho/3)/M;p=9059.32/2
al=.06;d=al/(2*pi*f)
n=rho/p;N=n/H
S=N*5*d**4*p**2/(12*pi)
A=N*6*al*d*d/24
B=N*al*d*d/6*(2*log(3)-.75)
D=N*al*d*d*3/8*(2*log(3)-1+11/96)
# ∫ x−x² dx on [.25,.75] = 11/96
def run(h,w,ch,screen,eta,rtol):
    fast=ch==2
    Z=6*pi*pi*h*n/((2*p)**3*w)
    def share(y):
        X=y[0];F=X/(1+2*X) if fast else y[1]
        g=16*X/Z;q=72*F/Z;a=1-g-q
        return X,F,g,q,a
    def m2(y):
        _,_,g,q,_=share(y)
        return 4*pi*al*h*rho/p**4*(.75*g+q/3)
    def rhs(t,y):
        X,F,g,q,a=share(y)
        u=h*exp(-t)
        s=S*u*exp(-2*t)*(a-g/16)*(a+g/16+2*a*X)
        aa=A*u*(a*g*(1-F)**2-16*(q/72)**2*(1+Z*a)*(1+X))
        bb=B*u*q*(1-F)*(a-g/16)
        dd=D*u*g*(1+X)*(a-g/16) if ch else 0.
        fac=Z/(1+m2(y))**(2*screen)
        if fast:return [(s+aa+bb+dd)*fac/(16+72/(1+2*X)**2)]
        return [(s-aa+bb+dd)*fac/16,2*aa*fac/72]
    def edge(t,y):return m2(y)-eta**2
    edge.terminal=True
    sol=solve_ivp(rhs,[0,6],np.zeros(1 if fast else 2),method='DOP853',rtol=rtol,atol=rtol*1e-5,events=edge)
    assert sol.success
    X,F,g,q,a=share(sol.y[:,-1])
    assert 0<=F<=1 and X>=0 and a>0
    return np.array([sol.t[-1],X,F,g+q,sqrt(m2(sol.y[:,-1]))])
print('h shell case suppress eta | crossingOr6 X F colorFraction mD_over_p')
for h,w in [(1,1),(1,.1),(.01,1),(.001,1)]:
    for ch,screen in [(0,0),(1,0),(1,1),(2,1)]:
        for eta in [.3,1.]:
            a=run(h,w,ch,screen,eta,1e-9)
            b=run(h,w,ch,screen,eta,1e-11)
            assert np.allclose(a,b,rtol=5e-7,atol=1e-10)
            print(h,w,ch,screen,eta,*['%.8g'%x for x in b])
