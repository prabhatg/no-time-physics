from sensor import A,ctx,theta,bits,floor
from math import comb, factorial
from fractions import Fraction as F
# Density at zero of 8 uniforms [-pi/8,pi/8] after multiplication by 2pi.
Z=F(8*sum((-1)**i*comb(8,i)*(4-i)**7 for i in range(5)),factorial(7))
assert Z==F(1208,315)
print('normalization',Z)
def weight(j):
    if not j:return A(1)
    t=A.pi()*j/16
    return (t.sin()/t)**8
def tick(x):return int((x*10**8).floor().unique_fmpz())
for sector in [0,1]:
    lo=A(Z.denominator)/Z.numerator*weight(sector)*(1+sector)
    assert lo>A('.1')
    print('ground lower ticks',sector,tick(lo))
gamma=-theta.log()/4
B=((A(5)).sqrt()-1)/10
for k in [8,12,16,20,24,32]:
    exponent=A.pi()*(gamma*2**k/B).sqrt()
    b=floor(bits(A('.45'))+exponent/A(2).log())
    assert 2**(b+1)*(-exponent).exp()<A('.90')
    print(k,'adaptive shots exponent impossible',b)
