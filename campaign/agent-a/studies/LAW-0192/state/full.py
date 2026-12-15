"""Exploratory SJ diagnostics. Unit entry on each oriented cover."""
from shared import get,covers
import numpy as np,csv,sys
from scipy.linalg import eigh,eigvalsh
regs=(.1,.03,.01)
def run(n):
    p,r=get(4,n,0)
    p=np.round(p,7)
    C=covers(r)
    p0=p[:,0]; ch=np.sin(3*p0+p[:,1])
    T=ch[None,:]-ch[:,None]
    def score(A):
        G=C*np.exp(1j*A)
        K=1j*(G-G.conj().T)
        s,U=eigh(K,driver='evd')
        H=U.conj().T@(G+G.conj().T)@U
        W=(U*s.clip(0))@U.conj().T
        # W_+^2 only at zero charge. At nonzero field pair W_+(A) W_+(-A).
        B=2*(W*(W-K).conj()).imag
        assert np.max(abs(B[~(r|r.T)]))<1e-10
        obs=[abs(s).sum(),np.linalg.norm(B[r]),np.linalg.norm(W[~(r|r.T|np.eye(n,dtype=bool))])]
        for d in regs:
            m=np.hypot(s,d)
            z=m**(-.5)
            t=eigvalsh(z[:,None]*H*z,driver='evd')
            obs += [np.log(m/2).sum()+.5*np.log1p(t*t).sum(),-np.arctan(t).sum()]
        return np.array(obs)
    base=score(0)
    print(n,'base',*base,flush=True)
    for name,i,j in [('E',0,1),('B',1,2)]:
        a,b=p.T[[i,j]]
        A=.5*(np.outer(a,b)-np.outer(b,a))
        for f in (.05,.025):
            hi,lo=score(f*A),score(-f*A)
            if f>0:
                gauge=np.max(abs(score(f*A+T)[3:]-hi[3:]))
                assert gauge<1e-8
            print(n,name,f,'rephase',gauge,'even',max(abs(hi-lo)),flush=True)
            curv=(hi+lo-2*base)/f**2
            for k,d in enumerate(regs):
                yield [n,name,f,d,*curv[:3],*curv[3+2*k:5+2*k]]
if __name__=='__main__':
    with open(sys.argv[1],'w') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow(['N','plane','step','reg','trace','pairNorm','spacelikeW','logAbs','phase'])
        for n in (128,256,512,1024):
            w.writerows(run(n));out.flush()
