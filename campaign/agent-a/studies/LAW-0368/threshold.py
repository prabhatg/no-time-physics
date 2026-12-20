"""Matched clock. Boolean recovery evaluated exactly, stopping early on a witness."""
from math import exp
import numpy as np
from scipy.stats import beta
from scipy.special import gammainc
from scipy.optimize import brentq

D, T, K = 1/16, 1.25, 8


def ci(a):
    n, h = len(a), int(np.count_nonzero(a))
    lo = beta.ppf(.005,h,n+1-h) if h else 0.
    hi = beta.ppf(.995,h+1,n-h) if h<n else 1.
    return f'{h} [{lo:.6f},{hi:.6f}]'


def bridge(a,b):
    # Every gap between consecutive a points needs a common b neighbor.
    return np.all(b.searchsorted(a[:-1]+D)>b.searchsorted(a[1:]-D,side='right'))


def connected(a,b):
    if not len(a) or not len(b): return False
    if len(a)==len(b)==1: return abs(a[0]-b[0])<D
    return bridge(a,b) and bridge(b,a)


def bound(r):
    # First moment for gaps without bridge, both clock lines.
    a, b = exp(-r*D), exp(-r*T)
    inner = (2*T*D-3*D**2)*r*r*a*a
    edge = 2*a*(1-(1+r*D)*a)
    long = (r*(T-2*D)-1)*a*a+b
    return max(0.,1-2*(inner+edge+long+b)-(r*T*b)**2)


def kept(i,t,x):
    # Longest chain among incomparable points in topological order.
    w = np.flatnonzero(np.sum((x-x[i])**2,axis=1)>(t-t[i])**2)
    if len(w) <= K+1: return True
    w = w[np.argsort(t[w])]
    y = x[w]
    # A prefix deficit above k stays above k. Compare only the preceding
    # k+1 entries since any admissible chain skips at most k in total.
    best = np.zeros(len(w),dtype=int)
    levels = 0
    for j in range(len(w)):
        low = max(0,j-K-1)
        for z in range(j-1,low-1,-1):
            if best[z]<best[j]: continue
            diff = y[j]-y[z]
            if (t[w[j]]-t[w[z]])**2 >= diff@diff:
                best[j]=best[z]+1
                if best[j]==levels+1:break
        if j<=K:best[j]=max(1,best[j])
        levels=max(levels,best[j])
        if levels<j+1-K:return False
    return True


def brute(t,x,n):
    # Independent adjacency calculation on small orders.
    z = np.argsort(t)
    g = np.sum((x[z,None,:]-x[None,z,:])**2,axis=2)>(t[z,None]-t[None,z])**2
    keep = np.zeros(len(z),bool)
    for j in range(len(z)):
        w = np.flatnonzero(g[j])
        h = np.zeros(len(z),int)
        for v in w:h[v]=1+h[~g[v]].max()
        keep[z[j]]=len(w)-h.max()<=K
    u = np.flatnonzero(z<n)
    seen = set(u[:1])
    while seen:
        nxt = seen | set(u[np.any(g[list(seen)][:,u],axis=0)])
        if nxt==seen:break
        seen=nxt
    return bool(keep[:n].all()),bool(keep[:n].all() and not keep[n:].any() and len(seen)==n and n>=2)


def trial(rng,r,M,check):
    a,b=[np.sort(rng.uniform(0,T,m)) for m in rng.poisson(r*T,2)]
    c = connected(a,b)
    m = rng.poisson(M)
    h = rng.uniform(0,T,m)
    p = rng.uniform(-D/2,D/2,(m,3))
    p[:,0]+=D/2
    n = len(a)+len(b)
    t = np.r_[a,b,h]
    x = np.zeros((len(t),3))
    x[len(a):n,0]=D
    x[n:]=p
    # An opposite chain covers all nonbulk incomparable points.
    # Thus only check line events with more than k incomparable bulk points.
    safe = True
    if m>K:
        for shift, line in [(0,a),(len(a),b)]:
            ds=np.linalg.norm(p-[0 if shift==0 else D,0.,0.],axis=1)
            cnt=np.sort(h-ds).searchsorted(line)-np.sort(h+ds).searchsorted(line)
            for j in np.flatnonzero(cnt>K):
                if not kept(shift+j,t,x):
                    safe=False
                    break
            if not safe: break
    ok = safe and c and not any(kept(j,t,x) for j in range(n,n+m))
    if check:
        assert (safe,ok)==brute(t,x,n)
    return safe,ok


def main():
    rng = np.random.default_rng(368777)
    print('clean r success/256 exact 99 pct interval and lower bound')
    for r in [32,48,64,80,96,128,256]:
        clean = [trial(rng,r,0,False)[1] for _ in range(256)]
        print(r,ci(clean),f'{bound(r):.8f}')
    print('clean sufficient r', f'{brentq(lambda r:bound(r)-.9,64,128):.6f}')
    print('r M all-lines-kept and exact-pair /256')
    for r in [32,256]:
        for M in [.125,.25,.5,1,2,4,8,32,128,320]:
            safe,ok = np.array([trial(rng,r,M,r==32 and j<2) for j in range(256)]).T
            print(r,M,ci(safe),ci(ok))
    print('r completion exact and observed (short and long), precision exact and observed /16384')
    for r in [32,64,128,256,1024,4096,5120,8192]:
        lag = rng.exponential(1/r,(16384,9,2)).sum(axis=2)
        out = [r]
        for t in [T,2*T]:
            out += [f'{gammainc(18,r*(t-18*D)):.8g}',ci(lag.sum(axis=1)<t-18*D)]
        print(*out,f'{gammainc(2,r*.02*D)**8:.8g}',ci(lag[:,1:].max(axis=1)<.02*D))
    print('r timing .9',f'{brentq(lambda r:gammainc(2,r*.02*D)**8-.9,32,8192):.6f}')
    for t in [T,2*T]:
        print('r completion .9 T',t,f'{brentq(lambda r:gammainc(18,r*(t-18*D))-.9,1,8192):.6f}')


if __name__ == '__main__':
    main()
