from math import sqrt, exp, log
from scipy.integrate import solve_ivp
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import numpy as np
zb=(9-sqrt(57))/6
Wb=(1-zb)**2*(1+zb)
D=Wb/(1-.75*zb)**2
bar=25*D/(25+D)
def solve(t):
    r,e,s,x0,hq,rate=t
    def parts(y):
        p,l,x,w,N=y
        a=exp(p)
        z=x*x
        B=1-.75*z
        E=a-B
        W=(1-z)**2*(1+z)
        U=(W+25*E*E)/(a*a)
        Up=50*E/a-2*U
        Ux=2*x*((z-1)*(1+3*z)+37.5*E)/(a*a)
        K=l*l/4+r*r*w*w/(6*a)
        return a,K,U,Up,Ux
    def ode(t,y):
        a,K,U,Up,Ux=parts(y)
        p,l,x,w,N=y
        h=sqrt(K+U)
        return l,-3*h*l-r*r*w*w/(3*a)-2*Up,w,(l-3*h)*w-3*a*Ux/(r*r),h
    def stop(t,y):
        _,K,U,_,_=parts(y)
        return K+U-bar+1e-4
    stop.terminal=True
    stop.direction=-1
    y0=[log(1.04),s*2*sqrt(e),x0,rate/r,0]
    sol=solve_ivp(ode,(0,30),y0,method='DOP853',events=[stop],rtol=2e-10/hq,atol=np.array([1e-12,1e-12,1e-26,1e-25,1e-13])/hq,max_step=.025/sqrt(hq))
    assert sol.success
    p,l,x,w,n=sol.y
    a=np.exp(p)
    z=x*x
    b=1-.75*z
    f=(a-b)*25
    E=l*l/4+r*r*w*w/(6*a)+((1-z)**2*(1+z)+25*(a-b)**2)/(a*a)
    assert np.max(np.diff(E))<1.e-6
    Nj=n[-1]-.5*(p[-1]-p[0])
    answer='open' if E[-1]>=bar else ('exit' if z[-1]>zb else 'trap')
    return (r,e,s,x0,hq,rate,answer,E[0],sol.t[-1],Nj,E[-1],max(abs(x)),x[-1],min(f),min(a),min(b),len(x))
if __name__=='__main__':
    print('v/M kinetic sign X0 refine vXdot/MH outcome E0 Ht N_J Efinal maxabsX Xfinal min_R/Ri min_Phi min_B accepted_points',flush=True)
    grid=list(product([1,.1,.01,.001],[0,.01,.1,.5,1,4,16],[-1,1],[1e-16],[1],[0]))
    grid+= [(1,4,-1,0,1,0),(1,0,1,.95,1,0)]
    with ProcessPoolExecutor(4) as pool:
        results=list(pool.map(solve,grid))
        for row in results: print(*[v if type(v) is str else '%.10g'%v for v in row],flush=True)
        tests=[r for r in results if r[6]=='exit' and r[3]==1e-16]
        extra=[r[:4]+(8,r[5]) for r in tests[:4]+results[:3]]
        if not tests:extra.extend([(1,0,1,0,8,w) for w in [1,2,4,8]])
        for row in pool.map(solve,extra):print(*[v if type(v) is str else '%.10g'%v for v in row],flush=True)
