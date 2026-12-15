import numpy as np
from scipy.sparse import csr_matrix
from scipy.linalg import solve_triangular
from math import pi
rng=np.random.default_rng(173379)
fault=np.random.default_rng(173380)
c=pi/24
tol=1e-8

def reach(links):
    # Without a sorted label list. Every row lists predecessors.
    past=links.copy()
    need=links.sum(axis=1)
    todo=list(np.flatnonzero(need==0))
    cnt=0
    future=links.T.copy()
    while todo:
        v=todo.pop()
        cnt+=1
        rows=np.flatnonzero(future[v])
        past[rows]|=past[v]
        need[rows]-=1
        todo.extend(rows[need[rows]==0])
    return past if cnt==len(links) else None

def read(P,marks):
    x,y,a,b=marks
    n=(P[b]&P[:,a]).sum()-sum(int(P[b,i] and P[i,a]) for i in (x,y))
    pre=np.flatnonzero(P[x]&P[y])
    post=np.flatnonzero(P[:,x]&P[:,y])
    low=[i for i in pre if max((P[:,i]&P[j]).sum() for j in (x,y))<=1]
    high=[i for i in post if max((P[i]&P[:,j]).sum() for j in (x,y))<=1]
    counts=[(P[post]&P[:,i]).sum(axis=1).min() for i in low]
    counts += [(P[:,pre]&P[i,:,None]).sum(axis=0).min() for i in high]
    return n,len(counts),np.mean((np.array(counts)/c)**.25) if counts else -1

def experiment(T,d,idx,base):
    f=np.vstack([base,[0,-d/2,0,0],[0,d/2,0,0],[-T/3,0,0,0],[T/3,0,0,0]])
    n=len(f)
    perm=f[:,0].argsort()
    marks=perm.argsort()[-4:]
    f=f[perm]
    dt=f[:,0,None]-f[None,:,0]
    P=(dt>0)&(dt**2>sum((f[:,j,None]-f[None,:,j])**2 for j in (1,2,3)))
    M=P.astype(float)
    L=P&(M@M==0)
    H=L.astype(float)
    Z=csr_matrix(H)
    shuffle=rng.permutation(n)
    labels=shuffle.argsort()[marks]
    mat=np.ix_(shuffle,shuffle)
    true=P[mat]
    links=L[mat]
    row=[T,d,idx,n,L.sum()]
    for b in [0,np.sqrt(2)/10,.25]:
        K=solve_triangular(np.eye(n)+b*H,H,lower=True,unit_diagonal=True,check_finite=False) if b else H
        assert np.max(np.abs(K+b*(Z@K)-H)) < tol/10
        D=(K-K.T)[mat]
        guessed=(np.abs(D-1)<tol)
        recovered=reach(guessed)
        if not b:
            assert np.array_equal(recovered,true)
            row.extend(read(recovered,labels))
            eps=np.triu(fault.normal(0,.15,(n,n)),1)
            noisy=(D+eps-eps.T)>.5
            row.extend([(noisy&~links).sum(),(links&~noisy).sum(),int(np.array_equal(reach(noisy),true))])
        else:
            row.extend([(guessed!=links).sum(),int(np.array_equal(recovered,true)),int(recovered is None)])
    print(*[f'{i:.9f}' if isinstance(i,float) else i for i in row], flush=True)

print("T d trial n L Ntime anchors estimate fp fn noiseOK algWrong algOK algCycle ratWrong ratOK ratCycle")
for T in [8,10]:
    for idx in range(16):
        n=rng.poisson(c*T**4)
        base=[]
        while len(base)<n:
            pts=rng.uniform(-T/2,T/2,(8*n,4))
            base.extend(pts[np.abs(pts[:,0])+np.linalg.norm(pts[:,1:],axis=1)<T/2])
        for d in [2,4]:
            experiment(T,d,idx,np.vstack([base[:n],[-T/2,0,0,0],[T/2,0,0,0]]))
