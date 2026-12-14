"""Exploratory stronger filter. Empty pages independent of P, and a rank-four obstruction."""
from model import *
import z3 as z
I=(1,2,4,5)
def empty(d):
 return not base(d) and not base(add(d,(-2,)*4))
def degree(indices):return add(*(L[i-1] for i in indices))
for i in [1,3,5]:
 assert empty(degree([i]))
for i in I:
 d=degree([3,i])
 t=degree([j for j in I if j!=i])
 assert t==neg(d) and empty(d) and empty(t)
 print('acyclic pair',3,i,d,'complement',t)
jump=degree([1,2])
assert len(base(jump))==len(base(add(jump,(-2,)*4)))==24
print('control 12 has both pages. No assumption on their map')
x=z.IntVector('x',5)
def test(sets,expected):
 sol=z.Solver()
 sol.add(z.Distinct(x))
 sol.add(*(z.Or(*[u==i for i in block]) for u,block in zip(x,sets)))
 assert sol.check()==expected
A=(2,4)
for legs in [[A,I,I,I,I],[A,A,I,I,I],[A,A,A,I,I]]:
 test(legs,z.unsat)
 # Allow one additional fiber direction in the last leg.
 test(legs[:-1]+[I+(3,)],z.sat if legs[2]==I else z.unsat)
for rank in [1,2,3,4,5]:
 test([tuple(range(1,rank+1))]*5,z.sat if rank==5 else z.unsat)
print('TFF, TT against triple primitive, TTTF: UNSAT. Expanded fiber controls pass')
# A more general filtration obstruction. Does a common proper hyperplane suffice?
for mask in range(1,32):
 S=[i+1 for i in range(5) if mask>>i&1]
 test([S]*5,z.sat if mask==31 else z.unsat)
print('31 nonempty common coordinate supports tested. Only size five survives')
