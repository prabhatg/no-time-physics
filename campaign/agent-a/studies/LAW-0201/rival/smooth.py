"""Symbolic polynomial identities after multiplying by T^7. No mass quadrature."""
import sympy as S
from z3 import Reals,SolverFor,unsat,sat
R=S.Rational
h,t=S.symbols('h t')
Z=[1,R(3,2),2,3,4,6,8,16]
X=[0,R(1,4),1,-R(9,16),-R(39601,40000),R(1,64),R(1,16),64]
def D(z):return S.prod(z+h+x for x in X)
def delta(z):
 return -D(z)*S.prod((t-a)/(z-a) for a in Z if a!=z)
v=[delta(z) for z in Z]+[D(t)]
for x in X:
 P=sum(S.cancel(c/(z+h+x)) for z,c in zip(Z+[t],v))
 assert S.expand(P)==0
 print('unchanged x',x)
assert S.expand(sum(v)-S.prod(t-z for z in Z))==0
bound=R(0)
for z in Z:
 a=abs(S.expand(delta(z).subs(h,R(1,4))).coeff(t,7))
 bound=max(bound,a)
print('coefficient bound below',S.ceiling(bound))
assert bound<32768*R(1,5)
assert S.prod(1-R(z,32) for z in Z)>R(1,6)
assert S.prod(1-R(z,128) for z in Z)>R(1,2)
T=2**40
assert any(c.subs({h:R(3,16),t:T}) < -1000*T**7 for c in v[:-1])
print('1/1000 unsafe at bump center')
gain=R(T,2*32768*48)
print('strict gain above',int(gain),'mass ratio above',int(1+gain/16384))
assert gain>20*16384
a,b,c,d,e=Reals('a b c d e')
def test(msg,*args,want=unsat):
 s=SolverFor('QF_NRA')
 s.add(*args)
 assert s.check()==want
 print(msg,want)
test('density lower',8*a>=9,4*a<=65,b>=0,b*b*a==a-1,c>=64,d==1+(a-1)/c,b<=(d*d)/5)
test('bump center',a*3>=1,a*3<=2,a*(1-a)*9<2)
test('positive deformation',5*a>1,32768*b<6553,b>=0,c>=0,c<=1,a-b*c<=0)
test('broad tail',a>0,b>=0,c>=0,a+b+c<=a,b+c>0)
test('1% common forecast',a>0,100*b>=103*a,100*c<=101*a,100*c>=99*b)
test('one percent instrument',a==1,b==1.0183,100*c<=101*a,100*c>=99*b,want=sat)
test('hard cutoff',a>=1,a<=16,b>=1600,b/(a+b)<=0.99)
test('UV limit',a>0,b>0,c>0,d==a*b/(a+b),e==a*c/(a+c),b>c,d<=e)
