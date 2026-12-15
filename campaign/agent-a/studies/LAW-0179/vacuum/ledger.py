import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import numpy as np
from scipy.special import exp1
from modal import spectrum
from math import pi
def old(L):
    a=4*np.sin(pi*np.arange(L)/L)**2
    d=a[:,None]+a[None,:]
    Q,P=np.zeros((2,L,L))
    z=np.zeros(3)
    E=np.zeros(3)
    for x in a:
        t=(x+d)/16
        g=np.sqrt(t*(1-t))
        w=2*np.arcsin(np.sqrt(t))
        f=np.stack([np.ones_like(t),1+t*(t-27/56),
                    np.divide(w,2*g,out=np.ones_like(t),where=g>0)])
        z+=np.sum(f*g,axis=(1,2))/L**3
        E+=np.sum(f*d*(1-np.cos(w)),axis=(1,2))/L**3
        v=np.divide(d,8*g*L,out=np.zeros_like(g),where=g>0)
        Q+=v
        P+=t*v
    # normal p covariance equals d/(32*g), i.e. Q/4, summed over x
    lam=Q[Q>0]/(16*pi)
    def coarse(m):return m.reshape(2,L//2,2,L//2).mean(axis=(0,2))
    n=np.sqrt(coarse(P)*(coarse(Q)-coarse(P)))-.5
    S=np.sum((1+n)*np.log1p(n)-n*np.log(n))
    W=2-6*exp1(lam).sum()/L**2
    assert z[2]>z[0]
    if L==128:
        assert np.max(np.abs(E[:2]-[3.5,3.5594308]))<1e-6 and abs(E[2]-5.5615)<.0001
        assert abs(S-472.44652)<.0001 and abs(W+18.78022)<.0001
    print('L',L,'old one step %.9f %.9f %.9f'%tuple(E))
    print('old vacuum %.9f %.9f %.9f'%tuple(z),'S %.8f W %.8f'%(S,W))
def full(k):
    # Direct 12-site oscillator matrix on all faces including uniform site directions
    b=np.kron(np.eye(3),np.roll(np.eye(4),-1,axis=0)-np.eye(4))
    d,U=np.linalg.eigh(2*b.T@b)
    M=(U*np.sqrt(d.clip(0)*(d>1e-9)))@U.T
    R=np.zeros((len(k),12,3),complex)
    t=np.exp(1j*k)
    for i in range(3):
        a,b0=(i+1)%3,(i+2)%3
        R[:,4*i,a]=1
        R[:,4*i+1,b0]=t[:,a]
        R[:,4*i+2,a]=-t[:,b0]
        R[:,4*i+3,b0]=-1
    K=M@b.T@(np.eye(12)-R@R.conj().transpose(0,2,1)/4)@b@M/2
    w2=np.linalg.eigvalsh(K)
    w2[w2<1e-9]=0
    return np.sqrt(w2).sum(axis=1)
def new(L):
    total=0
    n=L//2+1
    for start in range(0,n,4):
        idx=np.mgrid[start:min(n,start+4),0:n,0:n].reshape(3,-1).T
        k=idx*(2*pi/L)
        m=np.prod(1+((idx>0)&(idx<L//2)),axis=1)
        f,_=spectrum(k)
        assert np.all((f==0).sum(axis=1)==1+2*(idx==0).all(axis=1))
        v=f.sum(axis=1)+6
        if L==8:assert np.max(abs(v-full(k)))<1e-9
        total+=v@m/(2*L**3)
    print('new J units N=1,2,4,16,64',' '.join('%.9f'%(total+12*(N-1)) for N in (1,2,4,16,64)))
for L in [8,16,32,64,128]:
    old(L)
    new(L)
