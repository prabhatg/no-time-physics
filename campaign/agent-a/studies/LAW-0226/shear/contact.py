# Massless logarithmic heat-kernel expansion adapted from LAW-0225, shear/check.py.
from flint import arb as A, ctx
from math import factorial, comb
from fractions import Fraction as Q
ctx.prec=192
g=A('.44392331348')
B0=8*A(2).log()/3
def show(*args):print(*(x.str(11) if isinstance(x,A) else x for x in args))
def mu(k,n,log=False):
    def logterm(j): return -2*sum(Q(1,2*l+1) for l in range(j+1))
    return A(str(sum((-1)**l*comb(n,l)*Q(1,4**n*(2*(l+k)+1))*(logterm(l+k) if log else 1) for l in range(n+1))))
def heat(q):
    assert 0<q<=4
    m=A.const_euler()+q.log()
    def J(k):
        return (mu(k,0)+q*((m-1)*mu(k,1)+mu(k,1,True))
                +sum((-1)**(n+1)*q**n*mu(k,n)/(factorial(n)*(n-1)) for n in range(2,26))+A(0,'1e-23'))
    U=-m-mu(0,0,True)+sum((-1)**(n+1)*q**n*mu(0,n)/(n*factorial(n)) for n in range(1,26))+A(0,'1e-23')
    s,f=J(1),J(0)
    return 2*s+A('22.5')*(f-2*s)+12*(s-2*f+1-q*U/2)
b=A(1)/6
raw=heat(A(1))-4*heat(A(1)/4)+3*b
k=(g*B0-raw)*4/3
def corr(q):return heat(q)+B0-b+k*q*q
show('free numerator, constant and Q² shifts',raw,B0-b,k)
assert k<0
assert abs((corr(A(1))-4*corr(A(1)/4)+3*B0)/B0-g)<A('1e-18')
for q in [A(1)/16,A(1)/4,A(1),A(2),A(4)]:
    show('Q, original, corrected',q,heat(q),corr(q))
assert corr(A(1))<0
show('p(.25) for contact fit',(corr(A(1)/4)-4*corr(A(1)/16)+3*B0)/B0)
