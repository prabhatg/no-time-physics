from z3 import Reals,Solver,sat,unsat
def test(name,*args,want=unsat):
    s=Solver();s.add(*args);r=s.check()
    print(name,r)
    assert r==want
b,g,h,u,v,y,z=Reals('b g h u v y z')
# On a single ordered link the retarded scalar weight multiplies the old scalar.
# Restrict gauge phases to ±1, already enough to expose an obstruction.
phases=[g*g==1,h*h==1,b!=0,u!=0,v!=0]
test('plain charged field fails covariance',*phases,b*g*v!=h*b*v,want=sat)
test('parallel transport restores endpoint covariance',*phases,b*(h*u*g)*g*v!=h*b*u*v)
test('one real quadratic Hessian cannot be one way',b!=0,y==b,z==0,y==z)
test('ordinary sign mass cannot cancel imaginary part',b>0,g>0,h<0,-b*g*g*h==0)
test('same scalar phases admit distinct matter couplings',b>0,g>0,h>0,g!=h,b*g/g==b*h/h,want=sat)
