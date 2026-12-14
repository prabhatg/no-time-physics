"""Counterexample search on real scalar restrictions. Symbolic derivation covers C."""
from z3 import Reals, Solver, Or, And, Xor, sat, unsat
x,y,z,t,a,c,v,n=Reals('x y z t a c v n')
def test(name,goal,want):
    s=Solver()
    s.add(x*y*v!=0,goal)
    got=s.check()
    print(name,got)
    assert got==want
test('dense chart after fourth witness',And(2*x*x*y*(t-3*y)==0,y*y*z*z==0,z!=0),unsat)
rows=[24*x*v+37*y*(a-c)-18*y*n,296*x*v+273*y*(a-c)-222*y*n,a+c]
eq=[r==0 for r in rows]
claim=And(a==0,c==0,3*y*n==4*x*v)
test('fifth classification discrepancy',Xor(And(*eq),claim),unsat)
for i in range(3):
    test('false survivor without invariant '+str(i),And(*[e for j,e in enumerate(eq) if i!=j],~claim),sat)
test('nonempty rank seven slice',And(*eq,v==3,x==1,y==1,n==4),sat)
