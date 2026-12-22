"""Post-lock extension. Rational outer bounds on 2 x 256 interpolation cells."""
from fractions import Fraction as Q
from data import raw,err
import z3 as z
from math import comb
def read(i,j,k):
    return (Q(str(raw[i,j]))+k*5*Q(str(err[i,j])))*Q(10)**[-6,-5,-4,-3,-2,0][i]
def interval(i,j,m):
    def at(k,t):
        return read(i,j,k)+(read(i,j+1,k)-read(i,j,k))*Q(t,256)
    return min(at(-1,t) for t in [m,m+1]),max(at(1,t) for t in [m,m+1])
def outer(I,j,m):
    (l,L),(b,B),(h,H)=[interval(i,j,m) for i in I]
    assert 0<l<L<b<B<h<H
    return (l*h/B**2/(1+L/b+L/h)**3,L*H/b**2*(1+L/h+B/h)**3,
            9*(b/H)/(1+L/h+B/h)**2,9*(B/h)*(1+L/b+L/h),B/h)
u,d=[[outer(I,j,m) for j in [0,1] for m in range(256)] for I in [[0,3,5],[1,2,4]]]
def end(A,i,func):return func(a[i] for a in A)
ratio=end(d,0,min)/end(u,1,max)
print('Qd lower, Qu upper, ratio lower',*(round(float(x),9) for x in [end(d,0,min),end(u,1,max),ratio]))
print('e2d lower, e2u upper',float(end(d,2,min)),float(end(u,3,max)))
assert end(d,2,min)>end(u,3,max)
s=Q(3,40)
cap=1/(1-2*s)**2/(1-s)**3
print('3 max s/b',float(3*end(d,4,max)),'exp exclusion',float(s-s*s/2))
print('shared Gaussian cap',cap,float(cap))
assert 3*end(d,4,max)<s-s*s/2
assert cap<Q('1.76')<Q('1.84')<ratio
# Bound all order-n coefficients of det(exp(2 t Gram)).
def reject(key,*constraints):
    solver=z.Solver()
    solver.add(*constraints)
    r=solver.check()
    print(key,r)
    assert r==z.unsat
x,y,c,n=z.Reals('x y c n')
reject('cubic floor',x>=0,y>=0,c<=(x+y-1)/2,x<=1,y<=1,3*x*y*(x+y)-6*c**3<z.Q(21,8)*x*y*(x+y))
reject('factorial comparison',n>=4,7*n*(n-1)*(n-2)<64)
# independent finite expansion checks, supplement the all-n proof
import sympy as sp
x,y,c=sp.symbols('x y c')
for n in range(2,15):
    series=sum(comb(n,k)*(x**k*y**(n-k)-c**n) for k in range(1,n))
    assert sp.expand(series-(x+y)**n+x**n+y**n+(2**n-2)*c**n)==0
print('coefficients checked n=2..14')
