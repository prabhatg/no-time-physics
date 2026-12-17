"""Certified intervals independent of Brillouin-grid evaluation."""
from flint import arb,ctx
import z3 as z
ctx.prec=128
for s in ['.4','.2','.1','.05','.01']:
    m=arb(s)
    A=8*(m/2).asinh()
    C=(2*A.sinh()).log()
    T=(2*(A.cosh()-1)).log()
    lo=3*(C+T)-2*((4+m)**2+4).log()
    hi=6*C+(3*A).tanh().log()/2-4*(arb(2).log()+2*(m/8).sqrt().asinh())
    assert lo>0 if s=='.4' else hi<0
    print(s,lo,hi)
    if s=='.2':
        assert A.tanh()<A and (A/2).tanh()>arb(1)/3
x,y,t=z.Reals('x y t')
def check(desc,*conditions):
    s=z.SolverFor('QF_NRA')
    s.add(*conditions)
    assert s.check()==z.unsat
    print(desc,'unsat')
check('lower derivative',x>0,y>0,y*y==4+x*x,48*(x+4)<=4*y)
check('upper derivative',x>0,x<=.2,y>0,y*y==4+x*x,12<=4*y)
check('central derivative',x>=.2,x<=.4,y>0,y*y==4+x*x,t>0,t*t==8*x+x*x,16*t<=4*y)
check('electric width',x>=0,y>0,y*y==x+x*x/4,x>0,(y+x/2)*(1+x/4)!=y*(1+(y+x/2)/2))
