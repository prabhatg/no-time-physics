from z3 import *
from sympy import symbols, simplify, diff, atanh
x,y,w,t,a,b,z,k,g=Reals('x y w t a b z k g')
def no(label,*args):
 s=SolverFor('QF_NRA');s.add(*args);assert s.check()==unsat,label;print(label,'unsat')
no('harmonic mean',a>0,b>0,x>=0,w>=0,w<=1,
 (w*a+(1-w)*b+x)*(w*(b+x)+(1-w)*(a+x))<(a+x)*(b+x))
no('electron optimal',a>0,t>a,g>0, b>0,b*b*t==t-a,
    Xor(2*b*(3-b*b)*6>3*t*g*b**3,g*t*(t-a)<8*t+4*a))
no('new cut',a>0,t>a,g>0,b>0,b*b*t==t-a,k>0,
   Xor(12*k*b>g*t*b**3,g*(t-a)<12*k))
no('magnetic lower',a>0,t>=a,k>0,x>=0,2*x<=1,
   2*t*(1-x)*(a+k/2)<2*a*((1-x)*t+k*x*x))
no('smaller threshold',a>0,b>a,x>0,(x+a)**3>=(x+b)**3)
no('positivity variational collapse',k>0,x>0,k*x>2,x**2-k*x**3>=-x**2)
v,r,c=symbols('v r c',positive=True)
T=r/(1-v*v)
for prim,den in [((T*v**3-3*r*(atanh(v)-v))/6,v**3/6),
                 (4*(atanh(v)-v)-4*(atanh(v)-v-v**3/3)/3,(2*v-2*v**3/3)/T),
                 (4*v**3/(3*r)-4*v**5/(15*r),(2*v-2*v**3/3)/T**2),
                 (4*c*v**3/(3*r),2*c*v/T**2)]:
 assert simplify(diff(prim,v)-den*diff(T,v))==0
print('stress, charge and derivative primitives exact')
