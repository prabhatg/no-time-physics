from z3 import Reals,SolverFor,unsat
from sympy import symbols,simplify
a,b,u,v=Reals('a b u v')
def test(name,*args):
    z=SolverFor('QF_NRA');z.add(*args)
    assert z.check()==unsat
    print(name,unsat)
test('TV',a>=0,b>=0,a*a+b*b<=1,5*b>=4,5*a>3)
test('full nuisance',a>0,b>0,u>0,(a*u)*(b/u)!=a*b)
test('interval',a>0,b>a,9*b>11*a,10*u>=9*b,10*u<=11*a)
test('midrange',a>0,b>a,9*b<=11*a,u>=a,u<=b,100*(a*b*2-u*(a+b))**2>u*u*(a+b)**2)
p,c,s,x,z=symbols('p c s x z')
rows=[(p,-x*p,0),((1-p)*(1+c)/2,x*p*(1+c)/2,-z*(1-p)*s/2),((1-p)*(1-c)/2,x*p*(1-c)/2,z*(1-p)*s/2)]
for i,j,t in [(1,1,x*x*p/(1-p)),(1,2,0),(2,2,z*z*(1-p))]:
    assert simplify(sum(r[i]*r[j]/r[0] for r in rows).subs(s**2,1-c**2)-t)==0
    print('Fisher',i,j,t)
