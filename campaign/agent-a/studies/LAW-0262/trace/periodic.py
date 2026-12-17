from math import sin,cos,pi,sqrt,acosh
from scipy.special import ellipe,ellipk
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from eos import bath,M
from numpy.linalg import det
import numpy as np
m=.5
P=4*ellipk(m)
print('q trace det floquetPerInverseMass')
for k in [.12,.3,.45,.65,.72,1.]:
    def rhs(t,z):
        x,v,a,b,c,d=z
        y=k*k+cos(x)
        return v,-sin(x),b,-y*a,d,-y*c
    q=solve_ivp(rhs,[0,P],[pi/2,0,1,0,0,1],method='DOP853',rtol=1e-12,atol=1e-14)
    assert q.success
    x,v,a,b,c,d=q.y[:,-1]
    tr=a+d
    assert abs(a*d-b*c-1)<1e-9 and abs(x-pi/2)<1e-9
    lam=acosh(max(1,abs(tr)/2))/P
    print(k,*['%.9g'%v for v in [tr,a*d-b*c,lam]])
    assert (lam>0)==(k*k<m)
tr,_,rho,_=bath()
f=sqrt(M*.938272);eps=f/(sqrt(6)*M)
def abundance(t,angle):
    r=rho(t);s=(4*r-tr(r))/(3*t)
    m=.0755**2/f
    y=eps*tr(r);x=(.0755)**4/(1+(t/.15)**8)
    me=np.hypot(x,y)**.5/f
    d=sin(.5*(angle+np.arctan2(y,x)))**2
    J=8/pi*(ellipe(d)-(1-d)*ellipk(d))
    return J*me*f*f*m/(s*.44e-9)
print('T Fad FadPrime sigmaIso')
for t in [2500,160,10,2.91,brentq(lambda t:abundance(t,0)-1,2.91,10)]:
    p=(abundance(t,.0001)-abundance(t,-.0001))/.0002
    print(*['%.9g'%v for v in [t,abundance(t,0),p,2.15e-6*p]])
