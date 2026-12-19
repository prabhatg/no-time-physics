"""Exact enumeration of finite patches. Positive weights evaluated numerically."""
from field import setup,save
from itertools import permutations,product
from math import factorial,exp
from scipy.special import logsumexp,softmax
import numpy as np

def layer(p):
    # Comparable pairs in a two-coordinate order.
    n=len(p);L=[0]*n
    for i in range(n):
        for j in range(i+1,n):
            if p[i]<p[j]:
                L[sum(p[i]<p[k]<p[j] for k in range(i+1,j))]+=1
    return n-2*L[0]+4*L[1]-2*L[2],L[0]
def prior(n):
    s,k=np.array([layer(p) for p in permutations(range(n))]).T
    assert len(s)==factorial(n)
    return (n*np.log(5)-np.log(factorial(n))+logsumexp(-.05*s)-np.log(len(s)),softmax(-.05*s)@k)
grid=range(3,8)
data={n:prior(n) for n in grid}
N=np.array(list(product(grid,repeat=3)))
W=N/5
logprior=np.array([sum(data[i][0] for i in n) for n in N])
links=np.array([data[i][1] for i in N[:,1]])
def patch(w,alpha,m,q):
    a=w**alpha;rate=w**(1-alpha)
    v=(np.r_[0,a]+np.r_[a,0])/2
    r=np.r_[rate[0],(rate[1:]+rate[:-1])/2,rate[-1]]
    X,_,i,j,b=setup(4)
    flux=X+.25*(-1.)**np.arange(3)
    charge=np.diff(flux,axis=1,prepend=0,append=0)
    mass=charge@(r*(-1.)**np.arange(4))*m
    G=np.diag(mass+.5*(X+[0,q,0])**2@w)
    G[i,j]=-rate[b]/(2*np.sqrt(v[b]*v[b+1]))
    return logsumexp(-2*np.linalg.eigvalsh(G))
rows=[]
for m,alpha in product([.02,1],[0,.5,1]):
    z={q:np.array([patch(w,alpha,m,q) for w in W]) for q in (0,1,-1)}
    obs=np.array([N[:,1],N[:,0],W[:,1]**(1-alpha),W[:,1]**alpha,links,N[:,1]**2,N.sum(1)]).T
    for fixed,lam in [(0,0),(0,.1),(1,0)]:
        lp=logprior-lam*N.sum(1)
        if fixed:lp=np.where(N.sum(1)==15,lp,-np.inf)
        def stats(q,c):
            return softmax(lp+z[q]-2*c*q*q*W[:,1])@obs
        init=stats(0,0);sd=np.sqrt(init[5]-init[0]**2)
        for c in [-1,0,1]:
            u=stats(1,c);v=stats(-1,c);delta=.5*(u+v)-init
            assert abs(delta[1]*2+delta[0]-delta[6])<1e-10
            if fixed:assert abs(delta[6])<1e-10
            if alpha==1:assert abs(delta[2])<1e-12
            if alpha==0:assert abs(delta[3])<1e-12
            rows.append([m,alpha,fixed,lam,c,*init,sd,*delta,u[0],v[0]])
            print(m,alpha,fixed,lam,c,*('%.8f'%t for t in [init[0],sd,*delta[:5],delta[6]]))
            if c==0:
                for q in (1,-1):
                    variance=stats(q,0)[5]-stats(q,0)[0]**2
                    derivative=(stats(q,1e-5)[0]-stats(q,-1e-5)[0])/2e-5
                    assert abs(derivative+2*variance/5)<1e-8
save('feedback.dat',rows)
