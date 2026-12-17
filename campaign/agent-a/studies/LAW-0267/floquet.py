from math import *
from scipy.integrate import solve_ivp
import numpy as np
def trace(e,k,kind=0,lam=0.,tol=1e-10):
    def rhs(a,y):
        p=1+sqrt(e)*cos(a)
        w=p**(-.75)
        u2=sqrt(p)
        if kind==0:C=u2*(7*p-3)/4
        if kind==1:C=u2*(p-1)/4
        if kind==2:C=-lam*(e-1+6*p-5*p*p)/16-lam**2*u2*e*sin(a)**2/16
        c=-(k*k+C)
        return [w*y[2],w*y[3],w*c*y[0],w*c*y[1],w]
    r=solve_ivp(rhs,[0,pi],[1,0,0,1,0],method='DOP853',rtol=tol,atol=tol*1e-2)
    assert r.success
    a,b,c,d,h=r.y[:,-1]
    assert abs(a*d-b*c-1)<tol*5e4
    tr=2+4*b*c
    return tr,acosh(max(1,abs(tr)/2))/(2*h),2*h
if __name__=='__main__':
    for e in [.99,.9,.5,.25,.1,.01]:
        for kind,lam in [(0,0),(1,0),(2,1),(2,1e-6)]:
            arr=np.array([[k,*trace(e,k,kind,lam)] for k in np.arange(.01,1.21,.01)])
            best=arr[np.argmax(arr[:,2])]
            print('peak e kind lambda k trace growth period',*['%.8g'%v for v in [e,kind,lam,*best]])
    for k in [.001,.01,.05,.1,.15,.2,.25,.3,.35,.4]:
        a=trace(.5,k);b=trace(.5,k,tol=1e-12)
        print('radial half k trace growth period change',*['%.10g'%v for v in [k,*b,max(abs(x-y) for x,y in zip(a,b))]])
