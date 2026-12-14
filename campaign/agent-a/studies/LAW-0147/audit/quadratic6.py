"""Order-six test for arbitrary quotient-invariant corrections."""
import sympy as s
from itertools import combinations_with_replacement
from rescue import base, J, H, h, p, x, a, r, G0
from variation import combine, add, mul
from physics.fterms import dual_vector

K=s.Matrix.hstack(*J.nullspace())
assert J==J.T and K.shape==(26,15)
v=s.Matrix([a[u] for u in x])
vectors=K.columnspace()
def terms(z):
    return [(i,str(c)) for i,c in enumerate(z) if c]
def weight(w):
    return s.Matrix([sum(c*t for c,t in zip(w,g))%3 for g in G0])
def rep(b):
    ws={tuple(weight(H[i])) for i,c in enumerate(b) if c}
    assert len(ws)==1
    return s.Matrix(ws.pop())
u=rep(v)
E=weight((0,0,0,0,2))
assert not any((rep(h)-E)%3)
ws=list(map(rep,vectors))
pairs=[(i,j) for i,j in combinations_with_replacement(range(15),2)
       if not any((ws[i]+ws[j]+2*u)%3)]
print('basis',list(map(terms,vectors)))
print('polarizations',pairs)
assert len(pairs)==8
A=base.A
duals=[dual_vector(t) for t in A]
def trace(z):
    return s.Matrix([sum(c*z.get(k,0) for k,c in d.items()) for d in duals])
def cross(b,c):
    z=mul(b,c)
    add(z,mul(c,b))
    return z
def plus(*values):
    result={}
    for value in values:add(result,value)
    return result
alpha=combine(A,v)
z=base.solve(mul(alpha,alpha))
w=base.solve(cross(alpha,z))
assert not any(trace(plus(cross(alpha,w),mul(z,z))))
from functools import cache
@cache
def col(i):
    b=combine(A,vectors[i])
    zi=base.solve(cross(alpha,b))
    ti=base.solve(plus(cross(b,z),cross(alpha,zi)))
    return b,zi,ti
for i,j in [(6,9),(6,13),(6,14),(10,10)]:
    b,bi,bii=col(i)
    c,ci,cii=col(j)
    zij=base.solve(cross(b,c))
    src=plus(cross(alpha,zij),cross(b,ci),cross(c,bi))
    tij=base.solve(src)
    raw=plus(cross(alpha,tij),cross(b,cii),cross(c,bii),cross(z,zij),cross(bi,ci))
    print('D2p4',i,j,'raw',terms(trace(raw)/(1+(i==j))),'reduced',terms(K.T*trace(raw)/(1+(i==j))),flush=True)
