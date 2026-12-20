"""Positive scalar cut, with pump loading and fixed-direction external source."""
from math import pi,exp,sqrt
from functools import lru_cache
import numpy as np
from scipy.optimize import root
from scipy.special import roots_legendre
from source import V,m,ml,mh,C,grid

p2=16*pi*pi
h=.1
k=exp(-1)*29/945/h
masses=np.array([[ml,ml],[ml,mh],[mh,mh]])
a,b=(masses**2).T
m0=np.array([np.log(x) if x==y else (x*np.log(x)-y*np.log(y))/(x-y)-1 for x,y in zip(a,b)])
def pump(z):
    # Stable transform of semicircle [0,12], physical below 0, outgoing near 4
    return 2/(6-z-1j*np.sqrt(z*(12-z)+0j))
pbase=.04/pump(4).imag
@lru_cache(None)
def nodes(n):
    t,w=roots_legendre(n)
    x=(1+np.sin(t*pi/2))/2
    d=x[:,None]*a+(1-x[:,None])*b
    return (w*pi/4*np.cos(t*pi/2), (x*(1-x))[:,None]/d)
def pol(z,n):
    w,Y=nodes(n)
    if z.real<=0:
        return -(w@np.log1p(-z*Y))/p2
    # analytic continuation near 4, HH stays closed
    d=(z+b[:2]-a[:2])/z
    r=np.sqrt(d*d-4*b[:2]/z)
    low,high=(d-r)/2,(d+r)/2
    assert min(low.real)>0 and max(high.real)<1
    def primitive(x,sign):
        return (1-x)*np.log(1-x)+x*(np.log(x)+1j*pi*sign)-1
    B=m0[:2]-np.log(z)-primitive(low,1)-primitive(high,-1)
    return np.r_[B,-w@np.log1p(-z*Y[:,2])]/p2

def response(factor,n,loaded=True):
    f=k*k*np.array([1,2*factor**2,1])
    def y(z):
        K=C(z)
        W=f*pol(z,n)
        # Schur reduction through charged directions only
        Q=K[:,1:4]*W
        return K+Q@np.linalg.solve(np.eye(3)-Q[1:4],K[1:4])
    gp=pbase*loaded
    def sigma(z):return h*h*y(z)[0,0]+gp*pump(z)
    bare=4+sigma(4).real
    def D(z):return bare-z-sigma(z)
    def R(z):
        K=y(z)
        return (K+h*h*np.outer(K[:,0],K[0,:])/D(z)).real
    def cuts(z):
        K=y(z)
        v=h*h*abs(K[0,1:4])**2*f*pol(z,n).imag
        assert abs(v.sum()-h*h*K[0,0].imag)<1e-13
        return v
    # Incoming unit flux in P. No direct P to pair interaction.
    def rates(z):
        t=gp*pump(z).imag
        val=4*t*cuts(z)[:2]/abs(D(z))**2
        assert abs(sum(val)+abs(1+2j*t/D(z))**2-1)<1e-11
        # Independent full inverse, including pair-pair background scattering
        U=np.zeros((13,3))
        U[0,0]=sqrt(t)
        U[1:,1:]=(m*V[1:3]).T*np.sqrt(f[:2]*pol(z,n).imag[:2])
        M=np.diag(np.r_[bare-z-gp*pump(z),m*m-z])
        M[0,1:]=M[1:,0]=-h*m*V[0]
        A=m*V[1:4]
        M[1:,1:]-=A.T@np.diag(f*pol(z,n))@A
        S=np.eye(3)+2j*U.T@np.linalg.solve(M,U)
        assert abs(S.T-S).max()<1e-11 and abs(S.conj().T@S-np.eye(3)).max()<1e-11
        assert abs(abs(S[1:,0])**2-val).max()<1e-11
        return np.r_[val,1-abs(S.diagonal())**2]
    return bare,D,R,cuts,rates

def measure(R,n):
    F=R(-4)[0,0]
    t,w=roots_legendre(n)
    theta=(1+t)*pi/4
    vals=np.array([R(-4*np.tan(x)**2)[0,0] for x in theta])
    G=w@((vals-F)/np.cos(2*theta))/4
    return np.array([2*F,G,exp(-4*G)])
def fmt(label,*v):print(label,*('%.10g'%x for x in v))
def run(name,scale,loaded,n):
    bare,D,R,cuts,rates=response(scale,n,loaded)
    assert D(0).real>0
    sol=root(lambda u:np.array([D(complex(*u)).real,D(complex(*u)).imag]),[4,-.04*loaded-1e-5],tol=1e-12)
    z=complex(*sol.x)
    assert abs(D(z))<1e-10 and z.imag<0
    Z=2e-5/(D(z-1e-5)-D(z+1e-5))
    cv=cuts(4)
    tree=h*h*abs(C(4)[0,1:4])**2*k*k*np.array([1,2*scale**2,1])*pol(4,n).imag
    H=measure(R,n)
    A=np.array([R(s) for s in [0,-2,-4]])
    S=8*(R(-4+1e-4)-R(-4-1e-4))/2e-4
    for x,y,sign in [(1,0,1),(0,1,-1),(.5,.5,0)]:
        def strained(e):return R(-4*x/(1+2*e)-4*y/(1-2*e))
        assert abs((strained(1e-5)-strained(-1e-5))/2e-5-sign*S).max()<1e-8
    E=[]
    if loaded:
        s,w=grid(n)
        E=w@np.array([rates(q) for q in s])
        closure=.5+(E[4]-E[3])/(2*E[2])
        assert abs(closure-E[1]/sum(E[:2]))<1e-9
        E=np.r_[E[:2],E[1]/sum(E[:2]),E[2:],closure]
    if n==256:
        fmt(name+' bare D0 pole_s Z',bare,D(0).real,z.real,z.imag,Z.real,Z.imag)
        fmt('LL mixed HH ImSigma, tree B and summed B at 4',*cv,tree[1]/sum(tree),cv[1]/sum(cv))
        if loaded:fmt('flat s incident LL mixed condB dP dL dM return_B',*E)
        fmt('work G visibility',*H)
        fmt('8Rprime_00,04,05',*S[0,[0,4,5]])
        for s,Q in zip([0,-2,-4],A):
            fmt('R '+str(s)+' upper',*Q[np.triu_indices(6)])
    return np.r_[bare,z.real,z.imag,Z.real,Z.imag,cv,H,S.ravel(),A.ravel(),E]
if __name__=='__main__':
    fmt('g/h pumpSquared Pi4 real imag',k,pbase,*pol(4,256).real,*pol(4,256).imag)
    assert abs(pol(4,256).imag-np.sqrt(np.maximum(0,(4-a-b)**2-4*a*b))/4/(16*pi)).max()<1e-13
    fmt('clamped W G V',*measure(C,256))
    for name,scale,loaded in [('unloaded',1,False),('primary',1,True),('double',2,True)]:
        lo=run(name,scale,loaded,128)
        hi=run(name,scale,loaded,256)
        assert abs(hi-lo).max()<1e-8
        fmt('resolution agreement below',1e-8)
