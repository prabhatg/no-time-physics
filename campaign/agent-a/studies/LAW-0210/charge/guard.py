from z3 import Reals,SolverFor,unsat
from sympy import symbols,simplify,diff,atanh
a,b,w,g,f,t,q,c,d,x=Reals('a b w g f t q c d x')
def no(label,*args):
 z=SolverFor('QF_NRA');z.add(*args);assert z.check()==unsat;print(label,'unsat')
no('beta=1 optimum',b>=0,b<=1,g>0,x>0,g*x<=4,2*b-b**3*g*x/6>2-g*x/6)
no('interior optimum',b>=0,b<=1,g>0,x>0,g*x>=4,w>0,w*w*g*x==4,
   2*b-b**3*g*x/6>4*w/3)
no('zero filter',f>=0,f<=1,c>=0,d<=c,f*d>c)
no('threshold ordering',a>b,b>0,t>0,c>0,d>0,c*c*(t+a)**3==d*d*(t+b)**3,c>=d)
no('scalar factor',t>a,a>0,t*b*b==t-a,b>0, (10*b*b - g*t*b**4)*(10-g*(t-a))<0)
no('neutral partners',t>a,a>0,t*b*b==t-a,b>0,
    (12-4*b*b-g*t*b*b)*(8*t+4*a-g*t*(t-a))<0)
no('old Dirac',t>a,a>0,t*b*b==t-a,b>0,g>0,
    (60-20*b*b-g*t*b*b*(5-2*b*b))*(40*t+20*a-g*(t-a)*(3*t+2*a))<0)
no('one scalar double',t>=0,g>0, 2*t+3*t**3/3<2*t)
no('integrated gate',x<=c,d<=w,q==x+d,q>c+w)
no('half kernel',t>0,x>=t,x/(x+t)<1/2)
u,h=symbols('u h',positive=True)
for i in [1,2]:
 P=atanh(u)-sum(u**(2*j-1)/(2*j-1) for j in range(1,i+1))
 assert simplify(diff(P,u)-u**(2*i)/(1-u*u))==0
 R=u/(2*(1-u*u))-(i*2+1)*atanh(u)/2+sum(sum(u**(2*j-1)/(2*j-1) for j in range(1,l+1)) for l in range(1,i+1))
 assert simplify(diff(R,u)-u**(2*i+2)/(1-u*u)**2)==0
print('beta primitives exact')
