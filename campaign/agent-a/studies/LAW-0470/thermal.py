"""Thermal fixed-charge profiles and two-way hazards. T in GeV."""
from states import *
from scipy.linalg import solve_banded
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
from scipy.special import k1,logsumexp
from math import log,exp
mu=.93956542194/2.4
v=131.7/(2*sqrt(12))
unit=v*v/mu
rho=v/mu
H1=1.66*sqrt(75)/1.22e19
def temp(T,model='common'):
    def tadpole(m):
        if T==0:return 0
        t=m*mu/T*np.arange(1,401)
        return 6/pi**2*sum(t*k1(t)/np.arange(1,401)**2)
    y=T**2/(12*v*v)
    a,b={'common':(y,y),'neutral':(0.,y),'cold':(0.,0.)}.get(model,(None,None))
    if model=='massive':a,b=y*tadpole(sqrt(1.5)),y*tadpole(1)
    return 1.5-8*a-b+36*a*a,1-9*a,1+b-2*a
def step(q,r,U,pars):
    h=r[0]
    m,d,l=pars
    u,z,w=U
    n=len(r)
    k=1/h**2
    M=np.zeros((5,2*n))
    M[0,2:]=M[4,:-2]=-k
    for _ in range(32):
        a,b=(u/r)**2,(z/r)**2
        F=m-2*d*a+1.5*a*a-b-w*w
        S=l-a+b/3
        def D(x):return k*(2*x-np.r_[0,x[:-1]]-np.r_[x[1:],0])
        g=np.stack((D(u)+u*F,D(z)+z*S),axis=1).ravel()
        c=q/(4*pi*h)-w*(u@u)
        if max(np.max(abs(g)),abs(c))<1e-9:break
        M[2,::2]=2*k+F-4*d*a+6*a*a
        M[2,1::2]=2*k+S+2*b/3
        M[1,1::2]=M[3,::2]=-2*u*z/r**2
        p=np.zeros_like(g)
        p[::2]=-2*w*u
        x,y=solve_banded((2,2),M,np.array([g,p]).T).T
        dw=(c-p@x)/(u@u+p@y)
        inc=-x-y*dw
        u,z,w=u+inc[::2],z+inc[1::2],w+dw
    else:raise ValueError((q,pars,c,max(abs(g))))
    E=2*pi*h*(u@D(u)+z@D(z)+sum(u*u*(m-d*a+.5*a*a)+z*z*(l-a+b/6)))+.5*w*q
    return (u,z,w),E
