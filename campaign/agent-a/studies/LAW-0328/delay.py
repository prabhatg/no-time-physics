"""Thickened radial antichain as compressed shadows, with angular and matter marks."""
from source import *
from scipy.stats import sem,poisson
from scipy.linalg import solve_banded
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(32805)
Nref=np.sqrt(1-C)
def solve(r,h,S):
    w=(r[:-1]+r[1:])**2/(4*h)
    # linearly partition exact r^2-weighted element volume over both nodes
    a,b=r[:-1],r[1:]
    V=np.r_[h*(3*a*a+2*a*b+b*b)/12,0]+np.r_[0,h*(a*a+2*a*b+3*b*b)/12]
    k=3*C/(2*R**2)*S*V
    J=np.cumsum(k*0)
    n=np.ones_like(r)
    for i in range(len(w)):
        J[i]=J[i-1]+k[i]*n[i]
        n[i+1]=n[i]+J[i]/w[i]
    J[-1]=J[-2]+k[-1]*n[-1]
    # independent minimization via normal equation
    W=w.copy();diag=(W+np.r_[0,W[:-1]]+k[:-1])
    u=solve_banded((1,1),np.array([np.r_[0,-W[:-1]],diag,np.r_[-W[:-1],0]]),np.r_[np.zeros(len(W)-1),W[-1]*Nref])
    ns=n*Nref/n[-1]
    assert abs(u-ns[:-1]).max()<1e-9
    # exterior impedance terminal condition N_s + R_ext J_s = 1, independent of fixed surface N
    ext=2*(1-Nref)/(C*R)
    return 2*Nref*np.dot(h,(1/ns[1:]+1/ns[:-1])/2)
def slice(n):
    r=np.linspace(0,R,n+1);l=R*np.arcsin(np.sqrt(C)*r/R)/np.sqrt(C)
    # consecutive nodes share a random number of distinct future links
    hits=rng.poisson(4000*np.diff(l));assert hits.min()>0
    nodes=rng.permutation(n+1)
    order=np.c_[nodes[:-1],nodes[1:],hits];rng.shuffle(order)
    label=np.zeros_like(r);label[nodes]=r
    adj=[{} for _ in label]
    for a,b,num in order:adj[a][b]=num;adj[b][a]=num
    ix=[label.argmin()];steps=[]
    while len(ix)<=n:
        prev=ix[-2] if len(ix)>1 else -1
        ((j,k),)=[(j,k) for j,k in adj[ix[-1]].items() if j!=prev]
        steps.append(k/4000);ix.append(j)
    u=label[ix]/R;h=np.array(steps)
    f,a,A,B,I,m=fields(u)
    out=[sum(h)]
    for q in [0,.6,1.]:
        p=2*q*a
        t=p+u/2*(-2*q*alpha*u+(1+p)*A*(1+3*p))
        out.append(solve(label[ix],h,1+p+2*t))
    return [*out,out[2]-out[1],out[3]-out[1]]
from scipy.integrate import quad
def integrand(u,q):
    f,a,A,B,I,m=fields(u)
    return 2*R/np.sqrt(f)*(f/(1-C))**.25*np.expm1(2*I*q)
def bound(q):
    ctx.prec=130
    c=arb(1)/5
    N=32768
    res=arb(0)
    for j in range(N):
        u=arb(2*j+1,1)/(2*N)
        f=1-c*u*u
        I=arb(3)/160*(1-u*u+4*((1-c)/f).log())
        res+=20/(f*(1-c)).sqrt().sqrt()*(2*I*q).expm1()
    res/=N
    assert res>0 and res.rad()<arb('.0001')
    print('Arb bound',res.str(12))
for q in (.6,1.):bound(arb(3)/5 if q<1 else arb(1))
ref=np.array([quad(integrand,0,1,args=(q,))[0] for q in (.6,1.)])
print('ref',*ref)
for n in [64,256]:
    Y=np.array([slice(n) for i in range(128)])
    print('n length time0 time60 time100 diff60 diff100',n)
    print('mean',*Y.mean(0))
    print('SE',*sem(Y))
    assert (abs(Y.mean(0)[-2:]-ref)<5*sem(Y)[-2:]+.001).all()
    np.savetxt('delay%d.dat'%n,Y,fmt='%.14g')
for scale in (1.,2.):
    # fixed angular atomic frequency 7 vs intrinsic gap that scales inversely
    print('unwrapped atomic cycles, scaled cycles',7*scale*ref[1]/(2*pi),7*ref[1]/(2*pi))
