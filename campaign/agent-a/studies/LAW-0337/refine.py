"""Polish Gauss nodes and endpoint weights before conversion to float64."""
import numpy as np
from scipy.special import roots_legendre
def polished(n):
    x=roots_legendre(n)[0].astype(np.longdouble)
    for _ in range(3):
        a=1;b=x
        for j in range(2,n+1):
            a,b=b,((2*j-1)*x*b-(j-1)*a)/j
        d=n*(a-x*b)/(1-x*x)
        x=x-b/d
    return np.asarray((1+x)/2,float),np.asarray(1/((1-x*x)*d*d),float)
if __name__=='__main__':
    from scalar import *
    for n in (680,792):
        t,a=polished(n);T=t[:,None]
        vs=[[1,-9,16,-8],list(map(float,opt(192,True)[0]))]
        for rho in (65536,262144):
            mask,U=evalWeights(g*rho*T**4*(1-t*t)**2,vs)
            W,D,E=U.transpose(1,0,2)
            w=np.broadcast_to(t*t,mask.shape)[mask]
            wt=-4*rho**1.5*pi/np.sqrt(6)*(a[:,None]*a*(1-T)*T**3)[mask]
            raw=np.array([W+3*D+E,-2*W-4*D-E])@(wt*4*w)
            z=np.array([W*(w+5)/4+D,-W*(5*w+9)/4-D])@wt
            print(n,rho,'exact polynomial vs uniform rescaling',abs(z-raw).max())
