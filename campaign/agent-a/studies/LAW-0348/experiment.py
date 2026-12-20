"""LAW-0348. Simulate complete pair intervals with auditable per-trial data."""
import numpy as np, math, csv
from functools import lru_cache
from statistics import mean, stdev
from math import sqrt,log,exp,lgamma,comb
rng=lambda seed:np.random.Generator(np.random.PCG64(seed))
def directions(g,n):
    p=g.normal(size=(n,3))
    return p/np.sqrt((p*p).sum(axis=1))[:,None]
def masks(x):
    return [int.from_bytes(r,'little') for r in np.packbits(x,axis=1,bitorder='little')]
def bits(x):
    while x:
        y=x&-x
        yield y.bit_length()-1
        x-=y
def poset(t,x):
    idx=np.argsort(t)
    t,x=t[idx],x[idx]
    n=len(t)
    P=[];F=[]
    for i in range(0,n,128):
        s=slice(i,i+128)
        dt=t[s,None]-t
        d2=sum((v[s,None]-v)**2 for v in x.T)
        P+=masks((dt>0)&(dt**2>d2+1e-13))
        F+=masks((dt<0)&(dt**2>d2+1e-13))
    return P,F
def flat(g,n):
    # sign times t=min(t,1-t), with conditional density proportional to t^3
    t=.5*g.random(n)**.25
    r=t*g.random(n)**(1/3)
    return poset(np.where(g.random(n)<.5,t,1-t),r[:,None]*directions(g,n))
def geometry(p):
    P,F=p;n=len(P)
    if n<32:return [n]+[None]*10
    h=[];bins=[0]*4
    eps=sqrt(log(2*n/.01)/(2*(n-1)))
    safe=0
    for i,v in enumerate(P):
        H=0
        for j in bits(v):
            H=max(H,h[j])
            b=(F[j]&v).bit_count()
            bins[min(b,2) if b<5 else 3]+=1
        h.append(H+1)
        safe=max(safe,sum(max(0,a.bit_count()/(n-1)-eps)**.25 for a in (v,F[i])))
    tot=sum(bins);f=tot/comb(n,2)
    a,b=1.,64.
    for _ in range(48):
        d=(a+b)/2
        if .5*exp(lgamma(d+1)+lgamma(d/2)-lgamma(1.5*d))>f:a=d
        else:b=d
    return [n,max(h)+1,f,b,safe,sum(x==0 for x in F),sum(x==0 for x in P),*[x/max(tot,1) for x in bins]]
def percolation(g):
    P=[]
    for i in range(256):
        m=0
        for j in np.flatnonzero(g.random(i)<.04).tolist():m |= P[j]|1<<j
        P.append(m)
    I=[i for i in bits(P[-1]) if P[i]&1]
    A=[sum(1<<j for j,v in enumerate(I) if P[i]>>v&1) for i in I]
    return A,[sum(1<<j for j,v in enumerate(A) if v>>i&1) for i in range(len(I))]
@lru_cache(None)
def H(k,mu):
    # Laguerre L_k^1(1/mu)/(k+1)
    if k==0:return 1.
    if k==1:return 1.-1/(2*mu)
    return ((2*k-1/mu)*H(k-1,mu)-(k-1)*H(k-2,mu))/(k+1)
def trial(g,gp,mu,i):
    M=g.poisson(mu)
    r=.5*np.sqrt(g.random(M))
    u=r[:,None]*directions(g,M)
    sig=2*g.integers(2,size=M)-1
    j,l=np.triu_indices(M,1)
    t=r[j]+r[l];x=u[j]+u[l]
    ok=t+np.sqrt((x*x).sum(axis=1))<=1.
    t,x,j,l=t[ok],x[ok],j[ok],l[ok]
    N=len(t)
    A=np.zeros((M,M),bool);A[j,l]=True;A[l,j]=True
    rows=masks(A)
    tri=sum((rows[a]&rows[b]).bit_count() for a,b in zip(j.tolist(),l.tolist()))//3
    S=int((sig[j]*sig[l]).sum())
    # Simultaneous tips (+/-.15) at time .5. Eligibility is order incidence.
    left=.25-.15**2-r+.3*u[:,0]>0
    right=.25-.15**2-r-.3*u[:,0]>0
    L=int(left.sum()); R=int(right.sum()); C=int((left&right).sum())
    D=1-2*C/(L+R) if L+R else None
    # Unused ray pilot below X, omitting the two selected parents by identity.
    q=t*t-(x*x).sum(axis=1)
    n=(q[:,None] - 2*t[:,None]*r + 2*(x@u.T)>1e-13)
    assert not n[np.arange(N),j].any() and not n[np.arange(N),l].any()
    k=n.sum(axis=1)
    independent=gp.poisson(mu*q)
    def mass(k):
        return M/mu-sum(H(b,mu)*int(z) for b,z in enumerate(np.bincount(k)))/mu**2
    data=[M,N,S,6*tri,L,R,C,D,(N*6/mu**2)**.25,sqrt(M/mu),mass(k),mass(independent),mass(k+2)]
    return data, (t,x,j,l)
