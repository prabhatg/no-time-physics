"""Predeclared null strip assay, conditional on pilot records. No time labels in reader."""
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad
from scipy.stats import binomtest
N=2048
rng=np.random.default_rng(365771)
def host(tag,t):
    if tag=='flat': return 1+0*t
    if tag=='rad': return 1+t
    if tag=='dust': return (1+t)**2
    if tag=='fall': return (1+t)*np.exp(-5*np.maximum(0,t-.5))
    raise ValueError(tag)
def levels(tag,n,c,order):
    x,w=roots_legendre(order)
    u=(x+1)/2
    w=w/2
    j=np.arange(-2,n)[:,None]
    mu=sum(16*c*host(tag,(j+v)/n)**4@(w*np.minimum(v,1-v)**3) for v in (u/2,1-u/2))
    t=(j[2:]+u)/n
    W=(6*t*(1-t)*host(tag,t)**4)@w/n
    return mu,W
def pilot(tag,n,c):
    mu,W=levels(tag,n,c,20)
    m2,w2=levels(tag,n,c,32)
    assert np.allclose(mu,m2,rtol=1e-12,atol=1e-15)
    assert np.allclose(W,w2,rtol=1e-12,atol=1e-15)
    # One rail clock and a local, independent pilot pair at each strip.
    return [rng.poisson(mean,(N,len(mean))) for mean in (mu,mu[:-2],mu[1:-1])],W
def reader(K,c):
    rail,older,last=K
    n=last.shape[1]
    X=(rail/c)**.25
    F=(3*X[:,1]-X[:,0])/2
    L=(3*X[:,-1]-X[:,-2])/2
    ok=(F>0)&(L>0)
    for a in K:ok&=(a.min(1)>0)
    P=X[:,2:]
    T=P.mean(1)/np.where(F>0,F,1)
    D=P[:,:n//2].sum(1)/(2*np.maximum(P.sum(1),1e-12))
    f=lambda k:np.minimum(1,(c//2)/(1+np.maximum(0,k)))
    return ok,F,L,T,D,f(last),f(2*last-older)
def reference(tag):
    a=lambda x:host(tag,x)
    T=quad(a,0,1,points=[.5])[0]
    D=quad(a,0,.5)[0]/(2*T)
    I=quad(lambda t:6*t*(1-t)*min(.5,a(t)**4),0,1,points=[.5],epsabs=1e-12,epsrel=1e-12)[0]
    return a(0)*a(1),T,D,np.sqrt(.5/I)
def detail(label,v):
    if not len(v):print(label,"unresolved");return
    print(label,'bias rms q99abs','%.8g %.8g %.8g'%(v.mean(),np.mean(v*v)**.5,np.quantile(abs(v),.99)))
def score(tag,n,c,K,W):
    a,T,D,oracle=reference(tag)
    ok,F,L,t,d,p,q=reader(K,c)
    print('host n c resolved',tag,n,c,ok.sum(),'T D oracle_clipped bare','%.8g %.8g %.8g %.8g'%(T,D,oracle,a/np.sqrt(W.sum())))
    dt=t[ok]/T-1
    dd=d[ok]/D-1
    for name,y in [('time',dt),('radar',dd)]:detail(name,y)
    for name,x in [('lag',p),('predict',q)]:
        H=a*np.sqrt(.5/(x[ok]@W))/(F[ok]*L[ok])
        de=H-1
        detail(name,de)
        good=int((np.abs([de,dt,dd]).max(0)<.01).sum())
        ci=binomtest(good,N).proportion_ci(.99)
        print(name,'pass failures unresolved',good,int(ok.sum())-good,N-int(ok.sum()),
            '99CI %.7f %.7f loss_on_resolved %.7g'%(ci.low,ci.high,np.mean((de**2+dt**2+dd**2)/.01**2) if len(de) else -1))
for n in (32,64):
    for c in (64,65536):
        for tag in ['flat','rad','dust','fall']:
            K,W=pilot(tag,n,c)
            if tag=='rad':prefix=[x.copy() for x in K]
            if tag=='fall':
                cut=n//2
                for col,source,j in zip(K,prefix,[cut+2,cut+2,cut+1]):col[:,:j]=source[:,:j]
                # restrict local pilots to boxes whose final tick has already arrived
                trimmed=lambda data:[data[0][:,:cut+2],data[1][:,:cut],data[2][:,:cut]]
                assert all(np.array_equal(x,y) for x,y in zip(reader(trimmed(K),c),reader(trimmed(prefix),c)))
                assert np.array_equal(reader(K,c)[-1][:,:cut],reader(prefix,c)[-1][:,:cut])
                print('identical prefix',cut,'receipts',N)
            score(tag,n,c,K,W)
