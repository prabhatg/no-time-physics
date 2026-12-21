"""Dispersion transfer at spacelike invariant argument, exact arithmetic and Arb."""
from pathlib import Path
from hashlib import sha256
from math import factorial as fac, comb, prod
from sympy import simplify, symbols, Rational as Q, Matrix
from flint import arb as R, ctx
ctx.prec=256
print('plan',sha256(Path(__file__).with_name('subplan.md').read_bytes()).hexdigest())
z,s=symbols('z s')
for N in range(4):
    assert simplify(1/(s-z)-sum(z**j/s**(j+1) for j in range(N))-z**N/s**N/(s-z))==0
    print('exact pole expansion',N)
# Stress example, rho=s^2 above s=1. z=-1, N=3.
print('stress subtracted remainder at -1',(-R(2).log()).str(15))
for logmax in [10,100,1000]:
    # RG model. Integral from exp(logmax) to infinity of 1/(s log^2 s)
    bound=R(1)/logmax
    print('RG tail logmax',logmax,'strict upper',bound.str(10))
# Dimensionless scalar pole and a direct source slope
for c in [0,1]:
    h=Q(2)/(4-z)+c
    print('contact',c,'DC, value at -1, difference',h.subs(z,0),h.subs(z,-1),
          h.subs(z,-1)-h.subs(z,0))
    assert h.subs(z,-1)-h.subs(z,0)==-Q(1,10)
# QED. m=1. Both integrals in units alpha/pi. Exact termwise tests cover n<=48.
P=Q(0)
def moment(n):
    return sum((-1)**j*comb(n-1,j)*(Q(3,2*j+3)-Q(1,2*j+5))
               for j in range(n))/(3*4**n)
for n in range(1,49):
    a=moment(n)
    b=Q(2*fac(n+1)**2,n*fac(2*n+3))
    assert a==b
    P+=(-1)**n*a
assert moment(1)==Q(1,15)
def ball(x):
    return R(int(x.p))/int(x.q)
tail=ball(moment(48))/3
approx=ball(P)+R(0,tail.upper())
assert tail<R('1e-25') and approx<0
print('QED scaled slope',moment(1),'shift at -1',approx.str(29),'tail upper',tail.str(12))
# Post-plan matrix test. A four-probe spacelike answer free of quadratic counterterms.
points=[-1,-2,-3,-4]
def divided(f,pts):
    if len(pts)==1:return f(pts[0])
    return (divided(f,pts[1:])-divided(f,pts[:-1]))/(pts[-1]-pts[0])
for N in range(4):
    sel=points[:N+1]
    for j in range(N):
        assert divided(lambda x: Q(x)**j,sel)==0
    k=divided(lambda x: 1/(s-x),sel)
    assert simplify(k-1/prod(s-x for x in sel))==0
L=Matrix([1,2])
H=Matrix([3,-1])
A0=Matrix([[2,1],[1,0]])
A1=Matrix([[0,1],[1,3]])
A2=Matrix([[7,-3],[-3,1]])
def raw(z,t):
    return L*L.T/(1-z)+t*H*H.T/(4-z)+A0+A1*z+A2*z*z
for t in (0,1):
    M=divided(lambda x: raw(x,t),points)
    assert M==L*L.T/120+t*H*H.T/1680
    assert M.det()==Q(49*t,120*1680)
    print('spacelike matrix t',t,list(M),'det',M.det())
assert divided(lambda x: raw(x,0),points).det()==0
print('all checks pass')
