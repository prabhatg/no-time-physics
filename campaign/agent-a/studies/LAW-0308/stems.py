from orders import *
import numpy as np
from scipy.optimize import least_squares
from scipy.linalg import qr
from fractions import Fraction as F
@lru_cache(None)
def stems(p,k):
    s=set()
    for i in range(1,min(len(p),k)+1):
        for g in combinations(range(len(p)),i):
            m=sum(1<<j for j in g)
            if all(p[j]&~m==0 for j in g):s.add(canon[i][induced(p,g)])
    return s or {()}
def arrays(n,k):
    labels=list(multiplicity[n])
    keys=sorted(set().union(*(stems(p,k) for p in labels)))
    return np.array([[int(x in stems(p,k)) for x in keys] for p in labels])
def step(n):
    idx={q:i for i,q in enumerate(multiplicity[n+1])}
    M=np.zeros((len(multiplicity[n]),len(idx)),dtype=int)
    for i,p in enumerate(multiplicity[n]):
        for q in children(p):M[i,idx[canon[n+1][q]]]+=1
    return M
def norm(A):return A/np.linalg.norm(A,axis=1)[:,None]
def errs(A,T):
    V=norm(A)
    i,j=np.triu_indices(len(A),1)
    return (V@V.T-T)[i,j]
def problem(k,signs=None):
    n=max(k,3)
    H=arrays(n,k);M=step(n-1);V=arrays(n-1,k);G=norm(V)@norm(V).T
    if signs is None:signs=np.ones(len(M))
    def residual(x):
        B=(M*x)@H
        z=errs(B*signs[:,None],G)
        if n==4:
            C=(step(2)*(np.linalg.norm(B,axis=1)*signs))@norm(V)
            z=np.r_[np.delete(z,8),errs(C,np.array([[1,.5],[.5,1]]))]
        return z
    return residual
if __name__=='__main__':
    for k in [2,3,4]:
        rng=np.random.default_rng(308000+k)
        n=max(k,3);R=len(multiplicity[n])
        for j in range(1):
            signs=np.ones(len(multiplicity[n-1])) if j<25 else rng.choice([-1,1],len(multiplicity[n-1]))
            fun=problem(k,signs)
            out=least_squares(fun,rng.normal(size=R),gtol=1e-13,ftol=1e-13,xtol=1e-13,max_nfev=500)
            err=max(abs(out.fun));pick=qr(out.jac,pivoting=True)[2][:len(out.fun)]
            cond=np.linalg.cond(out.jac[:,pick])
            if err<1e-9 and min(abs(out.x))>1e-4 and cond<1e5:
                print('success',k,j,'%.2g %.2g'%(err,cond),flush=True)
                import json
                open('solution%d.json'%k,'w').write(json.dumps(dict(k=k,trial=j,x=out.x.tolist(),signs=signs.tolist(),pick=pick.tolist()))+'\n')
                break
            if j%5==0:print('fail',k,j,err,cond,min(abs(out.x)),flush=True)
