"""Fine staggered auxiliary tensor in coarse units. TT covariance normalized to unit numerator."""
import numpy as np
from vertices import coarse,bands,fine,leg
from math import pi
def lift(p,n):
    P=p+2*pi*n
    Q=2*fine(P)
    C=np.diag((-1.)**n*np.cos(P/4))
    assert np.linalg.norm(C@Q-coarse(p))<1e-12
    return Q,C
def curvature(H,Q):return (Q@Q)*np.trace(H)-Q@H@Q
def action(H,Q):
    return (Q@Q)*(np.sum(H*H)-np.trace(H)**2)-2*(H@Q)@(H@Q)+2*np.trace(H)*Q@H@Q
def response(p,T):
    q=coarse(p)
    assert np.linalg.norm(q@T)<1e-12
    H=np.zeros_like(T)
    for n in bands:
        Q,C=lift(p,n)
        S=C@T@C
        assert np.linalg.norm(Q@S)<1e-12
        h=-2*(S-np.eye(4)*np.trace(S)/2)/(Q@Q)
        assert abs(curvature(h,Q)-np.trace(S))<1e-12
        H+=C@h@C
    return H[3,3]/2,curvature(H,q)
def tt(Q,S):
    P=np.eye(3)-np.outer(Q,Q)/(Q@Q)
    return P@S@P-P*np.trace(P@S)/2
def channel(k,S):
    o=[]
    for n in bands[::2,:3]:
        Q,C=lift(k,n)
        T=tt(Q,C@S@C)
        x=Q@Q
        w=np.sum(T*T)
        o.append([x,w,4*np.arcsinh(np.sqrt(x)/4)])
    return np.array(o).T
def spectrum(k,S,N=12):
    x,z,E=channel(k,S)
    assert z[0]>0 and np.min(z)>=0
    p0=2*pi*np.arange(N)/N
    D=sum((z[:,None]/(x[:,None]+(4*np.sin((p0+2*pi*j)/4))**2)).sum(0) for j in (0,1))
    t=np.arange(N)[None,:]
    e=E[:,None]
    lag=((z[:,None]/(4*np.sinh(e/2)))*(np.exp(-e*t)+np.exp(-e*(N-t)))/(-np.expm1(-N*e))).sum(0)
    assert np.max(abs(np.fft.ifft(D)-lag))<1e-10
    H=np.fromfunction(lambda i,j:lag[i+j+1],(N//2,N//2),dtype=int)
    assert np.linalg.eigvalsh(H).min()>-1e-10
    return lag[1],z[0]/sum(z),E[0],E[1:].min()
def E(k):return np.arccosh(3.02/np.prod((2+np.cos(k))/3,axis=-1)-2)
def threshold(k,L):
    v=np.indices((L,)*3).reshape(3,-1).T*(2*pi/L)
    return np.min(E(v)+E(k-v))
def pol(k):
    s=coarse(k)
    x=np.cross(s,[0,0,1])
    x/=np.linalg.norm(x)
    y=np.cross(s,x)/np.linalg.norm(s)
    return (np.outer(x,x)-np.outer(y,y))/np.sqrt(2),(np.outer(x,y)+np.outer(y,x))/np.sqrt(2)
if __name__=='__main__':
    rng=np.random.default_rng(187)
    for p in rng.normal(size=(24,4)):
        for n in bands:
            Q,C=lift(p,n)
            u=rng.normal(size=4)
            H=rng.normal(size=(4,4));H+=H.T
            W=np.outer(Q,u)+np.outer(u,Q)
            A=np.outer(coarse(p),C@u)
            assert abs(action(W+H,Q)-action(H,Q))<1e-9
            assert np.max(abs(C@W@C-A-A.T))<1e-9
    print('Ward and restriction passed, 24 momenta x 16 bands')
    k=np.array([pi]*3)
    old=np.cos(2*pi*np.arange(12)/12)
    print('corner old lag %.10f'%(old/(12-(2-2*old)/3)).mean())
    for S in pol(k):
        print('corner new lag %.10f weight0 %.7f pole %.7f other %.7f'%spectrum(k,S))
    print('ray L norm E_ph=E_TT E_fold_min plus0 cross0 shear_c single_c pair_c E_pair')
    gap=E(np.zeros(3))
    for ray in [(1,0,0),(1,1,0),(1,2,3),(2,2,0)]:
        for L in (16,32,64):
            k=2*pi*np.array(ray)/16
            a,b=[spectrum(k,S) for S in pol(k)]
            p=np.linalg.norm(k)
            light=4*np.arcsinh(np.linalg.norm(np.sin(k/4)))
            assert abs(a[2]-light)+abs(b[2]-light)<1e-12
            pair=threshold(k,L)
            print(''.join(map(str,ray)),L,*('%.8f'%v for v in [p,light,a[3],a[1],b[1],light/p,
                     np.sqrt(E(k)**2-gap**2)/p,np.sqrt(pair**2-4*gap**2)/p,pair]))
    p=.15*np.array([1.,2.,3.,0.])
    q=coarse(p)
    for T in [np.diag([0.,0.,0.,1.]),np.eye(4)-np.outer(q,q)/(q@q)]:
        print('source trace %.0f lapse %.8f coarse curvature %.8f'%(T.trace(),*response(p,T)))
