import sympy as s
from z3 import Reals,SolverFor,sat,unsat,Or
t,r=s.symbols('t r',real=True,positive=True)
H=(t-1/t)**2/4
def J(v):
    p=s.expand(v*H*(1+r*r-r*(t+1/t))**2)
    assert s.expand(p-sum(p.coeff(t,j)*t**j for j in range(-8,9)))==0
    return s.expand(sum(p.coeff(t,j)*((r**(-j)-1)/j if j else -s.log(r)) for j in range(-8,9)))
j0=J(1);j1=J(1+4*H/3)
assert s.expand(j0-(r**-2-r**6)/48-7*(1-r**4)/12-(1+3*r**2+r**4)*s.log(r)/2)==0
assert s.expand(j1-(r**-4-r**8)/720+(r**-2-r**6)/80-(1-r**4)/16-r**2*s.log(r)/6)==0
print('J0',j0)
print('J1',j1)
M=s.Matrix([[1 for n in range(2,6)],[s.gamma(n+s.Rational(3,2))/(s.sqrt(s.pi)*s.factorial(n)) for n in range(2,6)],[n+1 for n in range(2,6)],[(n+1)*s.harmonic(n+1) for n in range(2,6)]])
print(M)
assert M.inv()[:,3]==s.Matrix([-28,96,-108,40])
X,Y,Z=s.symbols('X Y Z');x,y,z=s.symbols('x y z')
q=s.Matrix([X,Y,Z]);u=s.Matrix([x,y,z]);E=t*u-r*q;B=u.cross(q)
assert s.expand(t*t*(E.dot(E)-B.dot(B))-(t*t-q.dot(q))*E.dot(E)-q.dot(E)**2)==0
assert s.expand(E.dot(B))==0
def test(name,*conds,goal=unsat):
    sol=SolverFor('QF_NRA')
    sol.add(*conds)
    out=sol.check()
    print(name,out)
    assert out==goal
a,b,c,d,e,f,g,h=Reals('a b c d e f g h')
test('timelike',a>0,b>0,c>0,a*(c-d)==b*c+e*e,d>=c)
test('positive Lorentz impossible',a>=0,b>=0,a+b==0,a!=0)
test('boost both directions',a>0,b>=0,25*a+9*b+30*d==16*a,25*a+9*b-30*d==16*a)
M0=a+b+c+d
M1=480*a+560*b+630*c+693*d
M2=3*a+4*b+5*c+6*d
M3=330*a+500*b+685*c+882*d
test('unique stencil',M0==0,M1==0,M2==0,M3==60,Or(a!=-28,b!=96,c!=-108,d!=40))
test('positive leading moment',a>=0,b>=0,c>=0,d>=0,M0==0,M3==60)
test('finite cancellation possible',M0==0,M1==0,M2==0,M3==60,goal=sat)
test('pair insertion witness',a>=.5,a<=.7,-14+16*a-4.5*a*a+a**3/3>=-2)
test('thin boundary',a>=0,b>=0,b<=2*a,2*a-b<=c,2*a>c+b)
test('cauchy',a>0,b>0,c>0,d*b>=c*c,c>=a*b,d<a*a*b)
