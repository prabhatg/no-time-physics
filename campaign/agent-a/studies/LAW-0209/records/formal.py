from z3 import Reals,SolverFor,unsat
from sympy import symbols,integrate,sin,cos,pi,simplify
t,x,v,k,c,s,E,p,R=Reals('t x v k c s E p R')
def test(q,*h):
    a=SolverFor('QF_NRA');a.add(*h);assert a.check()==unsat
    print(q,unsat)
B=c*c-s*s==1
test('light',B,x==t,c*t-s*x!=c*x-s*t)
test('interval',B,(c*t-s*x)**2-(c*x-s*t)**2!=t*t-x*x)
test('two momenta phase',B,(c*E-s*p)*(c*t-s*x)-(c*p-s*E)*(c*x-s*t)!=E*t-p*x)
test('meeting',v<1,t-v*t==(1-v)*R,t!=R)
test('offset',v<1,t-v*t==(1-v)*R+k,t!=R+k/(1-v))
test('co-boost reference',B,c>0,v<1,v>-1,(1-(c*v-s)/(c-s*v))*(c-s*v)!=(c+s)*(1-v))
test('hidden phase',p+(1-p)!=1)
test('norm',c*c+s*s==1,k*k*c*c+k*k*s*s!=k*k)
u=symbols('u')
for w in [2*sin(pi*u)**2,8*sin(pi*u)**4/3]:
 assert integrate(w,(u,0,1))==1 and integrate(w,(u,0,1/2))==1/2
print('unit integrated signal energy and Hann power')
