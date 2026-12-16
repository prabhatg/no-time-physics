from masks import read,radii
from flint import arb as A
from sympy import symbols,diff
from z3 import Reals,SolverFor,unsat
s,t=symbols('s t')
b=(1-s*s)**4
for j in range(4):
    for v in (-1,1):assert diff(b,s,j).subs(s,v)==0
x,y=Reals('x y')
w=SolverFor('QF_NRA')
w.add(x>=-1,x<=1,1+(1-x*x)**4/3<1)
assert w.check()==unsat
q=read('original.csv')
points=[a for row in read('masks.csv') for g in radii(q[row['key']]) for a in g]
r=min(abs(a-1) for a in points)
assert r>0
u=int((r*10**10).lower().floor().unique_fmpz())
assert u>0 and u<10**9
assert all(abs(a-1)>A(u)/10**10 for a in points)
print('H positions',len(points),'minimum exclusion radius ticks 1e-10',u)
