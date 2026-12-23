"""Axially pinned vortices, x=g v r, T/(pi v^2). Coefficient chosen on n=1 only."""
import numpy as np
from scipy.integrate import solve_bvp,simpson
from scipy.optimize import brentq
def profile(n,e,b,start,end,tol):
    def rhs(x,w):
        f,p,a,q=w
        y=1-f*f
        return np.array([p,((n-a)**2/x**2-(y+2*e*y**3-2.5*b*e*y**4)/2)*f-p/x,q,q/x-(n-a)*f*f])
    def boundary(l,r):
        return [start*l[1]-n*l[0],start*l[3]-2*l[2],r[0]-1,r[2]-n]
    x=np.linspace(start,end,701)
    f=np.tanh(.55*x)**n
    a=n*(1-1/np.cosh(.55*x))
    sol=solve_bvp(rhs,boundary,x,[f,np.gradient(f,x),a,np.gradient(a,x)],tol=tol,max_nodes=45000)
    assert sol.success,sol.message
    x=np.linspace(start,end,24001)
    f,p,a,q=sol.sol(x)
    y=1-f*f
    D=x*p*p+((n-a)**2*f*f+q*q)/x+x*(y*y+e*y**4*(1-b*y))/4
    assert min(D)>-1e-12 and abs(a[0])<1e-7
    return simpson(D,x=x)+start*D[0]/2,simpson(x*y**4/4,x=x),simpson(x*y**5/4,x=x)
for pars in [(1e-4,18,2e-6),(1e-5,24,5e-8)]:
    def calc(n,e,b):
        return profile(n,e,b,*pars)
    p,r=calc(1,0,0),calc(2,0,0)
    assert abs(p[0]-1)+abs(r[0]-2)<1e-6
    print('BPS one two slope_one slope_two slope_matched',p[0],r[0],p[1],r[1],r[1]-p[1]*r[2]/p[2])
    for e in [.5,1]:
        b=brentq(lambda b: calc(1,e,b)[0]-1,1,1.45,xtol=1e-10)
        assert 1+e*(1-b)>0
        t=calc(1,e,b)[0]
        u=calc(2,e,b)[0]
        assert abs(t-1)<1e-8 and u<2*t
        print('eps b T1 T2 work',e,b,t,u,u-2*t)
