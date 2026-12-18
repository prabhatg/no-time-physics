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
def log(*xs):print(*(format(x,'.10g') if isinstance(x,(np.floating,float)) else x for x in xs),flush=True)
def generator(x):
    b=order(x)
    X=csr_matrix((3.*(b==1)-4.*(b==2))/(2*pi*sqrt(6)*16))
    j=1;T=X;G=X.toarray()
    while T.nnz:
        G+=c*(-1)**(j+1)*U**j/j*T.toarray()
        T=X@T;j+=1
        assert j<=len(x)+1
    return 16*(G-G.T)
def state(J,polar=False):
    e,v=eigh(1j*J,driver='evd');keep=e>1e-12
    w=v[:,keep];u=e[keep]
    W=(w*u)@w.conj().T
    assert abs(W.imag*2-J).max()<1e-8
    if polar:
        O=2*(w@w.conj().T).imag
        return W.real,O
    return W.real,w,u
def support(V):
    y,v=eigh(V,driver='evd')
    k=y>1e-10*max(1,y[-1])
    return y[k],v[:,k]
def trial(x,M,i):
    n=len(x);J=generator(x);V,w,u=state(J)
    L=(24*M/pi)**.25
    t=x[:,0];a=sum(t<0)
    p=t<0;q=~p
    envelope=np.exp(-8*(abs(t)-.30)**2-8*np.sum(x[:,1:]**2,axis=1))*t*t
    src=p*envelope;src/=np.linalg.norm(src)
    cost=src@V@src
    old=src[p]@state(J[:a,:a])[0]@src[p]
    d=J@src
    def optimal(idx):
        z=d[idx];B=V[np.ix_(idx,idx)]
        y,v=support(B)
        g=v@((v.T@z)/y)
        val=g@z
        return val/(4*cost),val**2/(4*cost*(val+.01*(g@g))) if val>0 else 0
    full,noisy=optimal(q);part,_=optimal(q&(x[:,1]>0))
    reader=q*envelope
    mirror=(reader@d)**2/(4*cost*(reader@V@reader))
    assert -1e-7<=min(mirror,part,noisy) and max(mirror,part,noisy)<=full+1e-7 and full<=1+1e-7
    log('read',M,i,n,L,a,cost,old,full,part,mirror,noisy,cost*(L**2/n))
    mask=(t[:,None]-t)**2 < sum((z[:,None]-z)**2 for z in x[:,1:].T)
    assert abs(J[mask]).max()==0
    l,r=[np.maximum(h*x[:,1]-abs(t),0)**2 for h in [1,-1]]
    assert l.max()>0 and r.max()>0
    l*=L/n/l.max();r*=L/n/r.max()
    k=int(n**.75)
    for tag,crop in [('weyl',u>=u[-k]-1e-10 if len(u)>=k else u>0),('fixed',u>.25)]:
        z=w[:,crop];A=2*((z*u[crop])@z.conj().T).imag
        tau=max(u[~crop],default=0)
        leak=abs(l@A@r)
        assert leak<=tau*L**2/n+1e-8
        log(tag,M,i,k,sum(crop),tau,abs(A[mask]).max(),np.linalg.norm(A[mask])/np.linalg.norm(A),leak,tau*L**2/n)
    m=n//2*2;j=J[:m,:m]
    B,O=state(j,True)
    start=(m//2-1)//2*2+1
    for cut in range(start,0,-1):
        y,R=support(B[:cut,:cut]);h=len(y)
        if h%2==0:
            log('even',M,i,cut,h)
            continue
        mat=R.T@O[:cut,:cut]@R
        _,vec=eigh(1j*(mat-mat.T)/2,subset_by_index=[h//2,h//2])
        e=vec[:,0]
        f=R@(e.real if np.linalg.norm(e.real)>=np.linalg.norm(e.imag) else e.imag)
        f=np.pad(f/np.linalg.norm(f),(0,m-cut))
        g=O@f
        residual=np.linalg.norm(g[:cut]);g[:cut]=0
        ratio=(g@j@f)**2/(4*(g@B@g)*(f@B@f))
        log('polar',M,i,cut,h,residual,ratio,f@B@f)
        assert abs(1-ratio)<1e-7 and residual<1e-7
        break
    else:log('failed',M,i)
    windows=[abs(t)+np.linalg.norm(x[:,1:]-[u,0,0],axis=1)<.5 for u in [-.125,.125]]
    log('geometry',M,i,n,*map(int,[sum(windows[0]),sum(windows[1]),sum(windows[0]&windows[1])]))
if __name__=='__main__':
    rng=np.random.default_rng(311659)
    for M in [128,256,512,1024]:
        for i in range(8):trial(sprinkle(rng,rng.poisson(M)),M,i)
