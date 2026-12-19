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
    i,j=np.where(np.triu(v[:,None]>v,1))
    d=u[j]-u[i];b=v[i]-v[j]
    y=m*np.sqrt(2*d*b)
    basic=(abs(np.log(d/b))<.5)&(y<2)
    i=i[basic];j=j[basic];y=y[basic]
    c0=np.maximum(abs((u[i]+u[j])/2-.5),abs((v[i]+v[j])/2-.5))
    dist=np.maximum(abs(u-.5),abs(v-.5))
    pair=(np.maximum(dist[i],dist[j])<.16)
    ys=y[pair];k=(10*ys).astype(int)
    def sums(A):return np.bincount(k,weights=A,minlength=20)
    ref=k0(ys)/(2*pi);wv=W[i[pair],j[pair]]
    bins=np.array([sums(np.ones(len(k))),sums(ref),sums(wv)])
    sel=(ys>=.5)&(ys<1.5)
    event=2*np.diag(W)[dist<.16]**2
    scores=[event.mean(),(2*ref[sel]**2).mean(),(2*wv[sel]**2).mean()]
    # Gaussian smearing on two central windows. Compare cross terms on
    # the same spacelike-separated supports, avoiding coincidence.
    t=(u+v-1)/np.sqrt(2);x=(u-v)/np.sqrt(2)
    A=[];B=[]
    for center in [-.11,.11]:
        dx=x-center
        z=np.flatnonzero((abs(t)<.05)&(abs(dx)<.05))
        wt=np.exp(-(t[z]**2+dx[z]**2)/.00125)
        design=np.c_[t[z],dx[z],np.ones(len(z))]
        assert len(z)>=4
        L=np.linalg.pinv(design*wt[:,None])*wt
        L[2]*=m
        A.append(z);B.append(L)
    l,h=A;F,G=B
    s=m*np.sqrt((x[l,None]-x[h])**2-(t[l,None]-t[h])**2)
    subset=np.r_[l,h];M=W[np.ix_(subset,subset)]+.5j*D[np.ix_(subset,subset)]
    from scipy.linalg import block_diag
    J=block_diag(F,G)
    L=J@M@J.T
    shapes=np.array([[1,1,1],[1,1,-1],[1,-1,-1]])/2
    Q=block_diag(shapes,shapes)
    cov=2*Q@(L**2).real@Q.T
    assert np.linalg.eigvalsh(cov).min()>-1e-6
    reference=2*shapes@(F@(k0(s)/(2*pi))@G.T)**2@shapes.T
    scores.extend([*np.diag(reference),*np.diag(cov[:3,3:]),cov[1,1]])
    # For positive spectral modes of iD, transitions of the vacuum quadratic
    # create two quanta. Compare sum of weights and Wick variance.
    if n==1200:
        local=M
        ev,V=np.linalg.eigh(local)
        Z=(J@V)*np.sqrt(ev.clip(0))
        modes=Z.T@(Q[1,:,None]*Z)
        assert abs(2*np.sum(abs(modes)**2)-cov[1,1])<1e-6
    return scores,bins
def score(B):
    def moments(a,b):
        r=a.sum(0);s=b.sum(0)
        w=12*pi**2*.1*((np.arange(20)+.5)/10)**3
        return (w*r[1:]*s[1:]/(r[0]*s[0]).clip(1)).sum(1)
    c=len(B)//2;a=B[:c];b=B[c:]
    count=np.count_nonzero(a[:,0].sum(0)*b[:,0].sum(0))
    v=sum((c-1)*np.var([moments(np.delete(x,i,0),y) for i in range(c)],axis=0) for x,y in [(a,b),(b,a)])
    print(count,*moments(a,b),*np.sqrt(v))
rng=np.random.default_rng(32803)
for n in (1200,2400,3000):
    a,b=zip(*(trial(n,8,rng) for _ in range(8)))
    np.savetxt('noise%d.dat'%n,np.c_[a,np.array(b).reshape(8,-1)],fmt='%.12g')
    print('n central moment',n)
    score(np.array(b))
    print('event traceRef traceSJ packetRef rho pr pt packetSJ rho pr pt localP')
    print('mean',*np.mean(a,0))
    print('SE',*(np.std(a,0,ddof=1)/np.sqrt(8)),flush=True)
