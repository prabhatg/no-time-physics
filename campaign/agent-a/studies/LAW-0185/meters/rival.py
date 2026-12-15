"""Product controls. Exact conditional means up to random translations of lattice."""
from meters import *
from math import prod
def fwd(d,den,x,y):
    return invert(d,prod(den),prod(x),prod(y),prod(np.minimum(x,y)))
def grids(d,m,mult):
    sign=np.array([1,-1]*(d//2))
    # null stretches along one axis, conserved continuum product interval volume
    H=mult**sign.astype(float)
    nthreads=4096
    rng=np.random.default_rng([185609,d,int(m*1e6),mult])
    shift=rng.random((nthreads,d))
    full=np.floor(m*H+shift).astype(int)
    heights=np.where(full.min(1)>0,full.sum(1)-d+1,0)
    mark=lambda t,x:np.floor(m*H*(1+t+sign*x)/2+shift).astype(int)
    a,b=mark(-.08,-.27),mark(.06,.23)
    # abstain when probe incidence in every chain is nested
    def estimate(F,x,y):
        z=[v for v in (fwd(d,F,x,y),fwd(d,F,F-x,F-y)) if np.isfinite(v)]
        return np.mean(z) if z else np.nan
    Z=np.array([estimate(*r) for r in zip(full,a,b)])
    N=full.prod(1).mean()
    print('product d m e N H Hcorrected empty return L uncorrected ratio',d,'%.5f'%m,mult,
          fmt(N,heights.mean(),(heights.mean()+d-1)/(d*m),np.mean(heights==0),np.isfinite(Z).mean(),np.nanmean(Z) if np.any(np.isfinite(Z)) else np.nan,heights.mean()/(d*m-d+1)))
def cont(d,s):
    ones=np.ones(d)
    a=(1-.08-.27*s)/2
    b=(1+.06+.23*s)/2
    p=fwd(d,ones,a,b);q=fwd(d,ones,1-a,1-b)
    print('continuum',d,fmt(*s),'|',fmt(p,q,(p+q)/2))
for d in (2,4):
    v=2 if d==2 else 2*pi/3
    for area in ((512,) if d==2 else (512,512/v)):
        for e in [1,2,4]:grids(d,area**(1/d),e)
    cont(d,np.array([1,-1]*(d//2)))
for s in [np.array([3,-1,-1,-1])/sqrt(3),np.array([2,0,0,-2])/sqrt(2)]:
    for orientation in (1,-1):
        cont(4,s*orientation)
        print('relative counts e=2,4 (zero if outside order)',fmt(*(prod(np.maximum(0,cosh(log(e))+orientation*s*sinh(log(e)))) for e in (2,4))))
print('exact height and weak order fraction vs random continuous limit')
for d in (2,4):
    for m in [3,4,5,6]:
        _,R=grid(d,m)
        n,h,r=orderstats(R)
        assert h==d*(m-1)+1 and R.sum()==(m*(m+1)//2)**d-n
        print(d,m,h,fmt(r,2**(1-d)))
