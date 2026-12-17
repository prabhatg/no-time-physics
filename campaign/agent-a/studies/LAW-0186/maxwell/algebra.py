import sympy as s
from z3 import Reals, SolverFor, sat, unsat
p,x=s.symbols('p x')
for n in range(2,25):
    a=[-28,96,-108,40]
    q=sum(s.binomial(n-2,k-2)*p**(k-2)*(1-p)**(n-k)*a[k-2]/s.binomial(k,2) for k in range(2,min(n,5)+1))
    r=sum(s.binomial(n,k)*p**k*(1-p)**(n-k)*a[k-2] for k in range(2,min(n,5)+1))
    assert s.expand(p*p*s.binomial(n,2)*q-r)==0
P=sum(a[n-2]*x**n/s.factorial(n) for n in range(2,6))
for k in [1,s.Rational(3,2),2]:
    m=sum(a[n-2]*s.gamma(n+k)/s.factorial(n) for n in range(2,6))
    assert m==0
z=sum(a[n-2]*(n+1)*s.harmonic(n+1) for n in range(2,6))
assert z==1
print('Poisson polynomial',P,'log moment',z)
r,t=s.symbols('r t')
J=s.Matrix([t*t-r*r,(1-t)**2-r*r]).jacobian([t,r])
assert s.expand(J.det()+4*r)==0
print('Jacobian',s.expand(J.det()))
a,b,c,d,e,f,g,h=Reals('a b c d e f g h')
def test(key,*p,target=unsat):
    sol=SolverFor('QF_NRA')
    sol.add(*p)
    verdict=sol.check()
    print(key,verdict)
    assert verdict==target
test('alpha-variance',a>0,3*a<1,2*a>=1)
test('alpha-bias',a>0,3*a<1,a+(a-1)/2>=0)
test('variance-alone',a>0,2*a<1,3*a>1,target=sat)
test('joint-window',a>0,2*a<1,3*a<1,target=sat)
test('transitive-leading-moment',a>=0,b>=0,c>=0,d>=0,a+b+c+d==0,a!=0)
test('overlap cone',a>=0,b>=0,a+b<=2*c,a>2*c)
# r=|x|, t=time after the lower tip. u,v squared past and future durations.
test('isolated point angular shell',a>=0,b>=0,a+b<=1,c>=0,d==a*a-c*c,e==b*b-c*c,d>=0,e>=0,a+b==1,1-2*c>2*(d+e))
test('two causal legs',a>=b,b>=0,c>=d,d>=0,a*c<b*d)
test('variance estimate',a>0,b>0,a<=b,a*a/b>a)
test('Ward residual',a-b+c-a-(d-b+c-d)!=0)
