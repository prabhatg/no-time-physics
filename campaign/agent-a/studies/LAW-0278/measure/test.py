from math import factorial,comb
from flint import arb as A,ctx
import z3 as smt
import sympy as sy
ctx.prec=158

def test(name,*eq,want=smt.unsat):
    sol=smt.SolverFor('QF_NRA')
    sol.add(*eq)
    result=sol.check()
    print(name,result)
    assert result==want

a,b,c,d,x,m=smt.Reals('a b c d x m')
test('positive-window-conflict',a>0,b>0,c*a>=b,c>=0,c< b/a)
test('pole-cancellation',a>0,b>=0,c>=0,d>=0,a+b+c+d==0)
test('signed-partner',a==1,b<0,a+b==0,want=smt.sat)
test('conditional-variance',a>0,b>=m*m,c==a*m,c*c>a*a*b)

z,Y=sy.symbols('z Y')
def diff(n,f):
    return sum((-1)**j*comb(n,j)*f(j+1) for j in range(n+1))
def fmt(x):return x.str(10)
print('n z normalized alternating differences for unit pole, subtracted continuum, signed pair')
for n in [1,2,3,4]:
    for i in range(n):
        assert sy.expand(diff(n,lambda k:(k*z)**i))==0
    pole=diff(n,lambda k:1/(k*z+Y))
    assert sy.cancel(pole-factorial(n)*z**n/sy.prod(i*z+Y for i in range(1,n+2)))==0
    for val in [1,10,100]:
        t=A(val)
        p=t*diff(n,lambda k:1/(k*t+1))
        C=t*diff(n,lambda k:-(k*t).log())
        s=t*diff(n,lambda k:1/(k*t+1)-1/(k*t+4))
        bound=A(1)/((n+1)*(n+2))
        assert p>bound-A('1e-38') and C>bound
        print(n,val,*map(fmt,(p,C,s)))
print('D2 time chain mean, J0/2, absolute remainder ceiling')
for u in [1,2,4,8]:
    h=A(u*u)/4
    partial=sum((-h)**j/(2*factorial(j)**2) for j in range(36))
    err=h**36/(2*factorial(36)**2)
    actual=A(u).bessel_j(0)/2
    assert abs(partial-actual)<err+A('1e-35') and err<A('1e-10')
    print(u,*map(fmt,(partial,actual,err)))
print('D3 cutoff, unit-density gate mean and direct variance')
for p in [2,4,8]:
    e=A(10)**(-p)
    print('1e-'+str(p),fmt(1-e.sqrt()),fmt(-e.log()/(4*A.pi())))
G=1/(z+1)
H=G-sy.prod(z-i for i in [1,10,100])/sy.prod(z+i for i in [4,9,16,25])
r=[sy.cancel(H*(z+i)).subs(z,-i) for i in [1,4,9,16,25]]
assert r[0]==1 and sum(r)==0 and min(r)<0 and max(r)>0
for i in [1,10,100]:
    assert H.subs(z,i)==G.subs(z,i)
held=sy.cancel((G-H)/G).subs(z,1000)
assert held>sy.Rational(1,2)
print('D4 residues at 1,4,9,16,25',*r)
print('D4 fractional deficit at 1000',held)
