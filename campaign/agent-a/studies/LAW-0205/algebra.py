from z3 import *
import sympy as s
def test(name,*rules,out=unsat):
 z=SolverFor('QF_NRA');z.add(*rules)
 status=z.check()
 print(name,status)
 assert status==out
 if status==sat:print(z.model())
b,u,t,a,v,q,r,x,y,c,h,w,z,l=Reals('b u t a v q r x y c h w z l')
test('row maximum, positive surplus',v>=0,v<=1,x>=0,v*x>x)
test('row maximum, negative surplus',v>=0,v<=1,x<0,v*x>0)
test('independent cap',l>0,y<=b,z<=l*y+x,l*b+x<c,z>=c)
test('threshold per scalar',t>a,a>0,b>0,b*b*t==t-a,10*b**3*(t-a)!=10*t*b**5)
test('threshold per fermion',t>a,a>0,b>0,b*b*t==t-a,(3-b*b)*(t-a)*(3*t+2*a)!=(2*t+a)*t*b*b*(5-2*b*b))
test('monotone Dirac ratio',t>u,u>a,a>0,(2*t+a)*(u-a)*(3*u+2*a)>=(2*u+a)*(t-a)*(3*t+2*a))
test('rearrangement',t>x,q>0,x>0,(t+q)*(t+4*q)<=(x+q)*(x+4*q))
test('positive Gaussian completion',t>0,q>0,(t+q)*y==t*x,(q*y*y+t*(y-x)**2)*(t+q)!=q*t*x*x)
test('contact contribution',q>0,r>0,t>0,w>0,w*q*r*t<=0)
test('vertex uniqueness',q!=r,q*c+h==x,r*c+h==y,q*w+z==x,r*w+z==y,Or(c!=w,h!=z))
test('free transverse vertex',q==1,r==4,c>0,q*c+h==x,r*c+h==y,z!=0,out=sat)
test('unknown rate, same count law',x==1,y==16,z==1,x*z==y*w,w>0,out=sat)
test('inverse volume law',u>0,t>0,v>0,w>0,v==u*t**4,w*t**4==x,v*w!=u*x)
T,Q,R,M=s.symbols('T Q R M')
C=T**2/((T+Q)*(T+R));H=T*Q*R/((T+Q)*(T+R))
assert s.cancel(Q*C+H-Q*T/(T+Q))==0
assert s.cancel(R*C+H-R*T/(T+R))==0
# Scalar and parallel-polarized vector vertices. p.k=M
assert s.cancel(C*(Q-M)+C*M+H-Q*T/(T+Q))==0
assert s.cancel((4*Q)**2/(T*(T+4*Q))-4*Q**2/(T*(T+Q))-12*Q**2/((T+Q)*(T+4*Q)))==0
assert s.cancel((T/(T+Q)-1+Q/T)-Q**2/(T*(T+Q)))==0
assert s.cancel(s.diff(20*(2*T+M)/((T-M)*(3*T+2*M)),T)+20*(6*T**2+6*M*T+3*M**2)/((T-M)**2*(3*T+2*M)**2))==0
print('exact mixed vertex, subtracted pair, slope, allocation derivative OK')
