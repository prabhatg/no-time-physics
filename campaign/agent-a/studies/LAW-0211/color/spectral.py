from z3 import SolverFor, Reals, unsat
from fractions import Fraction as F
def chk(title,*c):
    t=SolverFor("QF_NRA");t.add(*c);assert t.check()==unsat
    print(title,'unsat')
a,b,c,d,e,f,g,q=Reals('a b c d e f g q')
chk('spectral window',a>0,c>=0,d>=0,a*a*d<=c,d>c/(a*a))
chk('leakage to other bands',a>0,b>=0,c>=0,d>=0,e>=0,
    c*c>=b*b*(1-e), 18*b*b==1,
    d>=c-a, a*a<=e,e<=1, c<=b, d<b*(1-e)-a)
chk('inverse slope',a>0,b>a,d>0,c>=0,c*(a+d)>c*(b+d))
# O is normalized real trace, nonzero only on three central elements.
obs=[F(1),F(-1,2),F(-1,2)]+[F(0)]*24
assert sum(obs)==0 and sum(x*x for x in obs)/27==F(1,18)
print('Haar second moment',F(1,18))
