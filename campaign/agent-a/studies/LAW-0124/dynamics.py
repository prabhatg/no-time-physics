"""Compare the full bit graph to spin compression. Preserve spectral degeneracies."""
from shells import *
import numpy as np
from scipy.linalg import eigh, expm,block_diag
from functools import lru_cache
GRID=(0,1,3,9,27,81)
def close(a,b=0,tol=1e-9):
    err=np.max(abs(np.asarray(a)-b))
    assert err<tol,(a,b,err)
    return err

def half(g,full):
    if full:
        H=np.zeros((128,128))
        for i in range(128):
            for j in range(7):H[i,i^(1<<j)]=-1 if j<4 else -float(g)
        return H
    def spin(n):
        u=-np.sqrt(np.arange(1,n+1)*np.arange(n,0,-1))
        return np.diag(u,1)+np.diag(u,-1)
    return np.kron(spin(4),np.eye(4))+float(g)*np.kron(np.eye(5),spin(3))

def pair(g,k=1,offset=0,full=False):
    H=half(g,full);D=len(H)
    B=block_diag(H,H+offset*np.eye(D))
    B[D-1,-1]=B[-1,D-1]=-k
    return B

class Modes:
    def __init__(self,H,adj=False):
        self.H=H;self.D=len(H)//2
        E,V=eigh(H,driver='evd');self.E=E;self.V=V
        # compressed adjacent is symmetric over all flips of the first bank
        self.init=np.eye(len(H))[0]
        if adj:self.init=(self.init+np.eye(len(H))[4])/np.sqrt(2)
        self.w=V.T@self.init
        self.amplitudes=V*self.w
    def vec(self,t):
        return self.amplitudes@np.exp(-1j*t*self.E)
    def right(self,t):return self.vec(t)[self.D:]
    def pinched(self,eps=1e-10):
        idx=np.r_[0,1+np.flatnonzero(np.diff(self.E)>eps)]
        return np.sum(np.add.reduceat(self.amplitudes[self.D:],idx,axis=1)**2)
    def mean(self,t):
        B=self.amplitudes[self.D:]
        return np.sum((B.T@B)*np.sinc((self.E[:,None]-self.E)*t/np.pi))

def run():
    rows=[];grid=[];near=[]
    for g,k in product([F(1),F(2),F(201,100),F(3,2)],[1,.25,0]):
        M=Modes(pair(g,k,full=True));C=Modes(pair(g,k))
        pred=float(shells(4,3,g)[0]/2) if k else 0
        err=max(close(L.pinched(e),pred,1e-7) for L in (M,C) for e in (1e-9,1e-10,1e-11))
        rows.append(dict(g=g,k=k,expected=pred,full=M.pinched(),compressed=C.pinched(),worst=err))
        for t in GRID:
            u=M.vec(t);v=C.vec(t)
            pr=abs(u[128:])**2
            E=close(sum(pr),sum(abs(v[20:])**2))
            E=max(E,close(u.conj()@u,1),close(u.conj()@M.H@u),close(v,expm(-1j*C.H*t)[:,0]))
            # sign memory active on bit 0 in L. All right records retained.
            act=sum(abs(u[1:128:2])**2)
            # reverse start on R, with the reciprocal initial payload
            rv=M.V@(np.exp(-1j*t*M.E)*M.V[128,:])
            E=max(E,close(sum(abs(rv[:128])**2),sum(pr)))
            E=max(E,close(M.V@(np.exp(-1j*t*M.E)*(M.V.T@u.conj())),M.init))
            grid.append(dict(g=g,k=k,t=t,blank=1-act-sum(pr),armed=act,settled=sum(pr),err=E))
    table('spectra',rows);table('transient',grid)
    # A dark launch entirely within L at g=2. Construct via two Walsh vectors.
    bits=np.arange(128)
    walsh=lambda mask: np.array([(-1)**int(x&mask).bit_count() for x in bits])/np.sqrt(128)
    dark=(walsh(3)+walsh(16))/np.sqrt(2)
    h=half(2,True);close(h@dark,-6*dark);close(dark[-1]);close(dark@dark,1)
    for d in (.1,.03,.01,.003,.001,.0003):
        H=half(2+d,False);P=np.zeros_like(H);P[-1,-1]=1
        A=Modes(pair(2+d));a,X=eigh(H-P);b,Y=eigh(H+P)
        i,j=np.argmin(abs(a)),np.argmin(abs(b))
        gap=abs(a[i]-b[j]);weight=X[0,i]*Y[0,j]*(X[:,i]@Y[:,j])
        near.append(dict(delta=d,centralGap=gap,scaledGap=gap/d**2,cosineWeight=weight,
            mean100=A.mean(100),mean1000=A.mean(1000),mean10000=A.mean(10000)))
    table('delay',near)
    print('full v exact',max(row['worst'] for row in rows),'dynamic',max(row['err'] for row in grid))
    print('dark state checked',near[2])
if __name__=='__main__':run()
