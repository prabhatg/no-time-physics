"""Exact rational Bernstein boxes for the root-normal overlap.
Each leaf supplies a fixed real X>1 witnessing a negative squared radical.
Entire r,rho rectangles follow from convexity. No floating signs."""
import sympy as s
from math import comb,lcm
from collections import Counter
from hashlib import sha256
import numpy as np
q,b,c,X,r,p=s.symbols('q b c X r p')
u=q*(b+c)
Y=X+u
B=r*(7-q*q-b*c-X*X-2*X*u)-3*p
V=2*(1-q*q)*(q+X*(b+c))**2+(1-b*b)*(2*q*X+c)**2+(1-c*c)*(2*q*X+b)**2
T=s.Poly(B**2+V+2*(1-X**2)*Y**2,q,b,c)
N=max(T.degree(z) for z in (q,b,c))
def transform(lo,hi):
    # k^th Bernstein coefficient for x^j on [lo,hi]
    A=[[sum(s.Rational(comb(i,d)*comb(j,d),comb(N,d))*lo**(j-d)*(hi-lo)**d
            for d in range(min(i,j)+1)) for j in range(N+1)] for i in range(N+1)]
    return A
def apply(v,M,axis):
    a=np.moveaxis(v,axis,0)
    return np.moveaxis(np.tensordot(M,a,axes=(1,0)),0,axis)
def integer(a):
    scale=lcm(*(s.denom(v) for v in a.flat))
    return np.array([int(v*scale) for v in a.flat],dtype=object).reshape(a.shape)
Z=integer(np.array(transform(-1,1),dtype=object))
# Subdivision matrices in Bernstein basis by midpoint averaging.
L=np.array([[comb(i,j)*2**(N-i) if j<=i else 0 for j in range(N+1)] for i in range(N+1)],dtype=object)
R=L[::-1,::-1]
def certify(r0,r1,p0,p1):
    xs=[s.Rational(i,8) for i in range(9,43)]
    v=np.zeros((len(xs),4,N+1,N+1,N+1),dtype=object)
    for j,(rr,pp) in enumerate([(r0,p0),(r0,p1),(r1,p0),(r1,p1)]):
        for abc,t in T.terms():
            h=s.Poly(t.subs({r:rr,p:pp}),X)
            for i,xx in enumerate(xs):v[i,j][abc]=h.eval(xx)
    v=integer(v)
    for axis in (2,3,4):v=apply(v,Z,axis)
    stats=Counter()
    digest=sha256()
    def bisect(v,box,level):
        lower=min(i*(j+k) for i in box[0] for j in box[1] for k in box[2])
        for i,X0 in enumerate(xs):
            if X0+lower>0 and v[i].max()<0:
                stats[level]+=1
                digest.update(str((box,X0)).encode())
                return
        if level>=24:raise ArithmeticError(box)
        d=level%3
        a,b=box[d];m=(a+b)/2
        for ends,mat in [((a,m),L),((m,b),R)]:
            bisect(apply(v,mat,d+2),box[:d]+[ends]+box[d+1:],level+1)
    bisect(v,[(s.Integer(-1),s.Integer(1))]*3,0)
    assert sum(s.Rational(j,2**i) for i,j in stats.items())==1
    print('r',r0,r1,'rho',p0,p1,'degree',N,'leaves',sum(stats.values()),'depths',sorted(stats.items()))
    print('DFS boxes and witnesses SHA256',digest.hexdigest())
certify(s.Rational(3,2),2,0,s.Rational(1,10))
