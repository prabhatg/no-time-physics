"""Pure compact transfer on connected rectangles, physical height basis."""
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
r=np.exp(-8*np.arcsinh(.05))
def run(P,M):
    n=np.arange(-M,M+1)
    h=np.stack(np.meshgrid(*([n]*P),indexing='ij'))
    A=abs(h).sum(axis=0)*2+abs(np.diff(h,axis=0)).sum(axis=0)+abs(h[0])+abs(h[-1])
    R=r**(A/2)
    z=n[:,None]-n[None,:]
    W=[r**abs(z),(r**abs(z-1)-r**abs(z+1))/2,
       (2*r**abs(z)-r**abs(z-2)-r**abs(z+2))/4]
    def apply(v,j=-1,s=1):
        t=v.reshape(R.shape)*R
        for i in range(P):
            t=np.tensordot(t,W[s if i==j else 0].T,axes=([0],[0]))
        return (t*R).ravel()
    H=LinearOperator((R.size,)*2,matvec=apply,dtype=float)
    k=min(2*P+5,R.size-1)
    e,U=eigsh(H,k=k,which='LA',v0=np.random.default_rng(181).standard_normal(R.size),tol=1.e-10)
    g=U[:,-1]
    e=e/e[-1]
    l=g@apply(g)
    a,b=apply(g,0)/l,apply(g,P-1)/l
    c=g@apply(g,0,2)/l
    A=U.T@a/np.sqrt(e)
    B=U.T@b/np.sqrt(e)
    assert abs(g@a)<1e-9
    w=-np.log(e)
    j=np.nonzero(abs(A)>1.e-6)[0][-1]
    t=.5
    ret=2*(A*np.sin(w*t))@B
    err=2*np.sqrt(max(c-A@A,0)*max(c-B@B,0))
    print(P,M,'gap %.9f weight %.8f C1end %.9f ret(.5) %.9f error %.9f'%(w[j],A[j]**2,a@b,ret,err))
for P in [1,2,3,4]:
    for M in ([2,4,6,9,12] if P<=2 else [2,4,6]):
        run(P,M)
