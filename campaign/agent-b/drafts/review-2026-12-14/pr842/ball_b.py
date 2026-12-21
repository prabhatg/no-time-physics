# Agent B: independent re-implementation of LAW-0398's infinite-wall s-wave scalar ball fit.
import numpy as np, scipy.linalg as la, scipy.optimize as so
def fit(n):
    M=n+1
    i=np.arange(1,M+1)
    # X_ij = (1/pi) sum_{k=|i-j|}^{i+j-1} 1/(2k+1)  (radial s-wave, no outer wall)
    H=np.concatenate([[0.0],np.cumsum(1.0/(2*np.arange(0,2*M+2)+1))])   # H[m]=sum_{k<m}1/(2k+1)
    I,J=np.meshgrid(i,i,indexing='ij')
    X=(H[I+J]-H[np.abs(I-J)])/np.pi
    # P = D X with D tridiagonal (2 on diagonal, -1 off), using q_0 = 0
    Xp=np.vstack([X[1:,:],np.zeros((1,M))])  # row i+1 (truncated at M: only needed for rows<=n)
    Xm=np.vstack([np.zeros((1,M)),X[:-1,:]])
    P=2*X-Xp-Xm
    X=X[:n,:n]; P=P[:n,:n]; P=(P+P.T)/2
    R=n+0.5; f=lambda r:(R*R-r*r)/(2*R)
    F=np.diag(f(np.arange(1,n+1)))
    ev=np.sqrt(np.clip(la.eigvals(X@P).real,0,None)); u=ev-0.5; u=u[u>1e-14]
    S=np.sum((1+u)*np.log(1+u)-u*np.log(u))
    L=np.zeros((n,n))
    for k in range(0,n):          # link between q_k and q_{k+1}, q_0 = 0
        w=f(k+0.5)
        if k>=1: L[k-1,k-1]+=w; L[k-1,k]-=w; L[k,k-1]-=w
        L[k,k]+=w
    def D(xi):
        V=L+np.eye(n)*(6*xi-1)/R
        Fh=np.sqrt(F); w2=la.eigvalsh(Fh@V@Fh)
        if w2.min()<=0: return np.inf
        om=np.sqrt(w2)
        return np.pi*np.trace(F@P+V@X)-np.sum(np.log(2*np.sinh(np.pi*om)))-S
    r=so.minimize_scalar(D,bounds=(0.06,0.4),method='bounded',options={'xatol':1e-10})
    return r.x,r.fun
for n in (8,16,32,64,128):
    x,d=fit(n); print("n %4d  xi_m %.9f  D_min %.3e"%(n,x,d))
