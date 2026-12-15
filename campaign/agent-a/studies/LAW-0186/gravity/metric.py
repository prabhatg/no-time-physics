"""Independent free spin-2 check. Time last. B=1 only as reporting unit."""
import numpy as np
from scipy.linalg import eigh
from current import q,on,photon
def FP(H,Q):
    v=H@Q;t=np.trace(H)
    return (Q@Q)*(np.sum(H*H)-t*t)-2*v@v+2*t*(Q@v)
def omit(H,Q,i):return FP(np.delete(np.delete(H,i,0),i,1),np.delete(Q,i))
def D(Q,a):return 1-a*Q**2
def action(H,Q,a):
    d=D(Q,a)
    return sum(d[i]*omit(H,Q,i) for i in range(4))
def tests(a):
    rng=np.random.default_rng(186)
    for p in rng.normal(size=(200,4)):
        Q=q(p);v=rng.normal(size=4)
        H=rng.normal(size=(4,4));H=(H+H.T)/2
        W=H+np.outer(v,Q)+np.outer(Q,v)
        d=D(Q,a);L=np.diag(d**(-.5))
        u=action(H,Q,a)
        assert abs(u-action(W,Q,a))<1e-9
        assert abs(u-d.prod()*FP(L@H@L,L@Q))<1e-9
    # Spatial TT at the symmetric corner. F(T)/tr(T^2)=intercept+slope*x0.
    z=np.array([1,-1,0,0])/np.sqrt(2)
    y=np.array([1,1,-2,0])/np.sqrt(6)
    T=np.outer(z,z)-np.outer(y,y)
    base=action(T,np.array([2,2,2,0.]),a)/2
    slope=action(T,np.full(4,2.),a)/8-base/4
    print('a %.9f TT corner inverse intercept %.8f slope %.8f'%(a,base,slope))
    assert (slope<0)==(a>1/16)
    c=np.cos(2*np.pi*np.arange(12)/12)
    lag=np.mean(c/(base+slope*(2-2*c)))
    print('period 12 TT first-lag covariance %.10f'%lag)
    assert (lag<0)==(a>1/16)
def response(Q,T,a):
    assert np.linalg.norm(T@Q)<1e-9
    d=D(Q,a);r=np.diag(d**.5);u=r@T@r
    H=-2*r@(u-np.eye(4)*np.trace(u)/2)@r/(d.prod()*np.sum(Q*Q/d))
    for i in range(4):
        for j in range(i,4):
            X=np.zeros((4,4));X[i,j]=X[j,i]=1
            assert abs((action(H+X,Q,a)-action(H-X,Q,a))/16+np.sum(T*X)/2)<1e-9
    return H[3,3]/2,(Q@Q)*np.trace(H)-Q@H@Q
def energy(l):return 2*np.arcsinh(np.sqrt(l)/2)
def wave(p,a):
    Q=q(p)
    R=np.sum(Q*Q/D(Q,a))
    return energy(R/(1-a*R))
def em(p):
    M=photon(np.r_[q(p),0.],True)[:3,:3].real
    W=photon(np.r_[q(p),1.],True)[:3,:3].real-M
    return energy(eigh(M,W,eigvals_only=True)[1:])
def carrier(p):
    return np.sqrt(on(p,True)[3].imag**2-on(np.zeros(3),True)[3].imag**2)
for a in [0,1/12]:
    tests(a)
    Q=q(np.array([1.,2.,3.,0.])*.15)
    for T in [np.diag([0.,0.,0.,1.]),np.eye(4)-np.outer(Q,Q)/(Q@Q)]:
        print('static source trace %.0f lapse %.7f R %.7f'%(T.trace(),*response(Q,T,a)))
print('ray p nearest gravity-improved photon-low photon-high scalar-gap-subtracted (E/p), split ratio')
for ray in [[1,1,0],[1,2,3]]:
    s=0
    for p in [.4,.2,.1,.05]:
        k=p*np.array(ray)/np.linalg.norm(ray)
        u,v=em(k)/p
        b=v-u
        print(''.join(map(str,ray)),p,*('%.10f'%x for x in [wave(k,0)/p,wave(k,1/12)/p,u,v,carrier(k)/p]),'%.4f'%(s/b))
        if p==.1:assert abs(s/b/16-1)<.05
        s=b
