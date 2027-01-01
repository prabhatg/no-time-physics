"""Uniform flux on a magnetic cell, units qB times pitch squared over hbar."""
from math import pi,sqrt
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from importlib import import_module
ret=import_module("return")
def harper(N,flat=False,twist=0,drive=False):
    # Upper beta block of Q^2, Q_{+-} = sigma dot s - i W.
    k=2*pi/N
    T=np.roll(np.eye(N,dtype=complex),-1,axis=0)
    T[-1,0]=np.exp(1j*twist)
    phi=k*np.arange(N)+twist/N
    S=(T-T.conj().T)/(2j)
    D=np.diag(np.sin(phi))
    W=2*np.eye(N)-.5*(T+T.conj().T)-np.diag(np.cos(phi))
    if flat: W=W@W/4
    Q=np.kron(ret.x,S)+np.kron(ret.y,D)-1j*np.kron(ret.I,W)
    if not drive: return eigh(Q@Q.conj().T,eigvals_only=True,subset_by_index=[0,4])
    L,V=eigh(Q@Q.conj().T,subset_by_index=[0,2])
    # Exact reconstruction of all 37 spinors. Apply U on 4 x N matrices.
    def apply(psi,j):
        if j<3:return ret.G@psi
        if j==3:
            return ret.al[0]@psi@S.T-ret.G@psi@(0.5*(T+T.conj().T)).T
        if j==4:
            return ret.al[1]@psi*np.sin(phi)-ret.G@psi*np.cos(phi)
        return -ret.G@psi
    def leg(v,l):
        r=.05
        def root(e):
            s,f,_=ret.red(e,r)
            return e-s-sqrt(.25+f*f*l)
        E=brentq(root,0,.6,xtol=1.e-15)
        sig,f,_=ret.red(E,r)
        p=np.hstack((v,(Q.conj().T@v)*(f/(E-sig+.5)))).reshape(4,N)
        rec=[p]
        for s in (-1,1):
            R=np.linalg.inv(np.eye(3)*(E-s)-r*(np.eye(3,k=1)+np.eye(3,k=-1)))
            for j in range(6):
                u=apply(p,j)
                for row in R:
                    rec.append(r*(row[0]*p+s*row[2]*u))
        z=np.array(rec)
        return z/np.linalg.norm(z)
    a,b,c=[leg(v,l) for v,l in zip(V.T,L)]
    def strength(u):
        assert abs(np.vdot(a,u))<1e-10
        coord=(np.arange(N)+N//2)%N-N//2
        return abs(np.vdot(a,u*coord))**2
    print('x-dipole strengths',N,'%.8f %.8f'%(strength(b),strength(c)))
    assert min(strength(b),strength(c))>1

def ratio(e):
    return (e[2]-e[1])/((e[2]+e[1])/2-e[0])
for N in [32,64,128,152,256,384]:
    k=2*pi/N
    e=harper(N)
    s=ratio(e)
    flat=ratio(harper(N,True))
    print('N',N,'k %.8f root-offset %.9f levels %.9f %.9f frac %.9f scaled %.8f flat %.9g'%(k,e[0],e[1],e[2],s,s/sqrt(2*k),flat))
    assert abs(s/sqrt(2*k)-1)<.08
    if N==152: assert abs(s-ratio(harper(N,twist=.83)))<1e-10
# 149 GHz reference to set field scale; compare to one flux per integer cell
nu=149.e9
obs=173.e6/nu
ratioE=4.135667696e-15*nu/511003.1
print('trap energy fraction %.9g anomaly ratio %.10g'%(ratioE,obs))
for r in [.01,.025,.05]:
    b=brentq(lambda E:E-ret.red(E,r)[0]-.5,0,.5)
    _,f,d=ret.red(b,r)
    h=f**2/(1-d)
    k=b*ratioE/(2*h)
    print('r',r,'implied k %.9g flux period %.9g'%(k,2*pi/k))
    if k<.1:
        for n in [int(2*pi/k),int(2*pi/k)+1]:
            e=harper(n)
            def energy(L):
                def func(E):
                    S,f,_=ret.red(E,r)
                    return E-S-sqrt(.25+f*f*L)
                return brentq(func,0,.6,xtol=1.e-15)
            energyLevels=list(map(energy,e[:3]))
            print('N',n,'center GHz %.5f anomaly GHz %.5f ratio %.7f'%(nu/1e9*((e[1]+e[2])/2-e[0])/(2*k),nu/1e9*(e[2]-e[1])/(2*k),ratio(e)))
            assert abs(ratio(energyLevels)-ratio(e))<5e-6
            assert (e[2]-e[1])/(2*k)>100*obs

harper(150,drive=True)
