from z3 import Reals, SolverFor, unsat, sat
from fractions import Fraction as F
def test(name,*args,want=unsat):
    s=SolverFor("QF_NRA")
    s.add(*args)
    assert s.check()==want
    print(name,want)
a,b,w,x,p,m,r,y,z=Reals('a b w x p m r y z')
test('flux lower bound',a>=0,b>=0,4*(a+b)**2>=3,2*w>=a*a+b*b,16*w<3)
test('middle occupation',10*p>=1,10*p<=9,100*p*(1-p)<9)
test('mixed pattern',10*p>=8,10*m<=1,m>=0,p>=0,10*p*(1-m)<7)
test('all equal',10*p>=4,10*m<=1,m>=0,p>=0,100*p*(1-m)<36)
test('composite witness, least variance', 10*x>=3,0<=r,2500*r<1,
     0<=y,10**6*y<1,100*(6*r)>=x-6*y)
test('fixed weight below .01', 10*x>=3,0<=r,2500*r<1,
     0<=y,10**6*y<1,x-6*y-100*6*r<=1/20)
# Four nearest-neighbor Wilson hops per spin direction, both signs and both blocks.
# Sum of absolute coefficients per incident mirror component (adjoint included by swap norm).
cap=2*32*(3+6*F(1,2)+6*F(1,2))
assert cap==576
delta=2**26
assert 2*25*(6*cap*2500)**2<delta**2 and 2*(6*10**6)**2<delta**2
assert 2*(6*10**6)**2>16**2
test('intermediate budget inconclusive',r==1,16**2*r*r<=2*25*(6*cap)**2, want=sat)
print('intermediate and strong caps',cap,delta)
# Per factor errors after including all other dressed factors. |lambda|<=3
# sqrt(50) < 7.08 and sqrt(2) < 1.42.
y0=6*F(142,100)/delta
r0=6*(F(708,100)*cap+3*F(142,100))/delta
assert (1+y0)**5*10**6*y0<1 and (1+y0)**5*2500*r0<1
# λ≥1/6 if a positive root at a mesh point with sin pz=0.
test('small-root lower at variable phase', x>=0,x<=1,36*x<=1,
      x**3-3*x*x+3*x/2>=F(1,16))
# Deterministic bounds on the whole gauge orbit.
test('3-mode approximate target ground', x>=0,8*x*x>=1,1000*(6*F(1,2500))>=7*(x-6*F(1,10**6)))
test('forbidden positive particle or negative hole',6*x>=1,1000*b<=7,
      a>=F(1,300),(x-b)*(a-F(1,10**6))<=F(1,2500))
test('connected pair line', x>=0,x*x>=1-2*F(1,300)**2,
      x-2*F(1,10**6)-200*F(1,2500)<=F(9,10))
print('finite zone pair line power > .81 and sector offsets < .007')
test('perimeter cancellation', (2*x+2*y)-(2*x+y)-(x+2*y)+(x+y)!=0)
test('density compensation', a>0,b>0,a*x==16,b*y==16,3*a*x!=3*b*y)
assert 3*F(24,100)**2 < F(52,100)**2
print('all tube vertices inside the diamond')
