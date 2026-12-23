"""Exact SU(2) link products and an independently minimized three-channel cost."""
import numpy as np
from scipy.optimize import minimize,brentq
from scipy.special import ndtr
from math import pi,sqrt
def say(tag,*z):print(tag,*[f'{v:.9g}' for v in z])
sigma=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def rot(i,a):
    return np.eye(2)*np.cos(a/2)-1j*sigma[i]*np.sin(a/2)
def comm(a,b):return a@b@a.conj().T@b.conj().T
def vector(U):
    v=(1j*np.einsum('ijk,kj->i',sigma,U)).real
    s=np.linalg.norm(v)
    return v*(2*np.arctan2(s,np.trace(U).real)/s if s>1e-14 else 1)
def cell(h,v,axes):
    # All spatial links at t=0, temporal transports identity. Common basepoint.
    U=[rot(i,h) for i in axes]
    T=np.array([vector(rot(axes[i],h*np.exp(h*v[i]))@U[i].conj().T) for i in range(3)])/h**2
    S=np.array([vector(comm(U[(i+1)%3],U[(i+2)%3])) for i in range(3)])/h**2
    return (T.T@S+S.T@T)/2
def root(X):
    a,O=np.linalg.eigh(X)
    assert a.min()>0
    R=(O*np.sqrt(a))@O.T
    return R/np.trace(R)
def links():
    U,V,W=[rot(i,pi/2) for i in range(3)]
    say('trace half comm parallel reversed-triple triple',*[np.trace(a).real/2 for a in [comm(U,V),comm(U,U),W@V@U,U@V@W]])
    assert abs(np.trace(comm(U,V)).real/2-.5)<1e-12
    assert np.max(abs(comm(U,V)@comm(V,U)-np.eye(2)))<1e-12
    v=np.array([4.,1,1])
    for h in [.2,.1,.05,.025,.0125,.00625,.003125]:
        X=cell(h,v,[0,1,2])
        R=root(X)
        say('step X11 X22 X12 P11 error',h,X[0,0],X[1,1],X[0,1],R[0,0],abs(R[0,0]-.5))
        assert np.max(abs(cell(h,v,[0,0,0])))<1e-9
    assert abs(R[0,0]-.5)<.001 and abs(X-np.diag(v)).max()<.03
    # base point gauge transforms rotate raw vector
    assert np.allclose(vector(comm(V,U)),-vector(comm(U,V)))
    print('parallel null, orientation reversal passed')
def rival():
    x=np.array([4.,1,1])
    for lam in (0,64):
        u=brentq(lambda a:-4/a**2+4/(1-a)**2+54*lam*(a-1/3)**3,.33,.65)
        p=np.array([u,(1-u)/2,(1-u)/2])
        def cost(z):
            return (x/z).sum()+lam*x.sum()*np.sum((z-1/3)**2)**2
        def grad(z):
            return -x/z**2+4*lam*x.sum()*np.sum((z-1/3)**2)*(z-1/3)
        check=minimize(cost,[.37,.29,.34],jac=grad,method='SLSQP',bounds=[(.01,.98)]*3,
                       constraints=[dict(type='eq',fun=lambda z:z.sum()-1)],options={'ftol':1e-13})
        assert check.success and abs(check.x-p).max()<1e-7
        w=x*(1/p+lam*np.sum((p-1/3)**2)**2)**2
        say('lambda P1 P2 energy response_ratio',lam,*p[:2],cost(p),w[0]/w[1])
    # nonlinear rival depending on discriminant of X matches every repeated eigenvalue
    t=np.array([1.,2,4])
    disc=lambda x:1e5*np.prod([(x[i]-x[j])**4 for i in range(3) for j in range(i)])/x.sum()**11
    der=np.array([(disc(t+e*1e-5)-disc(t-e*1e-5))/2e-5 for e in np.eye(3)])
    say('triaxial baseline addition wedge',np.sqrt(t).sum()**2,disc(t),*(t*(np.sqrt(t).sum()/np.sqrt(t)+der)**2))
    assert disc(x)==0
    for tag,a,b,s,d in [('share',u,.5,.03,.005),('trace',.5,1.,.25,.05)]:
        z=((b-a)/2-d)*sqrt(32)/s
        say(tag+' midpoint z size power Fisher logBF',(a+b)/2,z,ndtr(-z),ndtr(z)-.002,32/s**2,2*z**2)
    say('print load capacitor ideal Q in pC at 30V per 100pF, energy nJ',100*30,.5*100e-3*30**2)
if __name__=='__main__':links();rival()
