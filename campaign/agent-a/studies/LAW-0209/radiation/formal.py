from z3 import *
a,b,c,x,y,u,v,w=Reals('a b c x y u v w')
def check(tag,*hyp):
    s=SolverFor('QF_NRA')
    s.add(*hyp)
    assert s.check()==unsat
    print(tag,'unsat')
check('minimax',a>b,b>0,c>=0,x>0,x>=a*(1-c),x<=b*(1+c),c*(a+b)<a-b)
check('saturation',a>b,b>0,c>=0,c*(a+b)==a-b,x*(a+b)==2*a*b,
      Or(x!=a*(1-c),x!=b*(1+c)))
check('strict absorption',a>0,b>0,a*a+b*b<1,(a*a+b*b)*x==b,x<=b)
check('independent widths',a>0,b>0,x>0,y>0,x!=y,a*x*b==a*y*b)
check('affinity',a>0,b>0,a!=b,(a+b)**2<=4*a*b)
import sympy as S
t,b,v=S.symbols('t b v',positive=True)
J=b+v*S.log((b-v)/(b+v))/2
assert S.cancel(S.diff(J,b)-b**2/(b**2-v**2))==0
k=S.symbols('k',positive=True)
F=-2*v+(2+k)*S.atanh(v)-k*v/(1-v**2)
assert S.cancel(S.diff(F,v)-(1-k/(1-v**2))*2*v**2/(1-v**2)**2*(1-v**2))==0
print('exact PV and conversion primitives')
