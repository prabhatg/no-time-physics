from seek import *
import json,gzip
from scipy.linalg import solve_triangular
from shared import covers,phase
n,k=map(int,sys.argv[1:3])
X,h,rows,L=data(n,k)
links=covers(get(4,n,0)[1])
def paths(f):
    return solve_triangular(np.eye(n)-links*np.exp(1j*f),np.eye(n),unit_diagonal=True)
T=paths(phase(X/1e7))/np.maximum(paths(0).real,1)
for i,(j,idx,M,F,u) in enumerate(rows):
    z=T[idx,j]
    A=M/z.conj()[:,None]
    rows[i]=j,idx,A,F,np.linalg.qr(A)[0]
    L[2*i:2*i+2]*=np.repeat(T[:,j],2)
def P(H):
    Z=np.zeros_like(H)
    for i,(_,idx,M,F,u) in enumerate(rows):
        ix=np.s_[2*i:2*i+2,(idx[:,None]*2+np.arange(2)).ravel()]
        R=H[ix].reshape(2,-1,2).transpose(0,2,1).reshape(4,-1)
        Z[ix]=(R-(R@u.conj())@u.T).reshape(2,2,-1).transpose(0,2,1).reshape(2,-1)
    return Z
a=float(sys.argv[3]);L=L-P(L)
y=z=L.astype(np.complex64)
for t in range(int(sys.argv[4])):
    if t in (440,680,940,1200,1580,2100,3200):z=y+.08*(z-y)
    R=2*y-z
    w,U=np.linalg.eigh(R@R.conj().T)
    s=np.sqrt(w.clip(0)); v=s>a
    E=U[:,v]
    g=(E*(1-a/s[v]))@(E.conj().T@R)
    z=1.88*(y-g)-.88*z
    y=(y-1.88*P(g)).astype(np.complex64)
    if t%20==19:
        y=(L+P(y-L)).astype(np.complex64)
        b=np.linalg.eigvalsh(y@y.conj().T)[-1]**.5
        print(t,b,s[-1],sum(v),flush=True)
        if b<.999987:
            y=L+P(y-L)
            for i,(j,idx,M,F,u) in enumerate(rows):
                ix=np.s_[2*i:2*i+2,(idx[:,None]*2+np.arange(2)).ravel()]
                y[ix]/=np.repeat(T[idx,j],2)
                rows[i]=(j,idx,np.c_[np.full(len(idx),Q),X[idx]-X[j]],F,u)
            save(sys.argv[5]+'/only%d_%d.json'%(n,k),n,k,X,h,rows,y)
            break
