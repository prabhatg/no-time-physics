"""Match the interior matter mass and test total Killing mass including support."""
from scipy.integrate import quad,solve_ivp
from math import pi,log,sqrt,exp
import numpy as np
R=10.
for M in [1.,.1,.01]:
    rho=3*M/(4*pi*R**3)
    def m(r):return M*(r/R)**3
    def f(r):return 1-2*M*r**2/R**3
    def length(r):return quad(lambda x:f(x)**(-.5),0,r)[0]
    center=[]
    for a in (0.,.05):
        def p(r):return a*rho*(1-(r/R)**2)
        def slope(r):return r*(M/R**3+4*pi*p(r))/f(r)
        def pt(r):return p(r)+r/2*(-2*a*r*rho/R**2+(rho+p(r))*slope(r))
        def rhs(r,z):return [slope(r)]
        sol=solve_ivp(rhs,(R,0),[.5*log(f(R))],dense_output=True,method='DOP853',rtol=1e-13,atol=1e-15)
        def N(r):return exp(sol.sol(r)[0])
        komar=quad(lambda r:4*pi*r*r*(rho+p(r)+2*pt(r))*N(r)/sqrt(f(r)),0,R,epsabs=1e-13)[0]
        pts=pt(np.linspace(0,R,10001))/rho
        assert max(abs(pts))<1 and abs(komar-M)<1e-9
        print('M alpha center surface length Komar pt extrema',M,a,N(0),N(R),length(R),komar,min(pts),max(pts))
        center.append(N(0))
    delta=log(center[1]/center[0])
    weak=-3*.05*M/(4*R)
    t=2*M/R
    exact=-3*.05*M/(2*R)*(t+(1-t)*np.log1p(-t))/t**2
    assert abs(delta-exact)<1e-11
    if M==1:assert center[1]/center[0]<.998
    if M==.01:assert abs(delta/weak-1)<.01
    print('ratio log exact weak relative',center[1]/center[0],delta,exact,weak,delta/weak-1)
