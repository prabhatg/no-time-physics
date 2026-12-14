"""Charged map through order two on the repaired jet."""
from mixed import *
import sympy as s
base=Base('0111')
M=base.M
V,dec=compute(M,False)
B,C=list(V[1]),list(V[2])
image=Span()
for u in basis(False)[1]:image.push(M.transfer(u),{u:-1})
def solve(w):
    left,q=image.reduce(M.retract(w),{})
    assert not left
    z=combine([M.transfer(u,True) for u in q],q.values())
    p=w
    for n in range(7):
        h=H(p)
        if not h:break
        add(z,h,sign(n))
        p=M.delta(h)
    test=M.delta(z);add(test,cech(z));assert test==w
    return z
def project(w):
    closed(M,w)
    left,r=dec[2].reduce(M.retract(w),{})
    assert not left
    return s.Matrix([r.get(k,0) for k in C])
a=combine([base.A[i] for i in (16,21,24)],[1,3,1])
z=base.solve(mul(a,a))
b=combine([base.A[i] for i in (2,4)],[1,1])
h=combine([base.A[i] for i in (7,17)],[Q(5,2),1])
theta=s.real_root(2,3)
D=s.QQ.algebraic_field(theta)
def rank(m):
    return s.polys.matrices.DomainMatrix.from_Matrix(m).convert_to(D).rank()
for k in [0,2,1]:
    U=[include(u) for u in B if char(u)==k]
    first=s.Matrix.hstack(*(project(mul(a,p)) for p in U))
    cols=[]
    for y in first.nullspace():
        p=combine(U,y)
        w=mul(a,solve(mul(a,p)))
        add(w,mul(z,p))
        cols.append(-project(w)+3*theta/2*project(mul(b,p))-3*theta**2/2*project(mul(h,p)))
    total=rank(first.row_join(s.Matrix.hstack(*cols)))
    print('character',k,'first',first.rank(),'through two',total)
