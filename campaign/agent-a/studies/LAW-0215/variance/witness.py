import sympy as s
from flint import arb as A
import z3 as z
x=s.symbols('x',positive=True)
g=4*x/(1+x*x)**3
w=12*(1-x*x)/(1+x*x)
a=s.cancel(g*w/2)
# Fourier sine transform of s^3 exp(-s) via three integrations by parts
assert s.cancel(a-s.im(6/(1-s.I*x)**4).expand(complex=True))==0
assert s.integrate(g,(x,0,s.oo))==1
assert s.integrate(a,(x,0,s.oo))==2
print('Lag, signed density, squared row norm',g,s.factor(a),s.integrate(g*w*w/2,(x,0,s.oo)))
print('Linear coefficient residuals',s.factor(24*x-a),s.factor(a-24*x+120*x**3))
t=z.Real('x')
f=24*t*(1-t*t)
d=(1+t*t)**4
solver=z.SolverFor("QF_NRA")
solver.add(t>=0,z.Or(f>24*t*d,f<(24*t-120*t**3)*d))
print('lag bounds',solver.check())
assert solver.check()==z.unsat
k=A(16)
d=24*A(6)/10-24+120*A(24)/(2*k*k)
assert d<0
print('spatial derivative mismatch upper, times k^4',d.str(8))
G=s.diag(1,-1,-1,-1)
M=s.Matrix([[1,1,1,1],[1,-1,0,0],[0,0,1,0],[0,0,0,1]])
B=M.T*G*M
assert B.det()!=0 and all(B[i,i]==0 for i in range(4))
assert G*M*B.inv()*M.T*G==G
print('null Gram',B,'determinant',B.det())
from itertools import product
def norm(v):return sum(x*x for x in v)
ball={v for v in product(range(-1,2),repeat=3) if norm(v)<=1}
for v,n in [((0,0,0),7),((1,0,0),2),((1,1,0),2),((2,0,0),1)]:
 mids=[x for x in ball if norm([a-b for a,b in zip(v,x)])<=1]
 print('chamber displacement at t=2',v,'intermediate count',len(mids))
 assert len(mids)==n
 if n==7:assert sum(norm(x)==1 for x in mids)==6
