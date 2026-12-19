"""SJ restriction through paired real singular subspaces, order probes for review 704."""
import numpy as np
from scipy.linalg import eigh,solve_triangular
from scipy.special import xlogy
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.stats import t as student
import sys
pi=np.pi
def modes(D,n,k=None):
    # iD has paired eigenvalues. Retain both partners.
    if k is None:
        l,Q=eigh(-D@D,driver='evd')
    else:
        op=LinearOperator((n,n),lambda x:-D@(D@x),dtype=float)
        l,Q=eigsh(op,k=k,which='LA',tol=3e-13,v0=np.random.default_rng(31).normal(size=n))
    return np.sqrt(l.clip(0)),Q
def restrict(D,s,U,mask,threshold,rank=False):
    n=mask.sum()
    def cutoff(e,N):
        if rank:
            count=2*int(threshold[0]*N**threshold[1])
            assert count<len(e)
            return e>(e[-count]+e[-count-1])/2
        return e>=threshold*np.sqrt(N)/(4*pi)
    keep=cutoff(s,len(s) if rank else len(mask))
    V=U[:,keep];sig=s[keep]
    assert len(sig)%2==0
    B,R=np.linalg.qr(V[mask],mode='reduced')
    J=V.T@(D@V)
    delta=R@((J-J.T)/2)@R.T
    l,Z=modes(delta,len(delta))
    ok=cutoff(l,n)
    assert ok.sum()%2==0 and l[ok].min()>1e-10
    P=Z[:,ok];basis=B@P
    C=P.T@((R*sig)@R.T/2)@P
    D2=P.T@delta@P
    c,L=eigh(C)
    assert c.min()>0
    S=(L*np.sqrt(c))@L.T
    I=(L/np.sqrt(c))@L.T
    Y=I@D2@I
    d,A=eigh(1j*(Y-Y.T)/2)
    z=d[d>0]
    assert min(z)>1e-10 and max(z)<2+1e-7
    # W v = lambda iD v has eigenvalues 1/2 ± 1/z
    b=(1/z-.5).clip(0)
    ent=(xlogy(1+b,1+b)-xlogy(b,b)).sum()
    f=np.sign(d)*np.log1p(1/np.maximum(1/abs(d)-.5,1e-10))
    G=S@((-1j*(A*f))@A.T.conj()).real@I
    residual=np.linalg.norm(G@C+C@G.T)/np.linalg.norm(C)
    assert residual<1e-7
    return ent,basis,G,b,residual
def run(mR):
    rng=np.random.default_rng(33221);R=.5;m=mR/R
    rows=[]
    for n in (1000,2000,4000):
        for j in range(8):
            u=np.sort(rng.uniform(-1,1,n));v=rng.uniform(-1,1,n)
            B=np.tril(v[:,None]>v,-1).astype(float)*.5
            if m:
                B=solve_triangular(np.eye(n)+2*m*m/n*B,B,lower=True,unit_diagonal=True,check_finite=False)
            D=B.T-B
            k=int(np.sqrt(n)*5.5)//2*2
            s,U=modes(D,n,k)
            assert s[0]<np.sqrt(n)/(4*pi)
            mask=np.maximum(abs(u),abs(v))<R
            t=(u+v)[mask]/2;x=(u-v)[mask]/2
            mid=(abs(t)+abs(x))<.8*R
            X=np.c_[np.ones(len(t)),(x/R)**2,(t/R)**2]
            f=np.sin(m*t)/m if m else t
            target=pi*R*(1-(x/R)**2-(t/R)**2)*np.cos(m*t)
            for z in ([1,1.4] if m==0 else [1]):
                ent,P,G,b,res=restrict(D,s,U,mask,z)
                obs=P@(G@(P.T@f))
                co=np.linalg.lstsq(X[mid],obs[mid],rcond=None)[0]
                rms=np.linalg.norm((obs-target)[mid])/np.linalg.norm(target[mid])
                w=np.log1p(1/b.clip(1.e-10))
                i=abs(w-1).argmin()
                ratio=b[i]/(1+b[i])
                kms=abs(ratio-np.exp(-w[i]))
                rows.append([mR,z,n,j,mask.sum(),ent,*co,rms,np.sqrt(mask.mean()),w[i],ratio,kms,(b<1e-10).sum(),len(b),res])
        print('completed',mR,n,flush=True)
    np.savetxt('thermal%d.dat'%round(10*mR),rows,fmt='%.14g')
if __name__=='__main__':run(float(sys.argv[1]))
