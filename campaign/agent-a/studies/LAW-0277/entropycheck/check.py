"""Direct conformal horizon and cumulative three-volume quadrature."""
from math import sinh, sqrt
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import roots_legendre

def solve(tol,n):
    def radius(x,y):
        return [3*(x**3/sinh(x**3))**(2/3) if x else 3.]
    def integrate(fun,start,end):
        sol=solve_ivp(fun,(start,end),[0.],dense_output=True,method="DOP853",
                      rtol=tol,atol=tol*1.e-2)
        assert sol.success
        return sol.sol
    horizon=integrate(radius,0,4)
    back=integrate(lambda x,y:[-radius(x,y)[0]],4,0)
    edge=brentq(lambda x:(horizon(x)-back(x))[0],0,4)
    front=integrate(lambda x,y:3*x*x*horizon(x)**3,0,edge)
    rear=integrate(lambda x,y:3*x*x*back(x)**3,edge,4)
    e=front(edge)[0]
    z=e+rear(4)[0]
    def fraction(u):
        x=np.minimum(np.cbrt(u),4.)
        return np.where(x<edge,front(x)[0],e+rear(x)[0])/z
    nodes,wt=roots_legendre(n)
    def statistics(k,electron=1.,lum=1.):
        tau=3/(k-1)/(electron**2*lum)
        def cdf(o):
            scale=3/52*sqrt(o/(1-o)*(1+1/3400))*tau
            b=min(60,edge**3/scale)
            x=np.r_[.5*b*(nodes+1),b+.5*(60-b)*(nodes+1)]
            weights=np.r_[b*wt,(60-b)*wt]*x**(k-2)*np.exp(-x)
            return (fraction(scale*x)@weights)/weights.sum()
        return np.array([brentq(lambda o:cdf(o)-q,.00001,.999999999) for q in [.16,.5,.84]]
                        + [cdf(.75)-cdf(.65)])
    result=np.array([statistics(k) for k in [2,3,4]])
    assert np.max(abs(result[1]-statistics(3,1.2,1/1.2**2)))<1e-8
    return np.column_stack((np.repeat(edge**3,3),result))

a=solve(1e-10,96)
b=solve(1e-12,160)
assert np.max(abs(a-b))<1.e-7
assert np.max(abs(b[1,1:]-[.6365153,.9290126,.9914496,.0673397]))<.00001
print('stages uedge q16 median q84 window')
for k,row in enumerate(b,2):
    print(k,*['%.7f'%x for x in row])
print('absolute difference above .001',np.abs(b[[0,2],-1]-b[1,-1])>.001)
