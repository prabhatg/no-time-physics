"""Independent reconstruction using whole-layer solves and exact modular Krylov rank."""
from pathlib import Path
import sys,json
import numpy as np
from modular import product,reduce,p

def build(w,h):
    dx=-np.diff(np.eye(w+1),axis=0)
    dy=-np.diff(np.eye(h+1),axis=0)
    C=np.c_[np.kron(dy,np.eye(w)),-np.kron(np.eye(h),dx)]
    n,m=C.shape
    k=np.arange(m)
    H=np.block([[C.T,-np.diag((2+k%3)/4)],
                [np.zeros((m,n)),np.diag((4+(2*k+1)%5)/4)]])
    X=np.r_[0:m,m+n:2*m+n]
    Y=np.r_[m:m+n,2*m+n:3*m+n]
    A=np.zeros((3*m+n,3*m+n))
    A[np.ix_(X,Y)]=H
    A=A-A.T
    idx=np.arange(n)
    parity=(idx%w+idx//w)%2
    S=np.eye(len(A))
    for t in (2,0,1,0,2):
        cols=Y[n:] if t==2 else Y[:n][parity==t]
        L=np.zeros_like(A)
        L[:,cols]=A[:,cols]
        L=(L-L.T)/(128 if t==1 else 256)
        I=np.eye(len(A))
        S=np.linalg.solve(I-L,(I+L)@S)
    return A,X,Y,S

def check(row):
    w=row['width']
    A,X,Y,S=build(w,2)
    _,R,m,n=product(A,w,2,64)
    B=32*(R-R.T)%p
    v=B[:,0]
    M=-(B@B)%p
    krylov=[]
    for _ in Y:
        krylov.append(v)
        v=(M@v)%p
    rank=reduce(np.stack(krylov))[0]
    F=32*(S-S.T)
    U,f,_=np.linalg.svd(F[np.ix_(X,Y)],full_matrices=False)
    weights=f*(U[0]**2)/2
    weights/=weights.sum()
    top=np.argsort(weights)[-2:]
    ceiling=sum(weights[top])
    assert abs(ceiling-row['ceiling'])<1e-8
    def swap(indices):
        N=len(f)
        T=np.eye(2*N)
        for i in indices:
            T[[i,i+N]]=T[[i+N,i]]
        energy=np.tile(f,2)
        assert not (T*energy-energy[:,None]*T).any()
        assert np.array_equal(T.T@T,np.eye(2*N))
        src=np.r_[np.sqrt(weights),np.zeros(N)]
        return np.linalg.norm((T@src)[N:])**2
    best=swap(top)
    active=list(range(len(Y)))
    if w==7:
        # Analytic correction after scoring. Resolve the exactly dark direction
        # from dark.py by overlap, never with a fitted visibility threshold.
        dark=np.zeros(len(X))
        dark[[14,29,m+14,m+29]]=[-1,1,2,-2]
        idx=np.argmax(abs(U.T@dark))
        assert abs(abs(U[:,idx]@dark)-np.sqrt(10))<1e-10
        active.remove(idx)
    assert rank==len(active)
    all_lines=swap(active)
    assert abs(best-ceiling)<1e-10 and abs(all_lines-1)<1e-10
    print(w,rank,len(Y),row['lines'],row['ceiling'],best,all_lines,min(weights),
          min(abs(np.diff(f))))

if __name__=='__main__':
    for row in json.loads(Path(sys.argv[1]).read_text()):
        check(row)
