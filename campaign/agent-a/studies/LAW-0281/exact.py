"""Laurent polynomial contraction. Integer arrays with at most three Fourier indices per link."""
import numpy as np
import sympy as sp
from lattice import tests,sgn,i,j,k,l,r,eps
from itertools import product
from flint import arb as R,ctx
ctx.prec=130
xi,Z=sp.symbols('T Z',nonzero=True)
e=eps.astype('int64')
def wedge(a,b):return np.einsum('ijkl,rk,rl->rij',e,a,b)
I,J,K,L,M=[a.astype('int64') for a in [i,j,k,l,r]]
W=wedge(L-I,M-I)
def edge(a,b,n,h):
    # dictionary (phase exponent, degree in T) -> twice first variation of spin link
    s=a@n;t=b@n
    w=(b-a)@h
    spin=w[:,:,None]*n[None,None,:]-n[None,:,None]*w[:,None,:]
    out={}
    for d in range(3):
        wt=(2//np.where(t==s,1,t-s))*((t==d)*1-(s==d)*1)
        out[d,0]=spin*wt[:,None,None]
        out[d,1]=2*spin*((s==t)&(s==d))[:,None,None]
    return out
def exact(n,h):
    n=n.astype('int64');h=h.astype('int64')
    a,b,c=[edge(v,w,n,h) for v,w in [(I,J),(J,K),(K,I)]]
    # four times first variation of coframe
    def df(d):
        gen=edge(I,d,n,h)
        r=d-I
        return {(j,k):np.einsum('nij,nj->ni',g,r)+
                (0 if k else 2*(((d@n==j)*1+(I@n==j)*1)[:,None]*(r@h))) for (j,k),g in gen.items()}
    dl= df(L);dm=df(M)
    B={u:wedge(dl[u],M-I)+wedge(L-I,dm[u]) for u in a}
    terms={}
    # eight times quadratic term. Antisymmetric commutators can contract with 2W
    for u,v in product(a,a):
        cb=a[u]@(b[v]+c[v])+b[u]@c[v]
        coeff=sgn@((2*cb*W+(a[u]+b[u]+c[u])*B[v]).sum(axis=(1,2)))
        key=(u[0]-v[0],u[1]+v[1])
        terms[key]=terms.get(key,0)+int(coeff)*(-1)**v[1]
    f=-sum(value*Z**m*xi**p for (m,p),value in terms.items())/(240*8*int(n@n)*int((h*h).sum()))
    return sp.factor((f+f.subs({Z:1/Z,xi:-xi},simultaneous=True))/2)
axis,diag=exact(*tests[0]),exact(*tests[2])
print('axis numerator',axis,'diagonal numerator',diag)
for j,(n,h) in enumerate(tests):
    f=exact(n,h)
    print('probe',j+1,f)
    assert f==([axis]*2+[diag]*2+[0]*5)[j]
for j in [2,3,8]:
    n,h=tests[j];u=np.array([1,-1,1,1])
    # n=(1,-1,0,0) has phase indices -1..1
    I[:,0]+=1;J[:,0]+=1;K[:,0]+=1;L[:,0]+=1;M[:,0]+=1
    f=exact(n*u,h*np.outer(u,u))
    print('reflected',j+1,f)
    assert f==[axis,axis,0][[2,3,8].index(j)]
    I[:,0]-=1;J[:,0]-=1;K[:,0]-=1;L[:,0]-=1;M[:,0]-=1
# Check the coefficient of an arbitrary uniform second-order spin-link perturbation
for u in set(map(tuple,np.vstack([J-I,K-J,I-K]))):
    d=np.array(u)
    def sgnmatch(delta):
        return np.all(delta==d,axis=1).astype(int)-np.all(delta==-d,axis=1).astype(int)
    weight=sgn*(sgnmatch(J-I)+sgnmatch(K-J)+sgnmatch(I-K))
    assert not np.any(np.einsum('i,iab->ab',weight,W))
print('flat link tadpole vanishes on each displacement')
