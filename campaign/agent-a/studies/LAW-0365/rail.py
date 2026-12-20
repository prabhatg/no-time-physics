"""Two tagged Poisson chains. Integrate out irrelevant coordinates, no clock given to reader."""
import numpy as np
from scipy.special import roots_legendre
from scipy.stats import binomtest
from math import comb
rng=np.random.default_rng(365881)
N=10**12
n=32
M=2048
D=1/(2*n)
t=np.arange(n+1)/n
u,w=roots_legendre(10)
u=(u+1)/2
w=w/2
x=t[:-1,None]+u/n
i,j=np.tril_indices(n+1,-1)
d=t[i]-t[j]
def H(a):
    # integrate piecewise linear interpolant using cumulative moments
    r=(a[:,:-1,None]*(1-u)+a[:,1:,None]*u)**4
    def integral(k):
        p=np.cumsum((r*x**k)@w/n,axis=1)
        p=np.column_stack([p[:,0]*0,p])
        return p[:,i]-p[:,j]
    z=6*((t[i]+t[j])*integral(1)-integral(2)-t[i]*t[j]*integral(0))/d**3
    assert np.min(z)>0
    return a[:,i]*a[:,j]/np.sqrt(z)
assert H(np.ones((1,n+1))).shape==(1,len(i))
def volumes(p,t0,delay):
    # boost into rest frame. All lengths conformal. Intensity a^4.
    b,v=roots_legendre(12)
    y=np.r_[(b+1)/4,(b+3)/4]
    z=np.minimum(y,1-y)
    rho=z[:,None]*b
    dm=24*np.tile(v/4,2)[:,None]*z[:,None]*(z[:,None]**2-rho**2)*v
    assert abs(dm.sum()-1)<1e-12
    S=D+delay
    avg=0.
    for k in range(4*p+1):
        for h in range(0,4*p-k+1,2):
            avg+=comb(4*p,k)*comb(4*p-k,h)*(1+t0)**(4*p-h-k)*S**k*D**h*np.sum(dm*y[:,None]**k*rho**h)
    return N*(delay*(2*D+delay))**2*avg
def world(p,r):
    # memoryless property after each earliest causal threshold, two colors of marks
    t=np.zeros((M,2*n+1))
    for k in range(2*n):
        a=1+t[:,k]+D
        t[:,k+1]=a*(1+(p+1)*rng.exponential(size=M)/r/a**(p+1))**(1/(p+1))-1
    t0=t[:,:-1]
    lag=t[:,1:]-t0-D
    assert lag.min()>0
    # Later source-chain points in each obstruction window are independent of recipient gaps
    rate=r*(1+t0)**(p+1)*np.expm1((p+1)*np.log1p(lag/(1+t0)))/(p+1)
    left=rng.poisson(rate)==0
    bulk=rng.poisson(volumes(p,t0,lag))==0
    return t[:,::2],left,bulk
def assay(s,p):
    h=np.diff(s)
    mu=np.zeros_like(h)
    for v in (u/2,1-u/2):
        y=s[:,:-1,None]+h[...,None]*v
        mu+=16*N*h**4*((1+y)**(4*p)@(w*np.minimum(v,1-v)**3))
    return rng.poisson(mu)
def read(C):
    Y=C**.25
    F=(3*Y[:,0]-Y[:,1])/2
    L=(3*Y[:,-1]-Y[:,-2])/2
    ok=(C.min(1)>0)&(F>0)&(L>0)
    assert ok.all()
    a=np.column_stack([F,(Y[:,1:]+Y[:,:-1])/2,L])
    return H(a),Y.mean(1)/F,Y[:,:n//2].sum(1)/(2*Y.sum(1))
def inverse(fac,p,s,m,k,sw):
    # physical reference nodes in units of received span, known V for layer test
    S=s[:,-1:]
    z=s/S
    dz=np.diff(z)
    weights=(np.column_stack([dz,dz[:,0]*0])+np.column_stack([dz[:,0]*0,dz]))/2
    V=sw*2*p*(p-1)*S**2/(1+s)**2
    y=np.zeros_like(z)
    q=z[:,i]-z[:,j]
    kernel=fac*q*np.sinc(q*k/np.pi)*weights[:,j]
    for g in range(1,n+1):
        base=g*(g-1)//2
        y[:,g]=np.sum(kernel[:,base:base+g]*(z[:,:g]**m-V[:,:g]*y[:,:g]),axis=1)
    return y[:,-1]
def evaluate(s,p):
    hh,T,R=read(assay(s,p))
    a=(1+s)**p
    W=np.zeros_like(hh)
    for v,b in zip(u,w):
        W+=6*b*v*(1-v)*(1+s[:,j]+v*(s[:,i]-s[:,j]))**(4*p)
    factor=a[:,i]*a[:,j]/np.sqrt(W)/hh
    F=((1+s)**(p+1)-1)/(p+1)
    # radar held out at a fixed conformal round-trip, including if misaligned
    radar=((1+.5)**(p+1)-1)/(p+1)/2/F[:,-1]
    err=[factor[:,-n]-1,T*s[:,-1]/F[:,-1]-1,R/radar-1]
    for m,k in [(6,0),(8,4)]:
        for sw in [0,1]:
            target=inverse(1,p,s,m,k,sw)
            err.append(inverse(factor,p,s,m,k,sw)/target-1)
    print('rms direct duration radar four_drives',*('%.7g'%np.mean(e*e)**.5 for e in err))
    print('mean errors in .01 units squared sum %.7g'%np.mean(np.sum((np.array(err)/.01)**2,0)))
    return np.max(abs(np.array(err)),axis=0)<.01
def report(name,good):
    count=int(good.sum())
    ci=binomtest(count,M).proportion_ci(.99)
    print(name,count,M-count,'%.7f %.7f'%(ci.low,ci.high))
for p in range(3):
    print('p',p)
    report('ideal',evaluate(np.tile(t,(M,1)),p))
    for r in (10**4,10**7):
        s,left,bulk=world(p,r)
        eps=np.diff(s)*n-1
        good=abs(eps).max(1)<.01
        print('r',r,'relative tick bias var %.9g %.9g'%(eps.mean(),eps.var(ddof=1)))
        # trajectory-level dispersion to keep within-launch dependence
        print('mean_bias_se %.8g q99_max %.8g'%(eps.mean(1).std(ddof=1)/np.sqrt(M),np.quantile(abs(eps).max(1),.99)))
        print('legs total source_empty bulk_empty strict',left.size,left.sum(),bulk.sum(),(left&bulk).sum())
        report('timing',good)
        report('direct_available',(left&bulk).all(1))
        met=evaluate(s,p)
        report('relay_metrology',met)
        report('relay_joint',good&met)
        report('marked_lower_joint',good&met&bulk.all(1))
        report('strict_joint',good&met&bulk.all(1)&left.all(1))
