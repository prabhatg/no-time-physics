import numpy as np
from scipy.optimize import least_squares
import cmath as c
s,t=13.1779289617,13.4100382829
def K(r,j,h,w=2.5):
    x=r*w
    def f(m,d,scalar=False):
        z=c.sqrt(complex(m-w*w,-0.0))*r
        return (d*(z*z+3*z+3)+(0 if scalar else x**4-2*x*x*(1+z)))*c.exp(-z)/r**5
    return f(0,1)+(j*t*f(s,4/3)+abs(j)*s*f(t,4/3))/(t-s)+h*f(4,2,True)
def ratios(r,j,h,d=1,w=2.5):
    return np.array([K(r+k*d,j,h,w)/K(r,j,h,w) for k in (1,2)])
for j in [1,-1,0]:
    for h in [0,.1]:
        a=ratios(1,j,h)
        print('site charge, ratios, shift',j,h,a,max(abs(a-ratios(1,j,0))))
        print('corner shifts frequency and spacing',max(max(abs(ratios(1,j,h,1+i*.000019,2.5*(1+k*.000037))-a)) for i in [-1,1] for k in [-1,1]))
for j in [1,-1]:
    ref=ratios(1,j,0)
    for k in [j,-j,0]:
        for n in [1,2]:
            def residual(x):
                z=(ratios(x[0],k,x[1])-ref)[-n:]
                # scale by a common constant for stable solver termination
                return np.r_[z.real,z.imag]
            fits=[least_squares(residual,[a,b],bounds=([.25,0],[8,20]),ftol=1e-13,xtol=1e-13,gtol=1e-13) for a in [.32,.65,1.2,2,3,5,7] for b in [.1,3]]
            valid=[u for u in fits if abs(u.x[0]-1)>.046875 or j!=k]
            if valid:
                t0=min(valid,key=lambda u:np.linalg.norm(u.fun))
                print('true test ratios, R scalar, residual',j,k,n,*['%.9g'%x for x in [*t0.x,np.linalg.norm(t0.fun)]])
from scipy.optimize import brentq
def estimate(r,goal,j,w=2.5):
    def S(a):return K(a,0,1,w)-K(a,0,0,w)
    return (goal*K(r,j,0,w)-K(r+2,j,0,w))/(S(r+2)-goal*S(r))
for j in [1,-1]:
    goal=ratios(1,j,0)[1]
    for k in [1,-1,0]:
        pts=np.linspace(.25,8,1000)
        fun=lambda r:estimate(r,goal,k).imag
        for x,y in zip(pts,pts[1:]):
            if fun(x)*fun(y)<0:
                R=brentq(fun,x,y)
                h=estimate(R,goal,k).real
                if abs(R-1)>.046875 and abs(ratios(R,k,h)[1]-goal)<1e-7:
                    print('far alias',j,k,R,h)
