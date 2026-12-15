"""Local detailed balance ingredients, continuity, cyclic winding."""
import numpy as np
from z3 import Ints, Abs, Or, Solver, unsat
x,y,z,w,a,b,c,d,u,v,F=Ints('x y z w a b c d u v F')
def rule(name,*assumptions):
    s=Solver()
    s.add(*assumptions)
    assert s.check()==unsat
    print(name,'unsat')
rule('continuity',(F+y-x)+(w-y)-(z-x)!=(F+w-z))
rule('slice shift', (w+u)-(y+v)!=(w-y)+(u-v))
rule('plateau reflection',a<=b,b<=c,c<=d,y==b+c-x,Abs(y-b)+Abs(y-c)!=Abs(x-b)+Abs(x-c))
rule('middle plateau',a<=b,b<=x,x<=c,c<=d,Abs(x-a)+Abs(x-b)+Abs(x-c)+Abs(x-d)!=c+d-a-b)
rule('left tail',a<=b,b<=c,c<=d,x<b,Abs(x-a)+Abs(x-b)+Abs(x-c)+Abs(x-d)!=c+d-a-b+2*(b-x)+2*(a-x+Abs(a-x))/2)
q=np.exp(-16*np.arcsinh(.10652/2))
for l in range(100):
    k=np.arange(1,201)
    assert abs((1-q**l)*q/(1-q)+q**l*q*q/(1-q*q)-sum(q**(k+np.maximum(0,k-l))))<1e-12
print('conditional heat bath masses pass')
