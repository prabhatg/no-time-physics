import sys
from shared import get,volume
import numpy as np
from scipy.linalg import qr
from flint import fmpz_mat
from math import lcm
from json import dump
Q=10**7
def data(n,k):
    p,r=get(4,n,0)
    X=np.rint(p*Q).astype('int64')
    h=round((volume(4)/n)**.25*Q)
    rows=[]
    L=np.zeros((2*(r.sum(0)>=k).sum(),2*n),complex)
    for j in np.where(r.sum(0)>=k)[0]:
        a=np.where(r[:,j])[0]
        M=np.c_[np.full(len(a),Q),X[a]-X[j]]
        T=np.array([[-Q,h,0,0,h],[0,0,h,-1j*h,0],[0,0,h,1j*h,0],[-Q,h,0,0,-h]])
        i=len(rows)*2
        L[i:i+2,(a[:,None]*2+np.arange(2)).ravel()]=(T@np.linalg.pinv(M)).reshape(2,2,-1).transpose(0,2,1).reshape(2,-1)
        rows.append((j,a,M,T,np.linalg.qr(M)[0]))
    return X,h,rows,L
def solve(n,k,it=160):
    X,h,rows,L=data(n,k)
    L0=L.copy()
    def project(H):
        Z=np.zeros_like(H)
        for b,(_,a,_,_,u) in enumerate(rows):
            ix=np.s_[2*b:2*b+2,(2*a[:,None]+np.arange(2)).ravel()]
            G=H[ix].reshape(2,-1,2).transpose(0,2,1).reshape(4,-1)
            Z[ix]=(G-(G@u)@u.T).reshape(2,2,-1).transpose(0,2,1).reshape(2,-1)
        return Z
    y=L
    best=100
    for t in range(it):
        w,U=np.linalg.eigh(y@y.conj().T)
        s=np.sqrt(w.clip(0))
        if t==0:start=s[-1]
        if s[-1]<best: best=s[-1]; result=y
        if s[-1]<.985:break
        v=s>.98
        E=U[:,v]
        g=(E*(1-.98/s[v]))@(E.conj().T@y)
        z=y-project(g)
        y=z+t/(t+3)*(z-L)
        L=z
    print(n,k,len(rows),'%.5f %.5f'%(start,best),t,flush=True)
    return X,h,rows,(y if it>500 else result),best
def save(file,n,k,X,h,rows,L):
    out=[]
    scale=10**8
    for b,(j,a,M,T,_) in enumerate(rows):
        A=L[2*b:2*b+2,(2*a[:,None]+np.arange(2)).ravel()].reshape(2,-1,2).transpose(0,2,1).reshape(4,-1)
        piv=qr(M.T,pivoting=True)[2][:5]
        left=fmpz_mat(M[piv].T.tolist())
        fields=[]
        for part in [np.real,np.imag]:
            B=np.rint(part(A)*scale).astype('int64')
            err=part(T).astype('int64')*scale-B@M
            corr=left.solve(fmpz_mat(err.T.tolist()))
            d=lcm(*(int(e.denominator) for e in corr.entries()))
            C=B.astype(object)*d
            for i,l in enumerate(piv):
                for u in range(4):C[u,l]+=int((corr[i,u]*d).numerator)
            fields.append([d*scale,C.tolist()])
        out.append([int(j),a.tolist(),fields])
    with open(file,'w') as f:dump([n,k,out],f)
if __name__=='__main__':
    for pair in sys.argv[2:]:
        n,k,it=map(int,pair.split(','))
        X,h,r,L,b=solve(n,k,it)
        if b<.99999:save(sys.argv[1]+'/case%d_%d.json'%(n,k),n,k,X,h,r,L)
