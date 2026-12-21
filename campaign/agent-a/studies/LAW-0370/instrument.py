"""Prior tagged counts. Exact synthetic metric, local-patch Poisson generator."""
import numpy as np
from itertools import product
from scipy.stats import beta
from numpy.polynomial.legendre import leggauss

R=1.e8
X=.002
d=.7
M=4096
cap=2**64
histories={'base':(1.,1.,0.),'common':(1.00004,1.00004,0.),
           'drift':(1.,1.00002,0.),'extra':(1.,1.,1.)}

def geom(x,g,c):
    return 1-x,1+g*x+c*x*x

def benchmark(g,c,n):
    node,wt=leggauss(n)
    x=X/(1+(node+1)*d/(2*R))
    a,b=geom(x,g,c)
    return np.array([np.sqrt(1-X),d/2*wt@np.sqrt(b),d*np.sqrt(1-X)*wt@np.sqrt(b/a)])

def means(g,h):
    Gn,Gf,c=histories[h]
    patch,limits=[],[]
    for r,G in [(R,Gn),(2*R,Gf)]:
        x=X*R/r
        a,b=geom(x,g,c)
        # Enclose both windows in |r-r0|<=2. Speed is <1 throughout.
        lo,hi=x*r/(r+2),x*r/(r-2)
        am,bp=geom(hi,g,c)
        ap,bm=geom(lo,g,c)
        for D in [0,d]:
            patch.append(G*(a-b*D**2)**2)
            lower=np.sqrt(am*bm**3)*(am/bp)**1.5*(1-D**2*bp/am)**2
            upper=np.sqrt(ap*bp**3)*(ap/bm)**1.5*(1-D**2*bm/ap)**2
            limits.append([G*lower,G*upper])
    return np.array(patch),np.array(limits)

def decode(y,mode):
    # y is count/N. The receiver gets no field or gain information.
    A,C,F,H=np.sqrt(y.T)
    B=(A-C)/d**2
    with np.errstate(divide='ignore',invalid='ignore'):
        if mode==0:
            x=1-A
            g=(B-1)/x
        if mode==1:
            gain=2*F-A
            x=1-A/gain
            g=(B-gain)/(gain-A)
        if mode==2:
            p=B/A-1
            q=(F-H)/(F*d**2)-1
            x=(p-2*q)/(p-q)
            g=p*(1-x)/x-1
        t=np.sqrt(1-x)
        length=d*np.sqrt(1+g*x)
        radar=2*length
    count_ok=np.all(y[:,:2+mode]>0,axis=1)
    valid=count_ok&(x>0)&(x<1)&np.isfinite(g)&(length>0)&np.isfinite(length)
    return np.where(valid[:,None],np.column_stack((t,length,radar,g)),np.nan)

def interval(k):
    low=0 if k==0 else beta.ppf(.005,k,M-k+1)
    high=1 if k==M else beta.ppf(.995,k+1,M-k)
    return '%d[%.5f,%.5f]'%(k,low,high)

def stable(rng,mu,size):
    """Reject from a two-sided geometric envelope at fixed high mean."""
    assert 1e7<=mu<2e18
    m=int(mu)
    eta=1/np.sqrt(mu)
    prob=-np.expm1(-eta)
    def lp(h):
        z=(h-(mu-m))/mu
        assert np.max(abs(z))<.1
        # Stirling and log1p remainder avoided by series for (1+z)log(1+z)-z
        poly=0.
        for j in range(16,1,-1):
            poly=poly*z+(-1.)**j/(j*(j-1))
        k=(m+h).astype(float)
        return -mu*(z*z*poly)-.5*np.log1p(z)-1/(12*k)+1/(360*k**3)
    ref=lp(np.array([0],dtype=np.int64))
    parts=[]
    while size>0:
        n=int(2.5*size)+30
        h=rng.geometric(prob,n)-rng.geometric(prob,n)
        ratio=lp(h)-ref+eta*np.abs(h)-1
        assert ratio.max()<0
        hits=h[np.log(rng.random(n))<ratio][:size]
        parts.append(m+hits)
        size-=len(hits)
    return np.concatenate(parts)

def run(robust):
    rng=np.random.default_rng(370513)
    max_mean=max_g=max_t=max_l=0.
    print('N gamma history mode invalid time length echo gamma99 joint99 median_gamma')
    for N in [10**8,10**12,10**18]:
        for g in [.98,1.,1.02]:
            for h,(gn,gf,c) in histories.items():
                true=benchmark(g,c,32)
                assert abs(true-benchmark(g,c,16)).max()<1e-12
                mu,limits=means(g,h)
                assert np.all(limits[:,0]<=mu) and np.all(limits[:,1]>=mu)
                max_mean=max(max_mean,abs(limits/mu[:,None]-1).max())
                bounds=np.array(list(product(*limits)))
                for m in range(3):
                    ref=decode(mu[None,:],m)[0]
                    # extrema of this linear-fractional map over sqrt counts
                    # occur at corners (the denominators retain sign).
                    e=abs(decode(bounds,m)-ref)
                    assert np.isfinite(e).all()
                    max_t=max(max_t,e[:,0].max())
                    max_l=max(max_l,e[:,1].max())
                    max_g=max(max_g,e[:,3].max())
                    if (m==2 and not c) or (m==1 and gn==gf) or (m==0 and gn==1):
                        assert abs(ref[3]-g-c*X*(m!=2))<1e-8
                if robust:
                    raw=np.column_stack([stable(rng,v,M) for v in N*mu])
                    ticks=stable(rng,N*true[2],M)
                else:
                    raw=rng.poisson(N*mu,size=(M,4))
                    ticks=rng.poisson(N*true[2],size=M)
                assert int(max(raw.max(),ticks.max()))<cap
                for m in range(3):
                    y=decode(raw/N,m)
                    ok=np.isfinite(y).all(axis=1)
                    t=abs(y[:,0]/true[0]-1)<1e-5
                    b=abs(y[:,1]/true[1]-1)<1e-5
                    r=(ticks>0)&(abs(y[:,2]*N/np.maximum(1,ticks)-1)<1e-5)
                    u=abs(y[:,3]-g)<.01
                    all_ok=ok&t&b&r&u
                    print(N,g,h,m,int(sum(~ok)),sum(t),sum(b),sum(r),interval(sum(u)),
                          interval(sum(all_ok)),'%.6f'%np.nanmedian(y[:,3]))
    print('patch max fractional mean perturbation, max deviations of decoded time, length, gamma at means')
    print('%.3g %.3g %.3g %.3g'%(max_mean,max_t,max_l,max_g))

if __name__=='__main__':
    print('Initial numpy run, superseded due to high-mean generator failure')
    run(False)
    for n in [10**8,10**12,10**18]:
        for robust in [False,True]:
            rng=np.random.default_rng(21211)
            x=(stable(rng,n,1000000) if robust else rng.poisson(n,1000000))-n
            print('audit',n,'stable' if robust else 'numpy','sd ratio and 3sigma rate',
                  '%.6f %.6f'%(x.std()/np.sqrt(n),np.mean(abs(x)>3*np.sqrt(n))))
    print('Stable generator replay')
    run(True)
