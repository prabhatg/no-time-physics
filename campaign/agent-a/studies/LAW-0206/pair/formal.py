from z3 import *
a,b,c,d,e,k,x,y,s,t,z=Reals("a b c d e k x y s t z")
for name,cond in [
("trace",[a!=b,x!=y,a*(x-y)==k,b*(x-y)==k]),
("mixed",[a>0,b>0,(a+b)**2<=a*a+b*b]),
("generator",[a!=b,(a-b)*x==c,(a-b)*y==c,x!=y]),
("double",[x!=0,x*y==x*z,y!=z]),
("longitudinal",[x!=y,(x-y)*t==a-b,(x-y)*(t+k)!=a-b+(x-y)*k]),
("pole",[a>0,b>0,c>0,(a+b)**2*c<=0])]:
 q=SolverFor('QF_NRA');q.add(*cond);assert q.check()==unsat
 print(name,'unsat')
import sympy as S
u,a,h,l,s,d,v,z=S.symbols('u a h l s d v z')
assert S.cancel((u**2-u**4/3)/(a-u**2)-((1-a/3)*(a/(a-u**2)-1)+u**2/3))==0
g=(1+s*h+s*s*l)*(1-s*v/(2*d)+s*s*(3*v*v/(8*d*d)-z/(2*d)))
p=S.expand(g*g*(d+s*v+s*s*z)-d*(1+s*h+s*s*l)**2)
for i in range(3):assert p.coeff(s,i)==0
K,L,V,D,U=S.symbols('K L V D U',commutative=False)
O=1+s*K+s*s*(K*K/2+L)
T=1-s*K+s*s*(K*K/2-L)
p=S.expand(T*(D+s*V+s*s*U)*O)
comm=lambda a,b:a*b-b*a
assert S.expand(p.coeff(s,2)-(U+comm(V,K)+comm(D,L)+comm(comm(D,K),K)/2))==0
assert S.expand(T*O).coeff(s,2)==0
print('exact polarization primitive, production norm, block transport')
