import sympy as s
from z3 import Reals,SolverFor,unsat
a,b,h,x,y=Reals('a b h x y')
z=SolverFor('QF_NRA')
z.add(a>0,b>0,a*x==1,b*y==1,(a-h)*x-(b-h)*y+h*(x-y)!=0)
assert z.check()==unsat
print('real radiation Ward unsat')
u,v,t,r=s.symbols('u v t r')
# u = (s-v+t)/2, D1=u*(1+r), D2=u*(1-r)
l=u*(1+r);m=u*(1-r)
pk=(l-t)/2;qk=(m-t)/2;pq=v/2-1
p,q,k=2/l,-2/m,-2/m
B=1/l+1/m
S=pq+1
Dp=p+q*pq+k*pk;Dq=p*pq+q+k*qk;Dk=p*pk+q*qk+k*t
assert s.cancel(Dk+B*t)==0
DD=p*Dp+q*Dq+k*Dk
F=s.factor(-4*(S*DD+2*B*(Dp*qk-pk*Dq+S*Dk)+B**2*(-4*pk*qk+2*t*pq+4*t)))
print(F)
num=s.Poly(s.cancel(F*(1-r**2)**2),r)
c2=num.eval(1);c1=-num.coeff_monomial(r**2)-2*num.coeff_monomial(r**4)
c0=num.coeff_monomial(r**4)
assert s.cancel(F-c0-c1/(1-r*r)-c2/(1-r*r)**2)==0
print('constant, first, second',*[s.factor(x) for x in [c0,c1,c2]])
