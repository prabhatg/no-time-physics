import sympy as s
from z3 import Reals, SolverFor, unsat, sat
u,v,c,x,j,k,d=s.symbols('u v c x j k d')
K=j*k+3*c*(v*v*j+u*u*k)
d=(x+6*c)*j*k-9*c*(u**3*k+v**3*j)
m=3*k+9*c*v*v+(x+6*c)*k/u-9*c*v**3/u
n=3*j+9*c*u*u+(x+6*c)*j/v-9*c*u**3/v
assert s.expand(u*(j*m-3*K)-d)==0
assert s.expand(v*(k*n-3*K)-d)==0
assert s.expand(d-(x+6*c)*K+3*c*(m*u**3+n*v**3))==0
w=s.symbols('w')
D=u*(w*(12*u-9+2*x/u)-3)/2
assert s.simplify(w*(3-(4*x-2*D/w)/(3*u))+c*u**2*(4*w-1)-
                  (w*(4*u+4*c*u*u-2*x/(3*u))-1-c*u*u))==0
print('Hamiltonian background solve and gradient simplification exact')
def check(label,*claims,result=unsat):
    t=SolverFor('QF_NRA')
    t.add(*claims)
    out=t.check()
    print(label,out)
    assert out==result
u,x,c,t,y,w,d=Reals('u x c t y w d')
check('small u excluded',x>=3*u*(1-u),x<6*u*u*(1+c*u),u>0,100*c<1,100*u<=33)
check('large x gives J>18',x>=8,u>0,(12*u-9)*u+2*x<=18*u)
check('large x gives J>x/y',x>=8,u>0,(12*u-9)*u+x<=0)
check('small x lower ratio',x>=3*u*(1-u),1000*x<1,100*u>33,1000*u<=998)
check('weight lower',1000*y>=998,100*y<=105,t>0,100*t<=361,36*y**3<=3*t*(1+y+y*y))
check('weight upper',1000*y>=998,100*y<=105,1000*t>=2976,45*y**3>=6*t*(1+y+y*y))
check('tails below two',x>0,18*d>=x,w>0,w<2,100*d<=x*w)
check('coasting pressure',u>0,x>0,3*t==u*(1-w),x*w==4*x+2*d,d==-x,3*t+u!=0)
check('coasting outside the pressure ceiling',u>0,x>0,3*t==u*(1-w),x*w==4*x+2*d,d==-x,t<0,result=sat)
