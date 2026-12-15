"""Find an affine stencil in the intersection of two norm balls."""
from seek import *
from shared import phase,covers
from scipy.linalg import solve_triangular
import json,gzip
def run(n,k,seed,target,cap,it):
    X,h,rows,L0=data(n,k)
    if seed!='-':
        N,K,C=json.load((gzip.open if seed.endswith('.gz') else open)(seed))
        assert n==N and k==K
        for i,(j,a,fields) in enumerate(C):
            L0[2*i:2*i+2]=0
            for u,(d,A) in zip([1,1j],fields):
                L0[2*i:2*i+2,(np.array(a)[:,None]*2+np.arange(2)).ravel()]+=u*(np.asarray(A,float)/d).reshape(2,2,-1).transpose(0,2,1).reshape(2,-1)
    links=covers(get(4,n,0)[1])
    def paths(f):
        return solve_triangular(np.eye(n)-links*np.exp(1j*f),np.eye(n),unit_diagonal=True)
    D=np.kron((paths(phase(X/1e7))/np.maximum(paths(0).real,1))[:,[j for j,*_ in rows]].T,np.ones((2,2)))
    def project(H):
        # Orthogonal projection onto the affine graph (L,D*L)
        Z=np.zeros_like(H)
        for b,(_,a,M,T,u) in enumerate(rows):
            e=(a[:,None]*2+np.arange(2)).ravel()
            ix=np.s_[2*b:2*b+2,e]
            G=H[ix].reshape(2,-1,2).transpose(0,2,1).reshape(4,-1)
            W=u.T/(1+abs(D[2*b,e[::2]])**2)
            Z[ix]=(G-(G@u)@np.linalg.solve(W@u,W)).reshape(2,2,-1).transpose(0,2,1).reshape(2,-1)
        return Z
    def clip(R):
        w,U=np.linalg.eigh(R@R.conj().T)
        s=np.sqrt(w.clip(0))
        v=s>target
        E=U[:,v]
        return (E*(1-target/s[v]))@(E.conj().T@R)
    y=L0.copy(); z=L0.copy(); w=D*L0
    for t in range(it+1):
        if t%10==0:
            norms=[np.linalg.eigvalsh(A@A.conj().T)[-1]**.5 for A in (y,y*D)]
            print(t,*norms,flush=True)
            if max(norms)<cap:
                save(sys.argv[1]+'/case%d_%d.json'%(n,k),n,k,X,h,rows,y)
                return
        g=clip(2*y-z)
        h1=clip(2*D*y-w)
        z=y-g
        w=D*y-h1
        y=y-project((g+D.conj()*h1)/(1+abs(D)**2))
    raise ValueError('inconclusive')
if __name__=='__main__':run(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],float(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7]))
