from itertools import product
from z3 import Real, SolverFor, unsat
# Noninteracting visible Fock levels after choose the radial direction.
for q in [(1,1,1,-3),(-3,)]:
    basis=list(product([0,1],repeat=2*len(q)))
    energies=[sum((bits[2*i+1]-bits[2*i])*abs(j) for i,j in enumerate(q))
              for bits in basis]
    low=[bits for bits,e in zip(basis,energies) if e==min(energies)]
    assert low==[(1,0)*len(q)] and energies.count(min(energies))==1
    assert sum(low[0])==len(q)
    assert min(e for e in energies if e>min(energies))-min(energies)==min(map(abs,q))
    print('visible',q,'Fock dim',len(basis),'filled',sum(low[0]),'parity',sum(low[0])%2)
    if len(q)==1:assert sorted(e for bits,e in zip(basis,energies) if sum(bits)%2==0)==[0,0]
# Uniform connection gluing checks with integer exponents in quarters of a turn.
for q,x,j,k in product([1,-3,0],range(4),range(3),range(3)):
    assert (q*((x+1)%4)-q*x-q)%4==0
    assert (q*(j+k)-q*j-q*k)%4==0
for x in range(4):
    assert (2*x*sum([1,1,1,-3]))%4==0
print('wrap, determinant and additive gluing relations verified')
# k=3, all faces: enumerate relative phases. A change of variables from six
# cover links makes them independent uniform coordinates before reweighting.
for b in (1,4,8,30):
    Z=W=0
    for u,v in product(range(3),repeat=2):
        weight=b**(int(not u)+int(not v)+int((u+v)%3==0))
        Z+=weight
        W+=weight*(3*int((u+v)%3==0)-1)
    assert Z==b**3+6*b+2 and W==2*(b**3-1)
b=Real('b')
s=SolverFor('QF_NRA')
s.add(7<b,b<8,b**3-58*b-30==0,32*(b**3-1)!=29*(b**3+6*b+2))
assert s.check()==unsat and 7**3-58*7-30<0<8**3-58*8-30
print('triangle matched calibration, mismatch unsat')
