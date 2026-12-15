"""Stationary spectral obstruction and fluid counterchallenge."""
from flint import arb as A,ctx
import sympy as m
from z3 import Reals,SolverFor,unsat
ctx.prec=168
def show(label,*vals): print(label,*[v.str(11) for v in vals])
pi=A.pi()
for n in (10,100,1000):
 b=14*pi*(n-1)/(27*A(5).sqrt())
 show('cut 1/'+str(n)+' integral floor',b)
for n in (1,10): show(str(n)+' acoustic periods',n*pi)
show('r/L, minimum G00 RMS L^2, filtered potential RMS',
     A(2).sqrt(),(1/(A(2).sqrt()*pi*pi.sqrt())).sqrt(),
     (1/(A(2).sqrt()*pi*pi.sqrt())).sqrt()/2)
s,w,q,M=m.symbols('s w q M',positive=True)
eta=m.diag(-1,1,1,1)
p=m.Matrix([-w,0,0,q])
d=w**2-q**2
P=eta+p*p.T/d
assert (p.T*eta*P).applyfunc(m.cancel)==m.zeros(1,4)
assert m.cancel(m.trace(eta*P)-3)==0
def tide(T):
 assert m.cancel(m.trace(eta*T)-1)==0
 assert (p.T*eta*T).applyfunc(m.cancel)==m.zeros(1,4)
 h=-2*(T-eta/2)/(d*M**2)
 return m.Matrix(3,3,lambda i,j:m.cancel((w*w*h[i+1,j+1]+p[i+1]*p[j+1]*h[0,0]+w*(p[i+1]*h[0,j+1]+p[j+1]*h[0,i+1]))/2))
for name,T,B in [('invariant',P/3,m.diag(w**2,w**2,d)/(6*M**2*d)),
                 ('spatial',m.diag(0,1,1,0)/2,m.diag(0,0,1)/(2*M**2))]:
 assert (tide(T)-B).applyfunc(m.cancel)==m.zeros(3,3)
 print(name,'trace divergence tide OK')
r,g,S,z=m.symbols('r g S z',positive=True)
D=m.Matrix([[0,1,0],[-q*q/3,0,-2*q*q/3],[0,g,-1/r]])
assert m.cancel(3*D.charpoly().as_expr(z) - ((3*z**2+q**2)*(z+1/r)+2*g*q**2*z))==0
b=m.Matrix([0,-q*q/3,0])
J=S*q*q/12
C=m.Matrix([[S*(3+r*r*q*q)/(12*g*r),0,r*J],
            [0,J*(3+r*r*q*q*(1+2*g))/(3*g*r),J],
            [r*J,J,g*r*J]])
assert (D*C+C*D.T+S*b*b.T).applyfunc(m.cancel)==m.zeros(3)
assert m.cancel(C[0,0]-S*(1/(4*r)+r*q*q/12)/g)==0
print('characteristic and Lyapunov identities OK')
def check(label,*args):
 sol=SolverFor('QF_NRA');sol.add(*args)
 status=sol.check();print(label,status);assert status==unsat
a,b,c,d,e,x,y,z,r,g,u,h,S=Reals('a b c d e x y z r g u h S')
check('fixed regression',x>0,S>0,a==x*b,4*a-x*b==S,3*a!=S)
check('PSD floor',x>0,S>0,3*x*c==y*S,d*S>=c*c,9*x*x*d<y*y*S)
check('cone Jacobian',u>0,r>0,u*u==5,r*r<=5,r>u)
check('timelike shell',x>0,x<=1,y>=1,y<=4,x+y>5)
check('no exact bare vacuum at nonzero frequency',x!=0,x*S==0,S!=0)
check('acoustic speed',g>0,g<=1,3*x*x==1+2*g,x*x>1)
check('Routh Hurwitz',g>0,r>0,x>0,3*r*(1+2*g)*x<=3*r*x)
check('density bound',x>0,g>0,g<=1,r>0,u>0,u*u==3,3+r*r*x*x<2*u*g*r*x)
check('smoothed bound',x>0,g>0,g<=1,r>0,u>0,u*u==2,2*x*x+r*r<2*u*g*x*r)
