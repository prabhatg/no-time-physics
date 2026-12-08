"""Gauge-fixed multi-link color ring. Local Gauss constraints are kept in the basis."""
from functools import lru_cache
import numpy as np
from scipy.linalg import block_diag,eigh,eigh_tridiagonal
from color import basis

@lru_cache(None)
def pinned(degree,L,K):
    a=basis(degree)
    h0=static_H(degree,L,K,0)
    # Gauge scalars have no open color matrix (Wilson exponent m=0).
    scalar=[i for i,(_,_,m) in enumerate(a['labels']) if m==0]
    S=np.linalg.qr(np.linalg.inv(a['R'])[:,scalar])[0]
    ev,U=eigh(S.conj().T@h0@S)
    v=S@U[:,0]
    w=np.vdot(v,a['loop']@v)/3
    return ev[0],v,w

@lru_cache(None)
def static_H(degree,L,K,x):
    a=basis(degree)
    # B28 e0 = (3/8)2Q, e1 = (3/8)(Q+Q'). Counts are L-x and x.
    return ((L/2-x)*a['e0']+x*a['e1']-K*(a['loop']+a['loop'].conj().T)/2)

class Ring:
    def __init__(self,degree,L,K,J,phi):
        a=basis(degree); self.N=a['n']; self.L=L
        self.h=block_diag(*[static_H(degree,L,K,x) for x in range(L)])
        for x in range(L-1):
            i,j=self.port(x),self.port(x+1)
            self.h[i,j]=self.h[j,i]=-J*np.eye(self.N)
        chord=-J*np.exp(1j*phi)*a['transport']
        self.h[self.port(L-1),self.port(0)]=chord
        self.h[self.port(0),self.port(L-1)]=chord.conj().T
        ev,v,self.wilson=pinned(degree,L,K)
        self.v=np.zeros(L*self.N,complex)
        self.v[self.port(0)]=v

    def port(self,x):
        return slice(self.N*x,self.N*(x+1))

    def powers(self,n):
        p=[self.v]
        for _ in range(n):
            p.append(self.h@p[-1])
        return p

    def spectrum(self):
        ev,U=eigh(self.h)
        return ev,abs(U.conj().T@self.v)**2

def lines(e,w):
    # Combine degenerate orthogonal final states before thresholding line weight.
    out=[]
    for energy,wt in zip(e,w):
        if out and abs(energy-out[-1][0])<1e-8:
            out[-1][1]+=wt
        else:
            out.append([energy,wt])
    bright=[(v,m) for v,m in out if m>.005]
    if len(bright)<2:
        raise ValueError("fewer than two registered bright lines")
    return bright[:2]

def krylov_lines(h,v):
    """Lanczos with complete repeated reorthogonalization, starting at the measured state."""
    V=np.zeros_like(h)
    v=v.copy()
    diag=[]; off=[]
    for i in range(len(h)):
        V[:,i]=v
        y=h@v
        diag.append(np.vdot(v,y).real)
        qi=V[:,:i+1]
        for _ in range(2):
            y-=qi@(qi.conj().T@y)
        beta=np.linalg.norm(y)
        if beta<1e-11 or i==len(h)-1:
            break
        off.append(beta)
        v=y/beta
    e,U=eigh_tridiagonal(diag,off)
    return lines(e,abs(U[0])**2)

def string_rival(L,J):
    h=np.diag([.5*min(x,L-x) for x in range(L)])
    for x in range(L):
        h[x,(x+1)%L]=h[(x+1)%L,x]=-J
    e,U=eigh(h)
    return lines(e,abs(U[0])**2)
