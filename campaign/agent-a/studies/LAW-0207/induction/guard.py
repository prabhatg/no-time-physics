import z3 as z
from sympy import symbols,expand,cancel,diff
from fractions import Fraction as F
def no(label,*pred):
    s=z.SolverFor('QF_NRA')
    s.add(*pred)
    assert s.check()==z.unsat,label
    print(label,'unsat')
a,b,r,g,u,h,x,y,l=z.Reals('a b r g u h x y l')
no('Dirac majorant',b>=0,b<=1,2*b*(3-b*b)/3>(40*b*(5-2*b*b))/90)
no('scalar identity',b>0,b<=1,b**3/3!=10*b**3/30)
no('light interior',a>0,b>=0,3*a*a*b-b**3>2*a**3)
no('light boundary',a>=1,b>=0,b<=1,3*a*a*b-b**3>3*a*a-1)
no('retention',r>=0,r<=1,h>=0,u<=h,r*u>h)
no('screened transfer',0<=x,x<1,y*(1-x)==1,100*y<=101,101*x>1)
no('loss of positivity',a>=0,b>=0,b<=a,g>=a,l>0,l<1,g>0,g<=l*(a-b))
no('magnetic cancellation',a>0,75+a<=75)
assert 1+3*F(2,3)**3+3*F(1,3)**3==2
v,Q,m,r=symbols('v Q m r',positive=True)
t=m/(1-v*v)
assert cancel(diff(t*v**3-3*m*(__import__('sympy').atanh(v)-v),v)-v**3*diff(t,v))==0
assert cancel(diff(4*r*(__import__('sympy').atanh(v)-v),v)-2*r*v*diff(t,v)/t)==0
assert cancel((2*v**5+v**3*(5-2*v**2))/30-v**3/6)==0
print('exact family cubic sum, light primitives and stress identity checked')
