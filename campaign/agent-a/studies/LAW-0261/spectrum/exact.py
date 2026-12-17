from z3 import *
# hard x=y=Q/2 at the proposed masses
for q in (60000,65000,90000):
    x,y=Reals('x y')
    m=9059
    a=(q*q-m*m)-2*m*(x+y)
    cut=[x*10>=3*q,x*20<=13*q,y*10>=3*q,y*20<=13*q,2*x*y<=a,a<=4*x*y]
    def check(label,more,expected):
        p=SolverFor('QF_NRA')
        p.add(*cut,*more)
        result=p.check()
        print(q,label,result)
        assert result==expected
        if result==sat: print(p.model().eval(x),p.model().eval(y))
    check("cheaper witness",[2*x==q,2*y==q,2*m*(x+y)<q*q-m*m],sat)
    check("subthreshold",[x+y<q-m],unsat)
    check("single-quark energy reached",[2*m*(x+y)>=q*q-m*m],unsat)
    check("negative chiral trace",[(q*q-m*m)*(4*x*y-a)+2*y*y*(a+2*m*y)<0],unsat)
