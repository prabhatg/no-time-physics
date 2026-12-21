"""Two ordered blocks. The read() and judge() functions do not share labels."""
import numpy as np
from scipy.stats import beta
from math import pi
rng=np.random.default_rng(373471)
PAIR=np.triu_indices(6,1)
N=4096
def generate_chain(points):
    d=points[:,None,:,:]-points[:,:,None,:]
    s=d[...,0]**2-np.sum(d[...,1:]**2,axis=-1)
    assert np.all(s[:,PAIR[0],PAIR[1]]>0)
    return np.triu(s*s,1)
def cells(v):
    # For a point whose last preceding tag is i and first subsequent tag is j
    c=v.copy()
    c[:,:-1]-=v[:,1:]
    c[:,:,1:]-=v[:,:,:-1]
    c[:,:-1,1:]+=v[:,1:,:-1]
    assert np.min(c)>=0
    return c
def combine(c):
    return np.cumsum(np.cumsum(c[:,::-1],axis=1)[:,::-1],axis=2)
def count(points,rate):
    expected=generate_chain(points)
    c=cells(expected)
    assert np.max(abs(combine(c)-expected))<1e-8
    return combine(rng.poisson(rate*c))
def cloud():
    P=np.zeros((6,4))
    P[:,0]=[0,1,2,3,4,5.5]
    P[1:4,1:]=.56*np.eye(3)
    P[5,1]=.65
    n=200000
    # Sample a double cone in its rest frame, then boost to an off-axis tip.
    tau=np.sqrt(5.5**2-.65**2)
    cap=tau/2*rng.random(n)**.25
    t=np.where(rng.random(n)<.5,cap,tau-cap)
    z=rng.normal(size=(n,3))
    z*=((cap*rng.random(n)**(1/3))/np.linalg.norm(z,axis=1))[:,None]
    t,z[:,0]=(5.5*t+.65*z[:,0])/tau,(.65*t+5.5*z[:,0])/tau
    past=[];future=[]
    for r in P:
        R=np.linalg.norm(z-r[1:],axis=1)
        past.append(t-r[0]>R)
        future.append(r[0]-t>R)
    emp=np.array(past,dtype=float)@np.array(future,dtype=float).T/n
    theory=generate_chain(P[None])[0]
    err=np.max(abs(emp-theory/theory[0,-1]))
    assert err<.006
    print('direct cloud max abs error %.7f'%err)
def gram(S,a,b):
    g0=S[:,0,1:]
    G=(g0[:,:,None]+g0[:,None,:]-S[:,1:,1:])/2
    D=a-b
    u=(D[:,0,None]-D[:,1:])/2
    return G,u
def clock(ticks):
    # The input arrays hold only counts. The diagonal and lower triangles are zero.
    t=np.full(len(ticks),np.nan)
    ok=(ticks>0).all(axis=1)
    t[ok]=(ticks[ok,1]/ticks[ok,0])**.25
    return t
def spatial(c1,c2):
    S=np.sqrt((c1+c2)[:,:5,:5])
    S=S+np.swapaxes(S,1,2)
    a=np.sqrt(2*c1[:,:5,5]);b=np.sqrt(2*c2[:,:5,5])
    G,u=gram(S,a,b)
    e=np.linalg.eigvalsh(G)
    indexes=np.triu_indices(5,1)
    ok=(e[:,2]<0)&(e[:,3]>0)&(np.min(a*b,axis=1)>0)&(np.min(S[:,indexes[0],indexes[1]],axis=1)>0)
    L=np.full(len(c1),np.nan)
    ii=np.flatnonzero(ok)
    if len(ii):
        # Near-singular rounding can make even a formal inverse unreliable.
        i=ii[np.min(abs(e[ii,:]),axis=1)>1e-12*e[ii,-1]]
        v=np.linalg.solve(G[i],u[i,:,None])[:,:,0]
        L2=-np.sum(v*u[i],axis=1)
        j=i[L2>0]
        L[j]=np.sqrt(L2[L2>0])
    return L
