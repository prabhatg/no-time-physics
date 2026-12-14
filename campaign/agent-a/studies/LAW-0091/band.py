from scipy.integrate import quad
from scipy.optimize import brentq
import math,cmath,json
def continuum(J,u):
    g=.75;lam=.125
    def f(k,b):
        x=cmath.exp(-1j*k)/2
        E=2*J*math.cos(k)
        d=abs((E-lam*x)*(E-u*x)-g*g)**2
        return J*math.sin(k)**2*[lam*abs(E-u*x)**2,u*g*g][b]/(math.pi*d)
    left,right=[quad(f,0,math.pi,args=(b,),epsabs=2e-12,epsrel=2e-12,limit=500)[0] for b in [0,1]]
    def root(z):
        E=J*(z+1/z)
        return (E-lam*z/2)*(E-u*z/2)-g*g
    trapped=0
    if root(1)<0:
        z=brentq(root,1e-6,1,xtol=1e-14)
        ratio=(J*(z+1/z)-lam*z/2)/g
        trapped=2/(1+ratio**2+(lam+u*ratio**2)*z**2/(2*J*(1-z**2)))
    return [J,u,left,right,trapped]
if __name__=='__main__':
    print(json.dumps([continuum(j,u) for j in [1,2,8] for u in [.125,1.5,18]]))
