"""Algebraic audit of the ideal radial test. No stochastic calculus automated."""
import sympy as s
import z3 as z
y=s.Symbol('X')
c=s.Symbol('c',positive=True)
b=s.Symbol('b')
x=s.Function('x')(y)
Q=b+c/x
d=lambda v,n=1:s.diff(v,y,n)
R=s.expand(d(Q,5)+c*d(x,5)/x**2)
assert not R.has(d(x,5))
print('fifth derivative remainder',R)
assert s.simplify(d(c/x,1)+c*d(x)/x**2)==0
t,L=s.symbols('t L')
for n in range(5):
 V=s.integrate(t**n*(t-y)**3,(t,y,L))
 assert s.expand(d(V,4)-6*y**n)==0
 tail=s.integrate(t**n*(t-y)**3,(t,L,L+1))
 assert s.expand(d(tail,4))==0
print('5 integrated shell and 5 tail polynomial tests')
# Check cubic elimination by fourth differences in the constant-weight toy.
def fourth(v):return sum((-1)**j*s.binomial(4,j)*v[j] for j in range(5))
X=[(10-i)**4+3*(10-i)**2+1 for i in range(5)]
q=[s.Rational(1,9)/u+7 for u in X]
assert fourth(X)==24
for B in (7,6):
 recovered=[s.Rational(1,9)/(u-B) for u in q]
 print('offset',B,'fourth residual',fourth(recovered)-24)
 assert (fourth(recovered)==24)==(B==7)
def proof(label,stmt,*where):
 m=z.SolverFor('QF_NRA')
 m.add(*where,z.Not(stmt));status=m.check()
 print(label,status);assert status==z.unsat
p,u,v,w,g,t,k,l,r,d,h,m,n=z.Reals('p u v w g t k l r d h m n')
proof('HT continuity',p==0,p+3*h*(u+v)==0,u+v==0)
proof('inverse clock increment',(1/u-1/v)*u*v==v-u,v>u,u>0)
proof('action conditional variance',v/u**2-v**2/u**3==v*(u-v)/u**3,u>v,v>0)
proof('density bracket',(k/u)**2*u*u==k*k,u>0)
proof('scaling AP',(g*p)*(u/g)==p*u,g>0)
proof('scale free rate',(g*g/g**6)*u*g**4==u,g>0)
proof('amplitude line',r==l*k,r*u==k*k,l*u==k,u>0)
proof('two point uniqueness',k==t,k*(l-r)==p,t*(l-r)==p,l!=r)
proof('offset reconstruction',p==g,k*l+p==r,k*l+g==r)
proof('cross-energy sign',p>0,k>0,u>v,v>0,p*u*v==k*(u-v))
proof('bridge sandwich',u*v<=(u+h)*(v+h),u>=0,v>=0,h>=0)
proof('nonzero temporal activity',d>0,d*u*u==k*k,k>0,u>0)
proof('fourth root',d*u==k,d**4*u**4==k**4,d>0,u>0,k>0)
proof('conserved compensation',m==-t,m+u+v==0,u+v==t)
proof('exchanging reservoir',p==u-3*m,p+t==u,t==3*m)
proof('positive comoving dust',v>0,u>0,p<k,v==u*(k-p))
proof("comoving interpolation",(g+h)*(d-g*r+h*p)==-(g-h)*(g*r+h*p),(g+h)*d==2*g*h*(r-p))
proof('discrete compensated expansion',w>0,g>h,h>0,k>p,k>r,
      (g+h)*w==(g-h)*(g*(k-r)+h*(k-p)))