def read(ticks,c1,c2):
    raw=spatial(c1,c2)
    L=np.full(len(ticks),np.nan)
    i=ticks[:,0]>0
    L[i]=raw[i]/ticks[i,0]**.25
    return clock(ticks),L,raw
def compare(earlier,later):
    t0,L0,d0=read(*earlier)
    t1,L1,d1=read(*later)
    T=t1/t0;D=L1/L0
    return T,D,T<.9999,D>1.005,d1/d0
def design(n):
    # Return unlabeled reader inputs separately from hidden truth.
    labels=np.repeat(np.arange(4),N)
    rng.shuffle(labels)
    m=len(labels)
    ticks=3*rng.uniform(.95,1.05,size=(m,2))
    p=np.zeros((m,6,4))
    p[:,:5,0]=np.arange(5)
    p[:,[1,2,3],[1,2,3]]=rng.uniform(.48,.62,size=(m,3))
    p[:,5,0]=rng.uniform(5.4,5.6,m)
    unit=rng.normal(size=(m,3))
    sep=unit/np.linalg.norm(unit,axis=1)[:,None]*rng.uniform(1,1.5,(m,1))
    out=[]
    for phase in [0,1]:
        clocks=ticks.copy()
        clocks[:,1]/=1+.0002*(labels%2)*phase
        ct=rng.poisson(n*clocks**4)
        p[:,5,1:]=sep/2*(1+.01*(labels//2)*phase)[:,None]
        A=count(p,n/2)
        p[:,5,1:]*=-1
        B=count(p,n/2)
        out.append((ct,A,B))
    return out,labels
def interval(k,ncases=60):
    a=.05/(2*ncases)
    return (beta.ppf(a,k,N-k+1) if k else 0,beta.ppf(1-a,k+1,N-k) if k<N else 1)
def judge(n,results,truth):
    T,D,f,l,s=results
    for j in range(4):
        i=truth==j
        t=(f[i]==j%2)&(abs(T[i]-1/(1+.0002*(j%2)))<.0001)
        d=(l[i]==j//2)&(abs(D[i]-1-.01*(j//2))<.005)
        ks=[int(x.sum()) for x in (t,d,t&d)]
        vals=['%d[%.5f,%.5f]'%(k,*interval(k)) for k in ks]
        raw=(abs(s[i]-1-.01*(j//2))<.005)&((s[i]>1.005)==(j//2))
        m=int(raw.sum())
        print(n,j,int(np.isnan(T[i]).sum()),int(np.isnan(D[i]).sum()),*vals,
              'raw %d[%.5f,%.5f]'%(m,*interval(m,20)))
        if n==2**24:assert m==N
        if n==2**24:assert all(interval(k)[0]>.99 for k in ks)
        if n==256:assert ks[2]/N<.95
def rivals():
    S=np.zeros((1,5,5));S[0]=(np.arange(5)[:,None]-np.arange(5)[None,:])**2
    a=np.array([(5.5-n)**2-.6**2 for n in range(5)])[None]
    G,u=gram(S,a,a)
    assert np.linalg.matrix_rank(G[0])==1 and not np.any(u)
    print('collinear same anchors and endpoint intervals, distinct separations',.6,1.2)
    # The same normalized Poisson cloud, transformed by a patchwise homothety
    rise=1.01**4
    assert abs(rise**.25-1.01)<1e-15
    print('uniform intensity rival raw length vs X-normalized',rise**.25,rise**.25/rise**.25)
    for k in (1.01,1/1.0002):
        intensity=1/k**4
        assert abs(k**4*intensity-1)<1e-15
        print('exact coupling dilation %.10f intensity ratio %.10f'%(k,intensity))
if __name__=='__main__':
    cloud()
    print('per class',N,'columns unit_mean label missing_time missing_distance time_length_joint_with_simultaneous95')
    for n in (.01,256,2**14,2**20,2**24):
        records,key=design(n)
        judge(n,compare(*records),key)
    rivals()
