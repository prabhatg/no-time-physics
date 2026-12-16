import z3 as z
from fractions import Fraction as F
def no(name,*args):
    s=z.Solver()
    s.add(*args)
    assert s.check()==z.unsat
    print(name,'unsat')
a,b,d,e,f,g,r,t=z.Reals("a b d e f g r t")
no('negative row',a>0,d>0,2*d*b>=-a,a+d*b<=0)
no('lost density at unbounded tail',d>0,f>=0,r>0,t>0,d*t>r+d*f,g>=-f,d*t+d*g<=r)
no('negative bare avoidable at undiluted target',a>0,16*a>=17*a)
no('dilution ambiguity',a>0,17*b*a==16*a,17*b!=16)
no('static shift at zero transfer',a>0,g==a/(1-0*d),g!=a)
assert sum(F(1,100) for _ in range(8))+F(92,100)==1
