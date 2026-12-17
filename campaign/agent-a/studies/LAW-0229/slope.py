from fractions import Fraction as F
from flint import arb as A,ctx
from math import prod
import sympy as S
ctx.prec=192
def out(*a):return ' '.join('%.12g'%float(x) for x in a)
def arb(f):return A(f.numerator)/f.denominator
def kernel(n):
    u=[F(1,4**i) for i in range(n)]
    c=[x/prod(1-x/y for y in u if x!=y) for x in u]
    x=S.Symbol('x')
    assert S.cancel(sum(t/(x+y) for t,y in zip(c,u))-1/prod(1+x/y for y in u))==0
    # C_i = 4^(2i)*p_i + C_{i+1}/4, i=0,1,2
    t=list(c)
    for i in range(n-1):
        t[i+1]+=t[i]/4
        t[i]*=16**i
    print('C weights',*c,'paired and C weights',*t)
    return u,c,t
def C(q):
    # integrate v analytically by expanding 1/(1+q(1-v²)/(4x)); alternating remainder.
    R=A(0)
    for y,n,d in [(1,64,0),(2,0,64),(4,84,0),(8,0,11),(16,2,0)]:
        # y=2x. integral of v^p(1-v^2)^j = 2j/(p+2j+1) times prior.
        a,b=A(1)/7,A(1)/5
        for j in range(100):
            term=((n-2*d)*a+5*d*b)*(-q/(2*y))**j
            R+=term/y
            a*=A(2*(j+1))/(9+2*j)
            b*=A(2*(j+1))/(7+2*j)
    return (R+A(0,'1e-26'))/(80*A(2).log())
def run():
    u,c,t=kernel(4)
    cs=[C(arb(x)) for x in u]
    p=[(cs[i]-cs[i+1]/4)/16**i for i in range(3)]
    print('C and P values',out(*cs,*p))
    z=[*p,cs[-1]]
    vals=[arb(i)*v for i,v in zip(t,z)]
    excess=sum(vals)
    assert excess>0 and (excess-sum(arb(i)*v for i,v in zip(c,cs))).contains(0)
    s=(p[0]-p[1])/(16*p[1]-p[0])
    w=p[0]*(1+s)*(1+4*s)/(3*s)
    atom=w/prod(1+s/arb(x) for x in u)
    print('five residual, force, atom residual, force',out(excess,s*excess,atom,s*atom))
    # full and half absolute phase error. Four units plus tolerance, path ratio below 8
    phase=A('4.004')*A(8).log()
    for e in ['0','1e-8','1e-6','1e-4','.001','.01']:
        cap=s*(excess+sum(abs(x) for x in vals)*A(e))
        print('error, kick, extra full phase, .01 budget pass',e,out(cap,phase*cap),phase*cap<A('.01'))
    print('slope tolerance for .01 phase at ideal p and X, common gain tolerance multiplier',out(A('.01')/(s*phase)-excess,1))
    for j in [8,12,20,32]:
        x=A(10)**-j
        print('light contribution and after unit slope shift',j,out(1/prod(1+x/arb(y) for y in u),1/prod(1+x/arb(y) for y in u)-1))
run()
