"""Grönwall bootstrap and determinant gate by exact rational arithmetic."""
from fractions import Fraction as F
from math import factorial

# exp(x)>series(x) at x>0. Machin alternating series bound for pi.
atan=lambda q,n:sum((-1)**k*F(1,(2*k+1)*q**(2*k+1)) for k in range(n))
pi_floor=16*atan(5,6)-4*atan(239,5)
assert pi_floor>F('3.14159')
x=F('22.372')
assert sum(x**k/factorial(k) for k in range(72))>5200000000
alphaT=4*(x+2)/(16*pi_floor**2)**2
c=F('.01')
w=3*alphaT*(F(1,2)+2*c+c**2)
assert w < F('.00611') < c
print('integrated bound estimates',float(alphaT),'w bound',float(w))
R=F('9.22e9')
assert R**2>4*F('3.142')*F('2.6e9')**2
assert 16*atan(5,5)-4*atan(239,6)<F('3.142')
Dsq=(96*F('.229')*F('.00003482'))**2
assert Dsq>(R+117)*(R*F('.00611')/2+117)**2*(F('.1284e-9')/3)**3
for r in [F('2.6e9'),R]:
    ceiling=r*w/2+117
    lo=(Dsq/((r+117)*ceiling**2))
    print('r1 upper GeV',float(r),'sum lower eV approx',float(lo)**(1/3)*3e9)
