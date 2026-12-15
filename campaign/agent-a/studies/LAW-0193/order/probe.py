"""Diagnostic low-mode comparison and exchange cost. No spectral thresholds accepted as exact."""
from shared import get, phase
from common import intervals
import numpy as np
from scipy.linalg import solve_triangular,eigh,norm
from scipy.special import comb
import csv,sys

def inverse(B):
    return solve_triangular(B,np.eye(len(B)),lower=False)

def thin(k,d,e):
    w=[1,-2,1] if d==2 else [1,-9,16,-8]
    return (2 if d==2 else 1)*e*sum(c*comb(k,i)*e**i*(1-e)**np.maximum(k-i,0) for i,c in enumerate(w))

def modes(G):
    K=1j*(G-G.conj().T)
    n=len(K)
    # Evaluate both tails, then rank by actual modulus.
    w,V=eigh(K,driver='evd')
    idx=np.argsort(-abs(w))
    U=V[:,idx[:20]]
    return K,U,abs(w[idx[19]]/w[idx[0]]),w[idx[0]],abs(w[idx[20]]/w[idx[19]])

def run(d,n,f):
    p,r=get(d,n,0);p=np.round(p,7)
    I=r.any(0)&r.any(1)
    M=(abs(p[:,0]-1)+norm(p[:,1:],axis=1)<=.6)
    k=intervals(r)
    C=r&(k==0)
    T=inverse(np.eye(n)-C*np.exp(1j*phase(p,f)))/np.maximum(inverse(np.eye(n)-C),1) if f else np.ones((n,n))
    old=modes((r if d==2 else C)*T)
    rng=np.random.default_rng([193,d,n])
    for v in [100,30,10,3]:
        B=T*thin(k,d,v/100)*r-np.eye(n)
        D=(B+B.conj().T)/2
        G=inverse(B)
        m=rng.integers(0,2,size=(n,n))*2-1
        ctl=D*(np.triu(m,1)+np.triu(m,1).T+np.eye(n))
        new=modes(G)
        for label,(K,U,span,w,sep) in [('old',old),('same',new)]:
            Y=D@U
            A=D@K
            def ratio(M,D,Y,s):
                return norm(Y[M])/s/(norm(D[M])/n**.5)
            a=ratio(M,D,Y,20**.5)
            b=ratio(M,ctl,ctl@U,20**.5)
            c=ratio(M,D,A,norm(K))
            # Exact diagonal projection is weaker than unshifted test. Numerical row fit.
            u=U[I]; z=Y[I]
            l=(np.conj(u)*z).real.sum(1)/np.maximum((abs(u)**2).sum(1),1e-300)
            proj=ratio(I,D,Y,20**.5)
            fit=norm(z-u*l[:,None])/20**.5/(norm(D[I])/n**.5)
            # Mode-compressed divergence insensitive to real diagonal shifts.
            out=u.conj()[:,:,None]*z[:,None,:]
            wedge=out-out.conj().transpose(0,2,1)
            wrel=norm(wedge.ravel())/(2*norm(out.ravel()))
            center=norm(U[M])**2/20
            values=[wrel,center,a,b,c,proj,fit,norm(u)**2/20,norm(A[I])**2/norm(A)**2,norm(A[M])**2/norm(A)**2,span,abs(w),sep,norm(G),norm(B@G-np.eye(n))/norm(G)]
            assert np.all(np.isfinite(values))
            yield [d,n,f,v,label,*[f'{s:.9g}' for s in values]]

if __name__=='__main__':
    with open(sys.argv[1],'w') as out:
        wr=csv.writer(out,lineterminator='\n')
        wr.writerow('d n field eps100 label wedge centerMass low random delta allInner fit interiorMass interiorDK2 centralDK2 span leading cutoffRatio normG inverseBackward'.split())
        for d in (2,4):
            for n in (128,256,512,1024):
                for f in (0,1.3):
                    wr.writerows(run(d,n,f));out.flush()
