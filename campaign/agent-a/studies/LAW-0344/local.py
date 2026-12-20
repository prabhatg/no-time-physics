"""Independent finite slab calculation. No sampling or cluster simulation."""
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
from math import pi, sqrt, sin, cos
np.set_printoptions(precision=11)

def fmt(*x): return ' '.join('%.10g'%v for v in x)
h=.25
def a(t):
    u=np.clip(t/h,0.,1.)
    return 1+u**3*(10+u*(-15+6*u))
def smooth(k,tol):
    def rhs(t,v):
        M=v[:4].reshape(2,2)
        A=a(t)
        U=np.array([[0,1],[-k*k-A*A,0]])@M
        return np.r_[U.ravel(),(A*A*np.outer(M[0],M[0])).ravel()]
    sol=solve_ivp(rhs,(0,h),np.r_[np.eye(2).ravel(),np.zeros(4)],method='DOP853',
                   rtol=tol,atol=tol*.02,dense_output=True)
    assert sol.success
    v=sol.y[:,-1]
    return v[:4].reshape(2,2),v[4:].reshape(2,2),sol
def gram(w,t):
    return np.array([[t/2+sin(2*w*t)/(4*w),sin(w*t)**2/(2*w*w)],
                     [sin(w*t)**2/(2*w*w),(t/2-sin(2*w*t)/(4*w))/w**2]])
def state(Q):
    S=.5*sqrt(np.linalg.det(Q))*np.linalg.inv(Q)
    assert abs(np.linalg.det(S)-.25)<1e-12
    return S
def number(S,w):
    return (w*w*S[0,0]+S[1,1])/(2*w)-.5
def rows(w,t):
    return np.stack([np.cos(w*t),np.sin(w*t)/w],axis=-1)
def positive(A):
    d,V=np.linalg.eigh(A)
    return (V*np.maximum(d,0))@V.T.conj()
def celltest(N,w,v,sol,M,S):
    # Orthogonal projection on physical-volume cell indicators.
    T=2*pi
    def segment(left,right,n,f):
        b=np.linspace(left,right,n+1)
        z,q=leggauss(20)
        l=(right-left)/(2*n)
        t=b[:-1,None]+l*(z+1)
        av=a(t)
        wt=av**3*q*l
        source=np.sum(wt[...,None]*f(t),axis=1)
        return source/np.sqrt((av**4*q*l).sum(axis=1))[:,None]
    F=np.vstack([segment(-T,0,N,lambda t:rows(w,t)),
                 segment(0,h,4,lambda t:sol.sol(t.ravel())[:2].T.reshape(t.shape+(2,))),
                 segment(h,T+h,N,lambda t:rows(v,t-h)@M)])
    J=np.array([[0.,-1.],[1.,0.]])
    A=1j*F@J@F.T
    W=positive(A)
    Q=F.T@F
    s=state(Q)
    rel=np.linalg.norm(W-(F@s@F.T+A/2))/np.linalg.norm(W)
    assert rel<1e-10
    print('cells nplateau positive_reduction_rel qq_continuum_rel',N,fmt(rel,s[0,0]/S[0,0]-1))
for k in [0,1]:
    w=sqrt(k*k+1);v=sqrt(k*k+4)
    g1=sin(w*h)/w;g2=sin(2*w*h)/w
    c=g2/(2*g1)
    omega=sqrt(1-c*c)/abs(g1)
    V=.5*np.diag([1/omega,omega])
    assert abs(omega-w)<1e-10
    M,B,sol=smooth(k,5e-14)
    M2,B2,_=smooth(k,1e-11)
    out=M@V@M.T
    assert abs(np.linalg.det(out)-.25)<1e-11
    err=max(abs(number(M2@V@M2.T,v)-number(out,v)),np.max(abs(B2-B)))
    assert err<1e-8
    print('k frequency localQQ jumpN smoothN work thermalN integration_change',k,
          fmt(omega,V[0,0],number(V,v),number(out,v),v*(number(out,v)+.5)-w/2,number(3*out,v),err))
    for mode in ['jump','smooth']:
        trans,U,duration=(np.eye(2),np.zeros((2,2)),0) if mode=='jump' else (M,B,h)
        for n in [1,4,16,64]:
            T=2*pi*n
            baseline=state(gram(w,T+duration)-gram(w,-T))
            Q=-gram(w,-T)+U+4*trans.T@gram(v,T)@trans
            S=state(Q)
            rel=S[0,0]/baseline[0,0]-1
            mm=abs(rel)/(2+rel)
            print('slab k profile n baseQQ QQ QP PP rel minimax inN outN',k,mode,n,
                  fmt(baseline[0,0],S[0,0],S[0,1],S[1,1],rel,mm,number(S,w),number(trans@S@trans.T,v)))
            if mode=='smooth' and n==1:
                for cells in (32,64):
                    celltest(cells,w,v,sol,M,S)
            if mode=='smooth' and n==64 and k==0:
                assert abs(rel)>.05 and mm>.01 and number(out,v)>0
        R=np.diag([1.,1/w**2])+4*trans.T@np.diag([1.,1/v**2])@trans
        print('asymptote k profile QQ QP PP',k,mode,fmt(state(R)[0,0],state(R)[0,1],state(R)[1,1]))
# Same past discrete impulses, but distinct physical frequencies.
for j in (1,2):
    w=j*pi/h
    assert max(abs(sin(i*w*h)/w) for i in range(3))<1e-12
    print('alias j qvar',j,fmt(.5/w))
