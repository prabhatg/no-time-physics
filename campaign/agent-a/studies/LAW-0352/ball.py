"""Closed linear elasticity, independent transform of total stress and a timing/ranging control."""
from scipy.special import spherical_jn as j,roots_hermitenorm
from scipy.optimize import brentq
from scipy.integrate import quad
import numpy as np
from math import sqrt,pi
def I(f): return quad(lambda r:r*r*f(r),0,1,epsabs=1e-13)[0]
def response(v,t):
    # reference rho=R=1. One unit of potential at center before boundary subtraction.
    x=brentq(lambda a:a*j(0,a)-4*t*j(1,a),.01,pi+.01)
    w=v*x
    s=2*t*v*v
    y=lambda r:j(0,x*r)-j(0,x)
    slope=-x*j(1,x)
    B=lambda r:s*(y(r)-slope*(r*r-1)/2)
    project=lambda f:I(lambda r:f(r)*j(0,w*r))
    # density distribution includes the moving surface
    rho=-x*x*project(lambda r:j(0,x*r))-slope*j(0,w)
    pressure=-(3-4*t)*v*v*x*x*project(lambda r:j(0,x*r))
    P=project(y);c=project(B)/P
    signed=-2*w*w*P*(1-c)
    # stable density transform using integration by parts
    drho=I(lambda r:-x*j(1,x*r)*w*j(1,w*r))
    assert abs(drho/(w*w*P)+1)<2e-9
    assert abs((pressure-drho)/signed-1)<2e-9
    assert abs(rho-drho)<2e-12
    # norm and energy pairing
    m=I(lambda r:(x*j(1,x*r))**2)
    def elastic(r):
        div=-x*x*j(0,x*r);a=-x*j(1,x*r)/r
        return v*v*((1-2*t)*div**2+2*t*((div-2*a)**2+2*a*a))
    assert abs(I(elastic)/(w*w*m)-1)<1e-10
    # physical clock vs independent surface form-factor first zero
    q=brentq(lambda q:j(1,q),4,5)
    inferred=brentq(lambda z:z*j(0,z)-4*t*j(1,z),1e-3,3.2)
    ratio=w/q
    assert abs(ratio-v*inferred/4.493409457909064)<1e-12
    # Surface mass term under a stress-only improvement leaves whole mode unchanged.
    return x,w,c,c/(v*v),signed/(-slope),m,ratio
if __name__=="__main__":
    print('vL t x wR c_eff c_eff/vL^2 traceDivSurface inertia omegaOverQ')
    for v in (2e-5,.01,.3):
        for t in (0.,.1,.25,.4,.5,.7):
            print(v,t,*('%.12g'%a for a in response(v,t)))
    # Non-Gaussian power mixture. Recover constant and E^2 coefficients from difference.
    print('h v cumulant b3 c3 uncorrectedH4 correctedH4')
    for h,widths in [(1.,[1-sqrt(.05),1+sqrt(.05)]),(2.,[.5,.5]),(1.,[.2,1.8])]:
        x,y=roots_hermitenorm(16)
        u=np.concatenate([x*sqrt(w) for w in widths]);p=np.tile(y,2)/(2*sqrt(2*pi))
        v=p@(u*u);k=p@(u**4)-3*v*v
        def read(E):
            a=E+u
            return p@(a*(a*a+h)*(a*a+4*h))/E
        E=np.array([.25,.5,1.,2.])
        a,b,c=np.polyfit(E**2,[read(q) for q in E],2)
        b/=a;c/=a
        test=4*c-3*b*b/5
        assert abs(test-20*k-h*h)<1e-9
        print(*('%.10g'%q for q in [h,v,k,b,c,test,test-20*k]))
