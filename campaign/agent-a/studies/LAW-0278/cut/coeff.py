from flint import arb as R,acb as C,ctx
from math import factorial
import z3 as z
import sympy as s
ctx.prec=330
pi=R.pi()
c=pi/24
b=1/(2*pi*R(6).sqrt())
q=R('.01')
N=40
def coeff(j,repair):
    u=1+R(j)/2
    p=3-4*u if repair else R(1)
    dp=-4 if repair else 0
    A=b*pi/2*u.gamma()*c**-u/(4**j*factorial(j)*factorial(j+1))
    h=(u.digamma()-c.log())/4-(R(j+1).digamma()+R(j+2).digamma())/2
    return A*p/2,A*(p*h+dp/4)
