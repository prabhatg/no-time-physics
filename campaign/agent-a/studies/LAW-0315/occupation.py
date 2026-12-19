"""Exploratory use of identical hosts to count occupied pairs, plus minimal examples."""
from pairs import np,ck,log,solve,transport,kernel,loss
from fractions import Fraction as F
from itertools import permutations
from math import pi,exp
def number(Z):
    l=np.linalg.eigvalsh(Z.conj().T@Z)
    assert l.min()>-1e-9
    return (l/(1+l)).sum(),np.log1p(l).sum()
for n in [1,2,3,4]:
    maximum=0
    for r in permutations(range(n)):
        v=np.array(r);C=np.triu(v[:,None]<v[None,:]).astype(float)
        G=solve(C,-.5)
        for j in range(n):
            T=transport(None,v,np.eye(n)[j])
            Z=kernel(C*np.exp(2j*pi/3*T),G,-.5)
            maximum=max(maximum,loss(Z))
    log('n max loss',n,maximum)
    if n<=3:ck(maximum,0)
    else:ck(maximum,2*np.log(1.75))
v=np.array([0,2,1,3]);C=np.triu(v[:,None]<v[None,:]).astype(float)
T=transport(None,v,np.array([0,0,1,0]))
for m in [F(0),F(1,2),F(1),F(2)]:
    a=m*m;c=-a/2
    P=(1+3*a*a*c*c)**(-6)
    U=C*np.exp(2j*pi/3*T)
    ck(3*loss(kernel(U,solve(C,float(c)),float(c))),-np.log(float(P)))
    W=(F(9)-P/2)/(9+P)
    log('four sites rho1 m P0 conditioned W',m,P,W,float(W))
# Repeat random draws and verify both losses on each against the archived data.
rng=np.random.default_rng(31503)
it=(row.split() for row in open('pairs.log') if row.startswith('run '))
for n in [2,4,8]:
    sigma=.15*n
    for b in [1,4,16]:
        rows=[]
        for j in range(512):
            N=rng.poisson(8*n)
            t,x=rng.uniform(size=(2,N));x*=8
            s=rng.choice([-1,0,1],N,p=[.05,.9,.05])
            u=(t+x)*b;v=(t-x)/b
            p=u.argsort();u,v,z=u[p],v[p],s[p]
            C=np.triu(v[:,None]<v[None,:]).astype(float)
            c=-.5/n;G=solve(C,c)
            nf,lf=number(kernel(C*np.exp(-.5j*sigma*v[:,None]*(u[None,:]-u[:,None])),G,c))
            nc,lc=number(kernel(C*np.exp(2j*pi/3*transport(u,v,z)),G,c))
            ck(list(map(float,next(it)[1:7])),[n,b,j,N,3*lc,lf],1e-8)
            assert nf<=lf+1e-9 and nc<=lc+1e-9
            rows.append([nf/8,nc/8])
            if j%128==127:log('block',n,b,j,*np.sum(rows[-128:],0),*(np.square(rows[-128:]).sum(0)))
        val=np.mean(rows,0);se=np.std(rows,axis=0,ddof=1)/np.sqrt(512)
        if b==1:mu,err=val,se
        log('mean n b dirac field vortex SEs z',n,b,sigma/(2*pi)*exp(-pi/sigma),*val,*se,*((val-mu)/np.hypot(se,err)))
