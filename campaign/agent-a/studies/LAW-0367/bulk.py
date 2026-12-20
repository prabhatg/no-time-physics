"""Anonymous-order reconstruction challenged by 3+1 dimensional background."""
from collections import Counter
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order
from scipy.stats import binomtest

D=1/16
T=1.25
BINS=np.linspace(0,T,41)
R=256

def F(t,p):
    return ((1+t)**(p+1)-1)/(p+1)

def sample(rng,n,p):
    # Conditional Poisson times via Dirichlet spacings.
    v=np.cumsum(rng.exponential(size=n+1))
    v=v[:-1]*(F(T,p)/v[-1])
    if p==0: return v
    if p==1: return np.sqrt(1+2*v)-1
    if p==2: return np.cbrt(1+3*v)-1
    return np.power(1+(p+1)*v,1/(p+1))-1

def clutter(rng,M,p):
    m=rng.poisson(M)
    t=sample(rng,m,4*p)
    x=rng.uniform(-D/2,D/2,(m,3))
    x[:,0]+=D/2
    return t,x

def chains(rng,r,p):
    return [sample(rng,m,p) for m in rng.poisson(F(T,p)*r,2)]

def spatial(t,x):
    return [(t,np.linalg.norm(x-np.array([a,0.,0.]),axis=1)) for a in [0.,D]]

def peak(t,r):
    # Largest count of overlapping open intervals. Ties at boundaries have zero measure.
    if not len(t): return 0
    starts=np.sort(t-r)
    ends=np.sort(t+r)
    return np.max(np.arange(1,len(t)+1)-np.searchsorted(ends,starts,side='right'))

def cert(sites,b,k):
    # Existence of opposite-line chains and lower bound on deleted points.
    if any(np.any(np.diff(a.searchsorted(BINS))==0) for a in sites):return 'connect'
    counts=[]
    for a,(t,r) in zip(sites,b):
        rd=np.minimum(D/2,r)
        counts.append(a.searchsorted(t+rd)-a.searchsorted(t-rd,side='right'))
    if np.any(np.minimum(*counts)<=k):return 'near'
    return 'ok'

def receipts(sites):
    # On a certified realization the unique order coloring is the supplied unordered pair.
    a,b=sites
    s,u=a[0],b[0]
    if abs(s-u)>=D:return 'minima',None
    ab=b.searchsorted(s+D)
    ba=a.searchsorted(u+D)
    if ab==ba:return 'tie',None
    if ab<ba:a,b=b,a
    j=[0]
    for _ in range(9):
        h=b.searchsorted(a[j[-1]]+D)
        if h==len(b):return 'cutoff',None
        y=a.searchsorted(b[h]+D)
        if y==len(a):return 'cutoff',None
        j.append(y)
    return 'ok',(a[j[1:]],np.diff(j[1:]),b)

def errors(rec,p):
    t,c,b=rec
    v=F(t[-1],p)-F(t[0],p)
    ticks=np.max(np.abs(np.diff(t)/(2*D)-1))
    init=(3*c[0]-c[1])/2
    if init<=0:return None
    tau=c.mean()/init
    radar=c[0]/(2*c.sum())
    width=b.searchsorted(t[4]+D)-b.searchsorted(t[4]-D,side='right')
    length=width/(2*c.sum())
    return np.array([ticks,tau*(t[-1]-t[0])*(1+t[0])**p/v-1,
                     radar*2*v/(F(t[0]+2*D,p)-F(t[0],p))-1,
                     length*v/(D*(1+t[4])**p)-1])

def trial(rng,M,r,p,k=128):
    t,x=clutter(rng,M,p)
    b=spatial(t,x)
    if max(peak(u,ri) for u,ri in b)>k:return 'crowd',None
    sites=chains(rng,r,p)
    tag=cert(sites,b,k)
    if tag!='ok':return tag,None
    tag,rec=receipts(sites)
    if tag!='ok':return tag,None
    z=errors(rec,p)
    if z is None:return 'init',None
    return 'read',z

def large():
    rng=np.random.default_rng(367044)
    for p in range(3):
        for r,M in [(200000,256),(20000,256),(200000,4096)]:
            ans=Counter()
            e=[]
            for i in range(R):
                status,v=trial(rng,M,r,p)
                ans[status]+=1
                if v is not None:e.append(v)
            z=np.array(e).reshape(-1,4)
            ok=np.abs(z)<np.array([.01,.03,.01,.01])
            print('host rate clutter',p,r,M,'outcomes',sorted(ans.items()))
            if len(z):print('resolved rms',*['%.8f'%x for x in np.mean(z**2,axis=0)**.5])
            for label,h in zip(['ticks','time','radar','width','joint'],[*ok.T,ok.all(axis=1)]):
                s=int(h.sum())
                ci=binomtest(s,R).proportion_ci(.99)
                print(label,s,R-s,'%.7f %.7f'%(ci.low,ci.high))

def mask(rows):
    return [int.from_bytes(x,'little') for x in np.packbits(rows,axis=1,bitorder='little')]

