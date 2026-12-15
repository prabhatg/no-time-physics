import numpy as np
from scipy.special import roots_legendre
def integrate(n,m):
    z,w=roots_legendre(n)
    t=(z+1)/2
    w=t*w
    a=(2+np.cos(np.pi*t*t))/3
    b=a[:,None,None]
    R=a[None,:,None]*a[None,None,:]
    W=w[:,None,None]*w[None,:,None]*w[None,None,:]
    tot=np.zeros(5)
    for i,x in enumerate(a):
        X=3*x-2
        Y=3*b-2
        H=m*m+1.5*(1-x*b*R)
        T=X*Y*x*b-(1-X**2)*(1-Y**2)/9+(1-X**2)*b*(1+Y)/2
        S=(1-X)/2*(1-3*(1+Y)/2)
        Z1=1/H**2
        Z2=-R**2*T/H**2
        Z3=R*S/H
        Z4=-R**2*(1-X**2)*b*b*3/4*(2*Y*x*R*H-(1-Y**2)*x*x*R**2)/H**4
        Z5=-R**2*(X*Y*x*b-(1-X**2)*(1-Y**2)/9)/H**2
        tot+=w[i]*np.array([np.sum(W*f) for f in [Z1,Z2,Z3,Z4,Z5]])
    return tot
def poles(n,m):
    from scipy.optimize import brentq
    z,w=roots_legendre(n)
    t=(z+1)/2
    a=np.sin(np.pi*t**3/2)**2
    w=1.5*w*t*t
    W=w[:,None,None]*w[None,:,None]*w[None,None,:]
    x,y,z=a[:,None,None],a[None,:,None],a[None,None,:]
    gap=x+(1-2*x/3)*(y+(1-2*y/3)*z)
    b=1-2*gap/3
    s=(m*m+gap)/b
    h2=4*s*(1+s)
    e=2*np.arcsinh(m)
    base=W*4*(1+2*s)/(b*b*h2**1.5)
    def increase(r):
        q=np.sinh(e*r/2)**2
        return np.sum(base*q/(h2-q))
    q=integrate(n,m)
    delta=sum(q[:3])
    Z=(q[0]-delta)/24
    offset=.633670164315
    margin=offset-delta
    r=brentq(lambda r:increase(r)-margin,0,1.999)
    assert abs(base.sum()-q[0])<2e-6
    assert abs(q[3]-q[4])<2e-6
    return np.array([m,Z,delta,margin,r,increase(.5),increase(1.5)])
if __name__=='__main__':
    print('m Z B0-24Z locked_margin locked_M/M1 kappa(.5) kappa(1.5)')
    for m in (.1,.05,.025,.0125,.00625,.003125):
        q=poles(36 if m>.005 else 54,m)
        a=poles(48 if m>.005 else 64,m)
        print(' '.join('%.8g'%x for x in a))
        assert np.max(abs(q-a))<2e-4
    # Only the integrated-by-parts combination may be evaluated directly at zero.
    d=sum(integrate(40,0)[:3])
    print('m=0 after subtraction %.9g'%d)
    assert abs(d-.633670164315)<5e-8