def rounded(row):
    return [round(float(x),10) if x is not None else '' for x in row]
def stats(x):
    return np.mean(x),np.std(x,ddof=1)/sqrt(len(x))
target=1-sum((-1)**j*12/((j+1)*(j+2)**2*(j+3)*math.factorial(j)*math.factorial(j+1)) for j in range(19))/6
print("target",round(target,10))
with open("records.csv","w",newline='') as f,open("geometry.csv","w",newline='') as gf:
    w=csv.writer(f,lineterminator='\n');b=csv.writer(gf,lineterminator='\n')
    w.writerow("mu id M N signed sixTriangles L R common D bulkTime rayTime mass independent included".split())
    b.writerow("mu id kind n height related dimension triangle lin lout b0 b1 b24 b5".split())
    for mu in [24,48,96]:
        g=rng(348000+mu);gp=rng(648000+mu);gc=rng(448000+mu)
        data=[];G=[];F=[]
        for i in range(4096):
            v,(t,x,j,l)=trial(g,gp,mu,i)
            data.append(v)
            w.writerow([mu,i]+rounded(v))
            if i<64:
                P,Q=poset(t,x)
                a=geometry((P,Q));c=geometry(flat(gc,len(t)))
                G.append(a);F.append(c)
                b.writerow([mu,i,'pair']+rounded(a));b.writerow([mu,i,'flat']+rounded(c))
        m,n,s,tri,L,R,C,D,B,T,X,Y,Z=np.array(data,dtype=float).T
        N0=mu**2/6
        print("mu",mu,"name mean se target z pass")
        for key,x,y in [('count',n,N0),('variance',(n-N0)**2,N0*(1+mu)),
                        ('signed',s,0.),('signed2',s**2,N0),('thirdResidual',s**3-tri,0.),
                        ('mass',X,target),('independent',Y,target),('included',Z,target),
                        ('shared',C,mu*(.25-.15**2)*.7)]:
            avg,se=stats(x)
            print(key,*('%.7g'%q for q in [avg,se,y,(avg-y)/se]),bool(abs(avg-y)<=5*se))
        print("signed skew via triangles, empirical, pilots difference paired mean,se",*[round(float(q),7) for q in [tri.mean()/N0**1.5,(s**3).mean()/N0**1.5,*stats(Z-X)]])
        for name,v in [('bulk',B),('ray',T),('ruler',D/.3)]:
            valid=v[np.isfinite(v)]
            print(name,"lost RMS p10 median p90 per-trial pass fraction",len(v)-len(valid),
                  *['%.5f'%z for z in [sqrt(np.mean((valid-1)**2)),*np.quantile(valid,[.1,.5,.9]),np.mean(abs(v-1)<=.15)]])
        for mode,gset in [('pair',G),('flat',F)]:
            a=np.array([x for x in gset if x[0]>=32])
            print(mode,"usable meanH meanH/n^.25 related meanD absD triangleFails lin",
                  len(a),*['%.5f'%z for z in [a[:,1].mean(),np.mean(a[:,1]/a[:,0]**.25),a[:,2].mean(),
                   a[:,3].mean(),np.mean(abs(a[:,3]-4)),np.sum(a[:,4]>1),a[:,5].mean()]])
        print("abundance TV %.6f"%mean(sum(abs(x-y) for x,y in zip(g[-4:],h[-4:]))/2 for g,h in zip(G,F) if g[0]>=32))
    g=rng(548024)
    U=[]
    for i in range(64):
        p=geometry(percolation(g))
        b.writerow([24,i,'percolation']+rounded(p))
        if p[0]>=32:U.append(p)
    print("percolation usable absD triangleFails",len(U),round(mean(abs(a[3]-4) for a in U),6),sum(a[4]>1 for a in U))
