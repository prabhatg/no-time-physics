"""Signed finite-order states and nested entropy. Generator from LAW-0302."""
import numpy as np
from scipy.sparse import csr_matrix
import sys,ctypes as ct
from math import pi,log,sqrt
lib=ct.CDLL(sys.argv[1])
f=lib.links
f.argtypes=[ct.c_int,ct.c_void_p,ct.c_void_p]
f.restype=None
D=sqrt(6)/4
c=sqrt(6)/(2*pi)
U=.3440434108371
def sprinkle(r,n):
    a=r.random(n)**.25
    t=(1-a)*r.choice([-1.,1.],n)
    v=r.standard_normal((n,3))
    v*=((a*r.random(n)**(1/3))/np.linalg.norm(v,axis=1))[:,None]
    return np.column_stack([t,v])[np.argsort(t)].copy(order='C')
def order(x):
    n=len(x)
    b=np.zeros((n,n),dtype=np.uint8)
    f(n,x.ctypes.data,b.ctypes.data)
    if n<200:
        dt=x[:,None,0]-x[None,:,0]
        m=(dt>0)&(dt**2>np.sum((x[:,None,1:]-x[None,:,1:])**2,axis=2))
        a=m.astype(np.int32)
        assert np.array_equal(b==1,m&(a@a==0))
        assert np.array_equal(b==2,m&(a@a==1))
    return b
from scipy.linalg import eigh
from multiprocessing import Pool
from pathlib import Path
def entropy(J,H,p):
    e,V=eigh(1j*J)
    if p<1 or len(e)<2*p or e[-p]<1e-10:return None
    v=np.column_stack([V[:,:p],V[:,-p:]])
    d=np.r_[e[:p],e[-p:]]
    L=v.conj().T@H@v
    t=np.linalg.eigvals(L/d[:,None])
    assert np.max(abs(t.imag))<1e-7
    t=np.sort(t.real)
    assert abs(t+t[::-1]-1).max()<1e-6 and t[p]>=1-1e-7
    return float(sum(y*log(abs(y)) for y in t if abs(y)>1e-12))
def score(args):
    M,i,x,paths=args
    out=[]
    def put(*a):out.append(' '.join('%.10g'%v if isinstance(v,(float,np.floating)) else str(v) for v in a))
    n=len(x)
    R=(1.5*M/pi)**.25
    b=order(x)
    B=csr_matrix(3*(b==1)-4*(b==2),dtype=np.int64)
    v=np.ones(n,dtype=np.int64)
    powers=[];T=B
    for j in range(1,len(paths)):
        v=B@v
        assert v.sum()==paths[j]
        powers.append(T)
        T=B@T
    assert T.nnz==0 and paths[0]==n
    x*=R
    dt=x[:,0,None]-x[:,0]
    sp=sum((w[:,None]-w)**2 for w in x.T[1:])
    d=sp-dt**2
    mask=d>0
    radius=abs(x[:,0])+np.linalg.norm(x[:,1:],axis=1)
    k0=sqrt(1.510214644222)
    wave=np.exp(-.5*((4*x[:,0]/R)**2+9*np.sum(x[:,1:]**2,axis=1)/R**2))
    k=np.array([0.,.5,1.,1.23,1.5,2.])
    Z=wave[:,None]*np.exp(1j*x[:,1,None]*k)
    norm=wave@wave
    def probe(Y):
        return ((Z.conj()*(Y@Z)).sum(axis=0).real)/norm
    ref=[]
    for eps in [.2,.4]:
        YY=(1/(sp+(eps+1j*dt)**2)).real/(4*pi*pi)
        ref.extend([probe(YY),probe(YY)-1/(4*pi*pi*eps**2)])
    for r in [4,2,8]:
        # r²G converts to point kernel in ell units. Drop contact here.
        L=sum(((j==1)+c*U**j*(-1)**(j+1)/j)*r*r/(2*pi*sqrt(6)*r*r)**j*P for j,P in enumerate(powers,1)).toarray()
        J=L-L.T
        assert abs(J[mask]).max()==0
        e,V=eigh(1j*J,driver='evd')
        assert abs(e+e[::-1]).max()<1e-8
        def factor(p):
            Y=V[:,-p:]*np.sqrt(e[-p:])
            return Y@Y.conj().T
        W=factor(int((e>1e-11).sum()))
        err=abs(2*W.imag-J).max()
        assert err<1e-8
        put('state',M,i,r,n,err,e[-1],W.real.trace()/n)
        for s in [1,-1]:
            for lo in [1,2,3]:
                m=(s*d>lo**2)&(s*d<=(lo+1)**2)
                if m.any():put('space' if s>0 else 'time',M,i,r,lo,m.sum(),W.real[m].mean(),(1/(4*pi*pi*d[m])).mean())
        for row in zip(k,probe(W.real),probe(W.real)-np.diag(W.real)@(wave**2)/norm,*ref):
            put('wave',M,i,r,*row)
        for scale in [1,2,0]:
            def pairs(a):return round(2*(a*R*k0)**3/(9*pi))
            p=pairs(1)*scale
            H=factor(p) if scale else W
            A=2*H.imag
            leak=np.linalg.norm(A[mask])/np.linalg.norm(A)
            put('leak',M,i,r,scale,p,leak)
            for a in [.55,.70,.85]:
                ix=np.where(radius<a*R)[0]
                ids=np.ix_(ix,ix)
                q=pairs(a)*(scale or 1)
                S=entropy(A[ids],H[ids],q)
                area=4*pi*(a*R)**2
                put('entropy',M,i,r,scale,a,len(ix),p,q,area,S if S!=None else -1)
    return '\n'.join(out)
def jobs():
    for M,nruns in [(128,12),(512,12),(2048,6)]:
        rng=np.random.default_rng(302000+M)
        for i,line in enumerate(Path('signed%d.txt'%M).read_text().splitlines()[:nruns]):
            yield M,i,sprinkle(rng,rng.poisson(M)),list(map(int,line.split()))
if __name__=='__main__':
    with Pool(3) as pool:
        for res in pool.imap(score,jobs()):print(res,flush=True)