def depth(h,pre):
    # Exact longest chain in a subset h, in topological index order.
    levels=[]
    while h:
        z=h & -h
        h-=z
        p=pre[z.bit_length()-1]
        j=len(levels)
        while j and not levels[j-1]&p: j-=1
        if j==len(levels):levels.append(z)
        else:levels[j]|=z
    return len(levels)

def raw_rule(order,k):
    top=np.argsort(order.sum(axis=0))
    o=order[np.ix_(top,top)]
    near=~(o|o.T)
    np.fill_diagonal(near,False)
    p=mask(o.T)
    keep=np.array([x.bit_count()-depth(x,p)<=k for x in mask(near)],dtype=bool)
    v=top[keep]
    if len(v)<2:return 'size',v,None,[]
    o=o[np.ix_(keep,keep)]
    g=near[np.ix_(keep,keep)]
    # Connected two-color and earliest projection adapted from 0366 untag.py.
    seen,parents=breadth_first_order(csr_matrix(g),0)
    if len(seen)!=len(g):return 'connect',v,None,[]
    c=np.zeros(len(g),dtype=np.int8)
    for i in seen[1:]:c[i]=1-c[parents[i]]
    a,b=g.nonzero()
    if np.any(c[a]==c[b]):return 'odd',v,None,[]
    m=np.flatnonzero(o.sum(axis=0)==0)
    if len(m)!=2:return 'minima',v,c,[]
    d=g[m].sum(axis=1)
    if d[0]==d[1]:return 'tie',v,c,[]
    y=[m[d.argmax()]]
    for _ in range(18):
        q=y[-1]
        dest=np.flatnonzero(o[q] & (c!=c[q]))
        if len(dest)==0:return 'cutoff',v,c,v[y]
        y.append(dest[0])  # other chain is sorted by any topological order
    return 'read',v,c,v[y]

def small():
    rng=np.random.default_rng(367045)
    for M in [0,8,128]:
        results,health=Counter(),Counter()
        for _ in range(128):
            times,x=clutter(rng,M,0)
            a,b=chains(rng,256,0)
            t=np.r_[a,b,times]
            lab=np.repeat([0,1,2],[len(a),len(b),len(x)])
            pos=np.zeros((len(t),3))
            pos[len(a):len(a)+len(b),0]=D
            pos[len(a)+len(b):]=x
            dist2=np.zeros((len(t),len(t)))
            for u in pos.T:dist2+=(u[:,None]-u)**2
            order=t[None,:]-t[:,None]>=np.sqrt(dist2)
            np.fill_diagonal(order,False)
            perm=rng.permutation(len(t))
            status,v,c,y=raw_rule(order[np.ix_(perm,perm)],8)
            v=perm[v]
            y=perm[y]
            results[status]+=1
            health['all_bulk']+=len(x)
            health['all_line']+=len(a)+len(b)
            health['bulk_admitted']+=int(sum(lab[v]==2))
            health['line_lost']+=int(len(a)+len(b)-sum(lab[v]!=2))
            good=np.array_equal(np.sort(v),np.where(lab!=2)[0])
            if good and c is not None:
                assert np.array_equal(c==c[0],lab[v]==lab[v[0]])
                health['exact_pair']+=1
                if status=='read':
                    health['exact_receipts']+=1
                    tag,rec=receipts([a,b])
                    assert tag=='ok' and np.array_equal(rec[0],t[y[2::2]])
                    for i,j in zip(y,y[1:]):
                        assert t[j]==t[(lab==lab[j]) & order[i]].min()
                    health['checked_hops']+=18
            elif status=='read':health['false_complete']+=1
        print('raw',M,sorted(results.items()),sorted(health.items()))

def estimate(r,M,p,k):
    from scipy.stats import poisson
    from math import pi
    a=np.sqrt(2)*D
    m=M*(F(T,4*p)-F(T-a,4*p))/F(T,4*p)
    crowd=2*M*poisson.sf(k-1,m)
    near=M*((4*pi/3)*(k+1)*(k+2)*(k+3)/(r*D)**3 + 2*poisson.cdf(k,r*D/2))
    conn=80*np.exp(-r*D/2)
    print('recovery upper failure r M p k mean_peak_bound crowd near total',
          r,M,p,k,'%.6f %.6g %.6g %.6g'%(m,crowd,near,min(1.,near+crowd+conn)))

def exploratory():
    rng=np.random.default_rng(367046)
    for p in range(3):
        estimate(200000,256,p,128)
        estimate(800000,4096,p,1536)
        ans=Counter()
        ok=np.zeros(5,dtype=int)
        for _ in range(96):
            status,v=trial(rng,4096,800000,p,1536)
            ans[status]+=1
            if v is not None:
                passed=np.abs(v)<np.array([.01,.03,.01,.01])
                ok+=np.r_[passed,passed.all()]
        ci=binomtest(ok[-1],96).proportion_ci(.99)
        print('exploratory',p,sorted(ans.items()),'ticks time radar width joint and 99 pct interval',
              *ok,'%.7f %.7f'%(ci.low,ci.high))

if __name__=='__main__':
    small()
    large()
    exploratory()
