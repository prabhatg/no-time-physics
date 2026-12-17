import z3 as z
from fractions import Fraction as Q
A,B,t,d,U,V,a,b,J,x,y=z.Reals('A B t d U V a b J x y')
def test(name,*conds,want=z.unsat):
    sol=z.SolverFor('QF_NRA')
    sol.add(*conds)
    out=sol.check()
    print(name,out)
    assert out==want
def f(d):return 3*d+3*A*d*d+B*d**3
def g(d):return 1+2*A*d+B*d*d
def h(t,d):return 2*d+A*d*d+t*g(d)
test('difference identity',h(t,d)-f(d)!=(t-d)*g(d))
test('determinant', (3+6*A*d+3*B*d*d)*g(d)!=3*g(d)**2)
test('positive gap',J>0,x>0,y==J*x,y<=0)
test('repeated root on separated components',A==-3,B==6,d==0,x==1,g(d)>0,g(x)>0,f(d)==f(x),h(d,d)==h(x,x),want=z.sat)
test('flat null',d==0,t==0,z.Or(f(d)!=0,h(t,d)!=0))
test('balanced branch',b>0,b<1,a*b==2-b*b,z.Or(a<=1,a<=b))
test('flat embedding equality',A==z.Q(1,2),B==0,a*b==2-b*b,b>0,3*h(a-1,b-1)+f(b-1)!=0)
print('T, sign-resolution ceiling eps, geometric sum Kt+Ks scale')
for T in map(Q,['10','100','1.84e27']):
    rho=3*T
    P=rho/10**6
    Ks=(rho-2)/3
    Kt=(P+1+Ks)/2
    assert rho+P-2*(Kt+Ks)==1
    eps=1/(2*(rho+P+2*(Kt+Ks)))
    print(float(T),float(eps),float(Kt+Ks))
