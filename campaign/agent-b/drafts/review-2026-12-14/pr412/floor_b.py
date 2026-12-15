# Agent B independent check of the LAW-0188 fixed-tip integer floor and the thinning average.
import numpy as np
from scipy import integrate
a=3*np.pi
print("continuum count a = 24*pi^2/(8*pi) =",24*np.pi**2/(8*np.pi), " 3*pi =",a)
floor=np.sqrt((a-9)*(10-a))/a
print(f"integer floor sqrt((a-9)(10-a))/a = {floor:.8f}")
# brute check: for any integer distribution with mean a, E(H-a)^2 >= (a-9)(10-a)
rng=np.random.default_rng(1)
best=1e9
for _ in range(20000):
    k=rng.integers(0,30,size=4); w=rng.random(4)
    # force mean a by mixing with the two neighbours 9 and 10
    m=(w*k).sum()/w.sum(); 
    vals=np.r_[k,9,10]; 
    # solve weights on 9,10 to bring mean to a when possible
    W=w.sum(); S=(w*k).sum()
    # choose t9,t10>=0 with (S+9t9+10t10)/(W+t9+t10)=a ; t10=x, t9=y
    for x in [0.0,1.0,5.0]:
        y=(S+10*x-a*(W+x))/(a-9)
        if y<0: continue
        p=np.r_[w,y,x]; p=p/p.sum()
        assert abs((p*vals).sum()-a)<1e-9
        best=min(best,(p*(vals-a)**2).sum())
print(f"min E(H-a)^2 over 20000 random integer laws with mean a: {best:.6f} >= {(a-9)*(10-a):.6f}: {best>=(a-9)*(10-a)-1e-12}")
# quadrature of E H for unit-duration 3+1 interval: mu(n) = 12 n int (v-u)^2 (1-Q)^(n-1)
def mu(n,p=1.0):
    f=lambda v,u:12*n*p*(v-u)**2*(1-p*((u*v)**2+((1-u)*(1-v))**2))**(n-1)
    val,err=integrate.dblquad(f,0,1,lambda u:u,lambda u:1,epsabs=1e-10,epsrel=1e-10)
    return val
for n in [128,512,2048,8192,32768,10**6]:
    print(f"n={n:>7d} quadrature E[H]={mu(n):.4f}")
# simulation: raw H and conditional thinned average Hhat
def sample(n):
    P=[]
    while len(P)<n:
        x=rng.uniform(-.5,.5,size=(3*n,4)); x[:,0]+=.5
        ok=np.linalg.norm(x[:,1:],axis=1)<np.minimum(x[:,0],1-x[:,0]); P.extend(x[ok])
    return np.array(P[:n])
def counts(P):
    n=len(P); below=np.zeros(n,int); above=np.zeros(n,int)
    for s in range(0,n,1024):
        Q=P[s:s+1024]
        dt=P[None,:,0]-Q[:,None,0]; dx=np.linalg.norm(P[None,:,1:]-Q[:,None,1:],axis=2)
        above[s:s+1024]=(dt>dx).sum(1); below[s:s+1024]=(-dt>dx).sum(1)
    return below,above
for n,hist in [(128,128),(512,128),(2048,96)]:
    raw=[];th1=[];th2=[]
    for _ in range(hist):
        b,u=counts(sample(n)); raw.append(((b==0)&(u==0)).sum())
        for p,store in [(.25,th1),(n**(-1/3),th2)]:
            store.append((p*(1-p)**(b+u)).sum())
    f=lambda x:np.sqrt(np.mean((np.array(x)-a)**2))/a
    print(f"n={n:>5d} hist={hist}: raw mean {np.mean(raw):.3f} relRMS {f(raw):.4f}; p=.25 mean {np.mean(th1):.3f} relRMS {f(th1):.4f}; p=n^-1/3 mean {np.mean(th2):.3f} relRMS {f(th2):.4f}")
# Poisson test: is the raw count's variance equal to its mean? Then relative RMS -> 1/sqrt(3 pi)
print(f"Poisson prediction for the raw asymptotic relative RMS: 1/sqrt(3 pi) = {1/np.sqrt(a):.4f}")
for n,hist in [(512,256),(2048,192),(8192,64)]:
    raw=[]
    for _ in range(hist):
        b,u=counts(sample(n)); raw.append(((b==0)&(u==0)).sum())
    raw=np.array(raw)
    print(f"n={n:>5d} hist={hist}: mean {raw.mean():.3f} var {raw.var(ddof=1):.3f} var/mean {raw.var(ddof=1)/raw.mean():.3f} relRMS {np.sqrt(np.mean((raw-a)**2))/a:.4f}")
