"""Order-only calibration. Units T, cT used by the hidden geometry only."""
import numpy as np
from scipy.stats import beta
from scipy.integrate import quad
from scipy.optimize import brentq

def overlap(t,r):
    t,r=np.broadcast_arrays(np.abs(t),np.abs(r))
    a=(1-r)**3*(1+r)
    b=(2*t**2*(1-r**3)-4*t**3+(2+r)*t**4)/np.where(r>0,r,1)
    return np.clip(np.where(t+r>=1,0,np.where(t>=r,((1-t)**2-r**2)**2,a-b)),0,1)

def slicing(t,r):
    # 3-ball intersections via cap volumes
    def sample(u):
        a=max(0,.5-abs(u))
        b=max(0,.5-abs(u-t))
        if a+b<=r:return 0
        if abs(a-b)>=r:return 32*min(a,b)**3
        x=(r*r+a*a-b*b)/(2*r)
        def cap(R,h):return 8*h*h*(3*R-h)
        return cap(a,a-x)+cap(b,b-r+x)
    pts=[u for u in [0,t,t-.5,t+.5,(t-r)/2,(t+r)/2,(t+r-1)/2,(t-r+1)/2] if -.5<u<.5]
    return quad(sample,-.5,.5,points=pts,epsabs=1.e-12)[0]

def limits(k,n):
    # Exact binomial marginal coverage, Bonferroni over 5 probabilities
    return (np.where(k==0,0.,beta.ppf(.005,k,n-k+1)),
            np.where(k==n,1.,beta.isf(.005,k+1,n-k)))

def counts(t,r,n,delay=0):
    # reflected pulse arrives at B center - delay, exits at center + delay
    d=1/3
    h=.5+t*d
    U=(h*h-(r*d)**2)**2
    V=((1-h)**2-(r*d)**2)**2
    E=(h-(r+delay)*d)**4
    D=(h+(r+delay)*d)**4
    K=rng.binomial(n,d**4,rep)
    A,B,_=rng.multinomial(n,[U,V,1-U-V],rep).T
    L,M,_=rng.multinomial(n,[E,max(0,D-E),1-D],rep).T
    return [K,A,B,L,L+M]

def evaluate(k,n):
    K,U,V,E,D=[x/n for x in k]
    root=lambda x:x**.25
    h=(1+np.sqrt(U)-np.sqrt(V))/2
    dh=root(K)
    t=np.abs(h-.5)/dh
    r=(root(D)-root(E))/(2*dh)
    direct=np.sqrt(np.maximum(0,h*h-np.sqrt(U)))/dh
    (ko,ki),(uo,ui),(vo,vi),(eo,ei),(do,di)=[limits(x,n) for x in k]
    low,hi=root(ko),root(ki)
    assert np.min(low)>0
    amin=(np.sqrt(uo)-np.sqrt(vi))/2
    amax=(np.sqrt(ui)-np.sqrt(vo))/2
    tmin=np.maximum(0,np.maximum(amin,-amax))/hi
    tmax=np.maximum(np.abs(amin),np.abs(amax))/low
    rmin=np.maximum(0,root(do)-root(ei))/(2*hi)
    rmax=(root(di)-root(eo))/(2*low)
    # incidence only: monotone decreasing in both squared spans
    def radius(U,V):
        return np.sqrt(np.maximum(0,((1+np.sqrt(U)-np.sqrt(V))/2)**2-np.sqrt(U)))
    conflict=(rmin>radius(uo,vo)/low)|(rmax<radius(ui,vi)/hi)
    return t,r,direct,overlap(t,r),overlap(tmax,rmax),overlap(tmin,rmin),conflict

rng=np.random.default_rng(361023)
rep=2048
ts=1-2**(-.25)
rs=brentq(lambda r:float(overlap(0,r))-.5,0,1)
cases=[(0.,0.),(0.,1.),(ts,0.),(0.,rs),(.10,.25)]
for t,r in cases+[(.20,.10),(.15,.74),(.52,.53)]+[(x/20,y/20) for x in range(21) for y in range(21)]:
    assert abs(slicing(t,r)-overlap(t,r))<1e-8
print('volume checks passed, temporal and spatial half offsets',f'{ts:.9f}',f'{rs:.9f}')
print('N, tau, r, s, RMS abs-time, radar, direct, overlap; coverage misses, point misses, conflicts, unresolved, qualified wrong, qualified right')
for n in [10000,10**6,10**8]:
    for t,r in cases:
        T,R,C,S,L,H,F=evaluate(counts(t,r,n),n)
        s=overlap(t,r)
        rms=lambda v:f'{np.mean(v*v)**.5:.7f}'
        ok=(H-L<=.02)&(~F)
        good=abs(.5*(H+L)-s)<=.01
        print(n,*[f'{x:.6f}' for x in (t,r,s)],*[rms(v) for v in [T-t,R-r,C-r,S-s]],
              np.sum((L>s+1e-12)|(H<s-1e-12)),np.sum(abs(S-s)>.01),F.sum(),(~ok).sum(),(ok&~good).sum(),(ok&good).sum())
for n in [10000,10**6,10**8]:
    T,R,C,S,L,H,F=evaluate(counts(.1,.25,n,delay=.05),n)
    a,b=overlap(.1,.25),overlap(.1,.30)
    print('latency true/apparent, incidence conflict, false qualification after veto',n,'%.7f'%a,'%.7f'%b,F.sum(),np.sum((H-L<=.02)&(~F)&(abs(.5*(L+H)-a)>.01)))

# Exploratory extension after the parallel cases. Equal centers, non-parallel axes.
def two_boosts(a):
    # Integrate the more restrictive transverse disk on each t,z quarter
    K=np.exp(-a)/2
    def piece(t,z):
        x=.25-np.cosh(a)*t-np.sinh(a)*z+t*t-z*z
        y=.25-np.cosh(a)*t+np.sinh(a)*z+t*t-z*z
        return max(0,min(x,y))
    return 96*quad(lambda t:quad(lambda z:piece(t,z),0,K-t)[0],0,K)[0]
for eta in (0,np.log(2),1,2,5):
    assert abs(two_boosts(eta/2)-np.exp(-eta))<1e-11
# A second, independent pilot. Radar outgoing mark to B+ tip.
print('eta, overlap, n per stream, centered time and range imply ONE, extra axis pilot rms, unresolved, wrong, right')
for eta in (0,np.log(2),1.):
    s=np.exp(-eta)
    for n in (10000,10**6,10**8):
        k=rng.binomial(n,1/81,rep)
        u=rng.binomial(n,(.5+s/6)**4,rep)
        slo,shi=limits(k,n)
        ulo,uhi=limits(u,n)
        raw=(2*(u/n)**.25-1)/(k/n)**.25
        upper=np.clip((2*uhi**.25-1)/slo**.25,0,1)
        lower=np.clip((2*ulo**.25-1)/shi**.25,0,1)
        ok=upper-lower<=.02
        hit=abs(.5*(upper+lower)-s)<=.01
        print('%.7f %.7f'%(eta,s),n,'%.7f'%np.mean((raw-s)**2)**.5,(~ok).sum(),(ok&~hit).sum(),(ok&hit).sum())
