"""Rational tensor Bernstein certificates for constant reflection-compatible link phases."""
import sympy as s
from math import comb
from functools import lru_cache
x,v=s.symbols('x v')
u=(17-3*v-2*x*x)/(4*x)
a=3*(1-v*v)/2
d=2*x*x*(4-u*u)
g=2*(x*x-1)*(x+u)**2-a-d-s.Rational(49,4)
def bernstein(F,lo,hi,v0,v1):
    f=s.Poly(F,x,v)
    n,m=f.degree_list()
    def matrix(n,lo,hi):
        return s.Matrix(n+1,n+1,lambda i,j:sum(s.Rational(comb(i,k)*comb(j,k),comb(n,k))
              *lo**(j-k)*(hi-lo)**k for k in range(min(i,j)+1)))
    coeff=s.Matrix(n+1,m+1,lambda i,j:f.nth(int(i),int(j)))
    return matrix(n,lo,hi)*coeff*matrix(m,v0,v1).T
def certify(f):
    # Split until all tensor coefficients are strictly positive.
    def split(l,h,v0,v1,depth):
        M=bernstein(f,l,h,v0,v1)
        if min(M)>0:return [(l,h,v0,v1,min(M))]
        assert depth<14
        if depth%2:return split(l,h,v0,(v0+v1)/2,depth+1)+split(l,h,(v0+v1)/2,v1,depth+1)
        return split(l,(l+h)/2,v0,v1,depth+1)+split((l+h)/2,h,v0,v1,depth+1)
    boxes=split(s.Rational(13,10),s.Integer(6),s.Integer(-1),s.Integer(1),0)
    print('certified lower bounds over v in [-1,1] for polynomial',s.factor(f))
    for l,h,v0,v1,b in boxes:print('X',l,h,'v',v0,v1,'lower',b)
certify(s.cancel(8*x**2*g))
certify(s.cancel(64*x**4*(g**2-4*a*d)))
# spatial frame and four tilted projections
F=s.Matrix([[1,-1,0,0],[0,0,1,1],[0,0,1,-1]])
G=s.Matrix([[1,-1,2,0],[1,-1,-2,0],[1,-1,0,2],[1,-1,0,-2]])/2
normal=s.Matrix([1,1,0,0])
assert F.T*F==G.T*G==2*s.eye(4)-normal*normal.T
print('spatial and tilted frame operators exact')
