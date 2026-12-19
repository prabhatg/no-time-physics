"""Exact integration of a fundamental two-way pair on a Hasse cycle."""
from fractions import Fraction as F
from itertools import permutations,product
from math import prod,log,asinh
import numpy as np
from functools import lru_cache
def mul(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items():c[i+j]=c.get(i+j,0)+x*y
    return {k:v for k,v in c.items() if v}
def path(m,edges):
    # matching partition on len(edges)+1 vertices
    a,b=1,m
    for w in edges:a,b=b,m*b+w*w*a
    return b
def cycle(m,edges):
    return path(m,edges[:-1])+edges[-1]**2*path(m,edges[1:-2])
def weights(p,q,rank):
    a=[1]*p;b=[1]*q
    if rank:a[-1]=q;b[0]=p
    return a+b[::-1]
def poly(p,q,m,rank):
    f={0:1}
    for n,k in [(p,q),(q,p)]:
        w=weights(n,k,rank)
        A=cycle(m,w);B=prod(w)
        g={0:A,1:(-1)**(n-1)*B,-1:(-1)**(k-1)*B}
        f=mul(f,mul(g,{-i:v for i,v in g.items()}))
    assert all(x==f[-j] for j,x in f.items())
    return f,A,B
perm=list(permutations(range(3)))
def sign(p):return (-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
# Weyl integral for a Schur character lambda. One antisymmetrizer cancels 3!.
def su(f,lam):
    z=0
    for p in perm:
        g=[lam[i]+p[i]-i for i in range(3)]
        z+=sign(p)*sum(prod(f.get(k-a,0) for a in g) for k in range(max(g)-4,min(g)+5))
    return z
def observables(f):
    Z=su(f,[0,0,0])
    assert Z>0
    return [F(sum(x for j,x in f.items() if (j+1)%3==0),sum(x for j,x in f.items() if j%3==0)),
            F(f.get(1,0),f[0]),
            *[F(su(f,L),d*Z) for d,L in [(3,[1,0,0]),(8,[2,1,0]),(6,[2,0,0])]]]
def direct(m,p,q,rank,z):
    a=weights(p,q,rank)
    H=np.zeros((p+q,p+q),complex)
    for j,y in enumerate(a):
        H[(j+1)%len(a),j]=y*(1 if j<p else -1)*(z if j==0 else 1)
    H=H-H.conj().T
    s,t=np.linalg.slogdet(m*np.eye(p+q)+H)
    return s*np.exp(t)
def enumcheck(f):
    # Full Weyl sum on diagonal torus at roots of unity; avoid large floating integers.
    n=19
    t=np.exp(2j*np.pi*np.arange(n)/n)
    x,y=np.meshgrid(t,t)
    z=1/(x*y)
    def density(x):return sum(float(F(v,f[0]))*x**j for j,v in f.items()).real
    w=abs((x-y)*(y-z)*(z-x))**2*density(x)*density(y)*density(z)
    u=x+y+z
    return [np.average(h,weights=w) for h in [u.real/3,(abs(u)**2-1)/8,(u*u-u.conj()).real/6]]
def line(*xs):print(*(format(x,'.12g') if isinstance(x,float) else x for x in xs))
if __name__=='__main__':
    for rank in (0,1):
        for m in (1,2,4):
            points=list(product(range(2,9),repeat=2))+[(h,h) for h in list(range(9,33))+[48,64,96]]
            for p,q in points:
                f,a,b=poly(p,q,m,rank)
                ans=observables(f)
                if p<=8 and q<=8:
                    for z in [1,-1,1j,np.exp(.37j)]:
                        g=a+b*((-1)**(p-1)*z+(-1)**(q-1)/z)
                        assert abs(direct(m,p,q,rank,z)-g)<1e-8*max(1,abs(g))
                    assert np.max(abs(np.array(enumcheck(f))-np.array(list(map(float,ans[2:])))))<1e-8
                line('exact',rank,m,p,q,*ans)
                if p==q:
                    rate=[(log(x.denominator)-log(abs(x.numerator)))/(p+q) if x else 'zero' for x in ans[2:]]
                    line('balanced',rank,m,p,p+q-2,*map(float,ans[2:]),*rate,asinh(m/2))
    # Open path inverse endpoint (tridiagonal cofactor)
    for m in (1,2,4):
        for n in (8,16,32,64,128,256):
            line('open',m,n,log(path(m,[1]*n))/n,asinh(m/2))
    # Three arms, Z3 Haar after setting first arm to 1.
    # rank denominators from the two mutually reversed middle antichain ranks.
    # Each 5x5 chiral star reduces to a 2x2 Gram matrix on the endpoints.
    for rank in [0,1]:
        for m in (1,2,4):
            Z=W=0
            for i,j in product(range(3),repeat=2):
                z=(0,i,j);w=[1,2,3] if rank else [1,1,1]
                y=[v*u for v,u in zip(w,w[::-1])]
                norm2=sum(y[k]*y[l]*(2 if z[k]==z[l] else -1) for k,l in product(range(3),repeat=2))//2
                val=m*((m*m+sum(v*v for v in w))**2-norm2)
                assert val>0
                Z+=val**4
                W+=val**4*(2 if j==0 else -1)
            line('theta',rank,m,F(W,2*Z))
