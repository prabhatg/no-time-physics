"""SJ split-host moment with region and domain varied separately."""
import numpy as np
from scipy.special import k0
from scipy.linalg import solve_triangular
from math import pi
def trial(n,m,rng):
    u=np.sort(rng.random(n));v=rng.random(n)
    C=np.triu(v[:,None]<v,1).astype(float)
    K=solve_triangular(np.eye(n)+m*m/(2*n)*C,.5*C)
    D=K-K.T
    e,Q=np.linalg.eigh(D.T@D)
    W=(Q*np.sqrt(e.clip(0)))@Q.T/2
    t=(u+v-1)/np.sqrt(2);x=(u-v)/np.sqrt(2)
    # Same two spacelike packets as 328, plus two wider or shifted comparisons.
    rows=[]
    for center,h in [(.11,.05),(.19,.085),(.235,.11)]:
        A=[];B=[]
        for side in [-1,1]:
            dx=x-side*center
            z=np.flatnonzero((abs(t)<h)&(abs(dx)<h))
            assert len(z)>=4
            wt=np.exp(-(t[z]**2+dx[z]**2)/(.5*h*h))
            R=np.c_[t[z],dx[z],np.ones(len(z))]
            L=np.linalg.pinv(R*wt[:,None])*wt
            L[2]*=m
            assert abs(L@R-np.diag([1,1,m])).max()<1e-10
            A.append(z);B.append(L)
        l,r=A;F,G=B
        s=m*np.sqrt((x[l,None]-x[r])**2-(t[l,None]-t[r])**2)
        ref=F@(k0(s)/(2*pi))@G.T
        sj=F@W[np.ix_(l,r)]@G.T
        rows.append(np.array([ref,sj]))
    return rows
def score(A):
    P=np.array([1,1,-1.]);Q=np.outer(P,P)/2
    # Tensor inner product for spatial cross-covariance, not a variance.
    own=np.sum(A*A*Q,axis=(-1,-2))
    n=len(A)
    cross=np.sum(A.sum(0)**2*Q,axis=(-1,-2))
    U=(cross-own.sum(0))/(n*(n-1))
    return np.array([own.mean(0),U,own.mean(0)-U])
def evaluate(B):
    n=len(B)
    v=score(B)
    se=np.std([score(np.delete(B,i,0)) for i in range(n)],axis=0)*np.sqrt(n-1)
    print('same, cross and difference. Reference then SJ')
    for a,s in zip(v,se):print(*a,'SE',*s)
rng=np.random.default_rng(32904)
for n in [1600,3000]:
    Y=np.array([trial(n,8,rng) for i in range(8)])
    np.savetxt('hosts%d.dat'%n,Y.reshape(8,-1),fmt='%.14g')
    for i in range(3):
        print(n,i,flush=True)
        evaluate(Y[:,i])
