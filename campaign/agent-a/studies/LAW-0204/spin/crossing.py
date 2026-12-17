from flint import arb,ctx
from z3 import Reals, SolverFor, unsat
x,g,u,v=Reals('x g u v')
s=SolverFor('QF_NRA')
s.add(1000*x>195,1000*x<196,g>=0,100*g<2,u>=0,v>=0,u*u+v*v==1,
       x*u*u+(16-16*x-32*g)*v*v-64*g*u*v<=3/20)
assert s.check()==unsat
print('orthogonal energy above trial plus .15, counterexample unsat')
ctx.prec=160
p=arb.pi()/16
x=p.sin()
g=1-p.cos()
assert x*1000>195 and x*1000<196 and g>0 and g*100<2
print('pi/16: .195 < x < .196, 0 < g < .02')
assert (x-arb('0.15'))*(16-16*x-32*g-arb('0.15'))>(32*g)**2
print('Arb positive determinant')
allowed=[L for L in range(4,129,2) if 32%L==0]
assert allowed==[4,8,16,32]
print('translation-compatible even sides >=4',*allowed)
from z3 import Real
d=Real('d')
x,g=Reals('x g')
s=SolverFor('QF_NRA')
s.add(x>0,32*x<d,g>=0,64*g<x,
      ((d-16*x<=x) | (x-64*g<=0)))
assert s.check()==unsat
print('small-p for every d>0 at x<d/32, 64g<x: gap-loss witness unsat')
