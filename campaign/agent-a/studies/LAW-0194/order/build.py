"""Untrusted proposal. Solve the ASS difference conditions by a nullspace."""
import json
from math import comb
import sympy as s
import numpy as np
from shared import get
from common import intervals
from proposal import proposal, P

def fit(d,b):
    e=s.Rational(3,100)
    q=1-e
    def entry(i,j):
        return sum(comb(r,i)*comb(i,r-j)*q**(2*r-i-j)*e**(i+j+2)/(1-q*q)**(r+1)
                   for r in range(max(i,j),i+j+1))
    b=s.Matrix(b+[0,0])
    G=s.Matrix([[entry(i,j) for i in range(len(b))] for j in range(len(b))])
    x=s.Symbol('x')
    vec=s.Matrix([s.rf(x,i)/s.factorial(i) for i in range(len(b))])
    roots=[s.Rational(i,d//2) for i in range(1,d//2+2)]
    m=s.Matrix.hstack(*[vec.subs(x,r) for r in roots],
                      *[vec.diff(x).subs(x,r) for r in roots[-2:]])
    u,=m.T.nullspace()
    a=b-u*(b.dot(G*u)/u.dot(G*u))
    return list(map(str,a))

def witness(b,k,R):
    v=[int(x.p)*pow(int(x.q),-1,P)%P for x in map(s.Rational,b)]
    e=3*pow(100,-1,P)%P
    tab=[e*sum(w*comb(r,j)*pow(e,j,P)*pow(1-e,r-j,P)
               for j,w in enumerate(v) if j<=r)%P for r in range(k.max()+1)]
    I=np.flatnonzero(R.any(0)&R.any(1))
    return proposal(R*np.array(tab)[k],I[len(I)//2])

out=[]
for d,b in [(2,[2,-4,2]),(4,[1,-9,16,-8])]:
    a=fit(d,b)
    c=[str((5*x-s.Rational(y))/4) for x,y in zip(b+[0,0],a)]
    rows=[]
    for n in (128,256,512,1024):
        _,R=get(d,n,0)
        k=intervals(R)
        rows.append([n,witness(b,k,R),witness(a,k,R),witness(c,k,R)])
    out.append([d,a,c,rows])
print(json.dumps(out,indent=2))
