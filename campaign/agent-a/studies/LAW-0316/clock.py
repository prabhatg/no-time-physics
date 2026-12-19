"""Clocks and overlap widths, independently marked ranks and preferred-grid control."""
from model import np,log
from bisect import bisect_left
from math import lgamma,log as ln
from fractions import Fraction as F
from functools import lru_cache
def fraction(a):
    return 1/np.prod(a*(1-a))
@lru_cache(None)
def expected(n):
    r=np.arange(1,n+1)/(n+1)
    f=1/(r*(1-r))
    return (f.sum()**2-f@f)/(n*(n-1))
def observe(P,b,d):
    u,v=(P/[b,1/b]).T
    a=(u<4)&(v>0)
    c=(u>2)&(v<2)
    N,O,I=a.sum(),c.sum(),(a&c).sum()
    assert (a^c).sum()==N+O-2*I
    if N<2:return None
    clock=np.sqrt(2*N/d)
    length=np.sqrt((N+O)/d)-np.sqrt(2*I/d)
    x=u[a];y=v[a]
    f=x[:2]/4
    rank=np.array([(x<=k).sum() for k in x[:2]])/(N+1)
    tails=[]
    for p in y[x.argsort()]:
        j=bisect_left(tails,p)
        if j==len(tails):tails.append(p)
        else:tails[j]=p
    raw=fraction(f);z=fraction(rank)
    return np.array([clock,length,len(tails)/np.sqrt(2*d),np.log(raw),np.log(z),z,expected(N),raw,N,O,I,len(tails)])
rng=np.random.default_rng(31601)
for d in [8,32,128]:
    for b in [1,4,16]:
        samples=[]
        for i in range(1024):
            P=rng.uniform([0,-2],[6,4],size=(rng.poisson(18*d),2))*[b,1/b]
            x=observe(P,b,d)
            if x is None:
                log('missing',d,b,i)
                continue
            if i<16:assert np.array_equal(x,observe(P*[16,1/16],b*16,d))
            samples.append(x)
            if i%64==63:
                y=np.array(samples[-64:])
                log('block',d,b,i,*y.sum(0),*np.square(y).sum(0))
        y=np.array(samples)
        mu=y.mean(0);se=y.std(0,ddof=1)/len(y)**.5
        if b==1:p,q=mu,se
        # raw continuum coefficient has no mean, keep as a negative control
        zz=(mu-p)/np.maximum(1e-12,np.hypot(se,q))
        log('mean',d,b,len(y),*mu)
        log('se',d,b,*se)
        log('z',d,b,*zz)
        log('range',d,b,y[:,8].min(),y[:,8].max(),y[:,5].max(),y[:,7].max(),*np.sqrt(((y[:,:3]-[4,2,4])**2).mean(0)))
        log('flags finite control',d,b,(abs(zz[:7])>6).sum(),int(abs(zz[7])>6))
for n in [2,4,8,16,64,256,1024,4096,65536]:
    H=sum(F(1,i) for i in range(1,n+1)) if n<300 else None
    if H is not None:
        ex=(n+1)**2*(4*H**2-2*sum(F(1,i*i) for i in range(1,n+1))-4*H/(n+1))/(n*(n-1))
        assert abs(float(ex)-expected(n))<1e-8
    log('rank mean',n,expected(n))
# A rod of fixed rest width occupies fewer cells on a preferred time slice.
for b in [1,4,16]:
    gamma=(b+1/b)/2
    n=round(32/gamma)
    k=.008
    log('grid b gamma segment-count logA',b,gamma,n,n*ln(k)-(n-1)*ln(2)+2*n*ln(n)-2*lgamma(n+1))
