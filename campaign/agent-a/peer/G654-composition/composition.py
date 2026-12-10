"""Exact counterexample on the readout sector (populations and 02 coherence)."""
from fractions import Fraction as F
from math import comb

def gate(state,power,sign):
    # The argument is a material setting, not the elapsed time of a clock.
    pop,contrast=state
    s=F(3,5)**power
    assert 0<s<=1
    new=[sum(pop[i]*comb(i,j)*s**j*(1-s)**(i-j) for i in range(j,3)) for j in range(3)]
    z=contrast*(sign**power)*s
    assert sum(new)==1 and z*z<=4*new[0]*new[2]
    return new,z

basis=[([F(i==j) for j in range(3)],F(0)) for i in range(3)]
fringe=([F(1,2),F(0),F(1,2)],F(1))
for sign in [1,-1]:
    for state in basis+[fringe]:
        for a in range(9):
            for b in range(9):
                assert gate(gate(state,a,sign),b,sign)==gate(state,a+b,sign)
    for j in [2,1]:
        print('sign',sign,'S',F(3,5)**j,'two populations',*gate(basis[2],j,sign)[0],
              'V',gate(fringe,j,sign)[1])
assert gate(fringe,2,1)==gate(fringe,2,-1)
assert gate(fringe,1,1)[1]==-gate(fringe,1,-1)[1]
print('648 exact composition checks in the restricted readout sector.')
