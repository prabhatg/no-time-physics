"""Two different moving source strips in the same unit-intensity frame of a Poisson lab."""
from sweep import *
from scipy.integrate import quad
from math import pi,sin,sqrt,exp
rng=np.random.default_rng(314665)
lengths=[1,2,4]
def draw(n,T):
    def box(b):
        count=rng.poisson(n*(T+4)**2/2)
        return rng.uniform(-2,T+2,(count,2))*np.array([b,1/b])
    X=box(1);Y=box(2)
    Y=Y[np.any((Y < -2)|(Y>T+2),axis=1)]
    V=np.vstack((X,Y))
    u,v=V[V[:,0].argsort()].T
    rank=ranks(np.argsort(np.argsort(v)))
    times=[];drives=[];geo=[]
    for b in [1,2]:
        a=u/b;c=v*b
        t=(a+c)/2;x=(a-c)/2
        times.append(t)
        def diamond(shift):return (a>shift)&(a<T+shift)&(c>-shift)&(c<T-shift)
        hits=[diamond(d) for d in [-2,-1,-.5,0,.5,1,2]]
        N=hits[3].sum()
        g=[]
        for j,L in enumerate(lengths):
            drives.append((abs(x)<L/2)&(t>0)&(t<T))
            A=hits[2-j];B=hits[4+j]
            g.append((N,A.sum(),B.sum(),(A&B).sum()))
        geo.append(g)
    h=np.array(drives,dtype=float).T.copy()
    y=apply(rank,h,.5/n)
    ans=[]
    for j,t in enumerate(times):
        a=(h[:,j*3:j*3+3]*y[:,j*3:j*3+3])
        W=[t*0+1,1-np.cos(2*pi*t/T)]+[s*T*np.exp(-s*t) for s in [.5,1,1/(4*n)]]
        out=np.asarray(W)@a/(n*T)
        ans.append(out.T)
    return len(u),np.array(ans),np.array(geo)
def abel(L,s):
    b=sqrt(1+s*s)
    return L*s*s/b**2+(1-exp(-b*L))/b**3
def exact(L,T):
    # Static plus Fourier transient. Absolute high-k remainder bounded by 1/(pi T cutoff^4)
    def pair(k,mode):
        w=sqrt(1+k*k);r=2*pi/T
        d=sin(w*T)/(w*T)
        if mode:
            d=.5*(np.sinc((w-r)*T/pi)+np.sinc((w+r)*T/pi))
            d=sin(w*T)/(w*T)-d
        return (L*np.sinc(k*L/(2*pi)))**2*d/(w*w*pi)
    return [1-exp(-L)+quad(pair,0,40,args=(mode,),epsabs=1e-9,limit=4000)[0] for mode in (0,1)]
def stats(x,target):
    return (x.mean(),x.std(ddof=1),x.std(ddof=1)/sqrt(len(x)),np.mean((x-target)**2)**.5)
for n,T,N in [(8,8,256),(16,16,192),(32,32,128),(2,40,128),(4,80,96),(8,160,64)]:
    data=[];geometry=[]
    for j in range(N):
        size,a,g=draw(n,T)
        data.append(a);geometry.append(g)
        for b in [0,1]:
            for i,L in enumerate(lengths):
                log('run',n,T,j,size,b+1,L,*g[b,i],*a[b,i])
    dataset=np.array(data);geo=np.array(geometry)
    for i,L in enumerate(lengths):
        static=1-exp(-L);rates=[.5,1,1/(4*n)]
        targets=exact(L,T)+[abel(L,s) for s in rates]
        tolerances=[1e-6,1e-6]+[L*exp(-s*T) for s in rates]
        for j,tag in enumerate(['flat','smooth','half','one','adaptive']):
            d=dataset[:,:,i,j]
            for b in (0,1,2):
                target=targets[j] if b<2 else 0
                x=d[:,b] if b<2 else d[:,0]-d[:,1]
                mean,sd,se,rmse=stats(x,static if b<2 else 0)
                fail=int(abs(mean-target)>6*se+(tolerances[j] if b<2 else 0))
                log('test',n,T,N,L,tag,b+1,target,mean,sd,se,rmse,fail)
        for b in (0,1):
            nc,na,nb,nh=geo[:,b,i].T
            clk=(2*nc/n)**.5
            dist=((na+nb)/n)**.5-(2*nh/n)**.5
            ok=clk>0
            norm=dataset[ok,b,i,0]*T/clk[ok]
            log('geometry',n,T,b+1,L,(~ok).sum(),*stats(clk,T),*stats(dist,L),*stats(norm,static))
