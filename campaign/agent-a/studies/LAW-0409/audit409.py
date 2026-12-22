"""Check rational envelope for LAW-0409. Inputs below are deliberately loose.
No reading of author's scripts or fit products."""
from fractions import Fraction as Q
vev=Q('174.1')
# rectangular stress range, lambda=1
ehi, muhi, taulo=Q(4,10**6),Q(7,10**4),Q(8,1000)
up=2*Q('1.01')**2*vev**2*ehi*muhi*10**9
lowx=(Q('.0851')-5*Q('.0024'))*(Q('.002466')-5*Q('.000060'))/4
x=Q('.0851')*Q('.002466')/4
for M in [30_000_000,139_000_000,15_700_000_000]:
    U=(up/M)**2*(1+(muhi/taulo)**2)
    print("threshold GeV", M,"stress upper eV^2",float(U),"rectangle lower",float(lowx))
    assert U<lowx
# Rival bracket over M in [3e7,2e10], common F=1, central-like charged box
Tlo=vev**2*Q(2,10**6)*Q(5,10**4)*10**9/20_000_000_000
Thi=vev**2*ehi*muhi*10**9/30_000_000
assert ehi/Q(5,10**4)<Q('0.01')
# s^2 * B / A is between 1/2 and 1 for r < 0.01
assert (1-4*Q('0.01')**2)*(1-Q('0.01')**2)>Q(3,4)
assert Q('0.01')**4*Thi**2<x<1000**4*Tlo**2/2
print('interior X witness verified',float(x))
