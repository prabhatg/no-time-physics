from z3 import Reals, SolverFor,unsat
def check(label,*h):
    s=SolverFor('QF_NRA');s.add(*h);assert s.check()==unsat
    print(label,unsat)
a,b,c,x,y,p,q=Reals('a b c x y p q')
check('positive spectral weight',a>0,a/(a*a+b*b)<=0)
check('bounded energy difference',a>0,b>0,(a-b)*(a+b)!=a*a-b*b)
check('cosine pair suppression',a>=0,b>=0,c<=1,a*b*(1-c)<0)
check('thermal response',a>=0,b>=a,x>0,x*b+(1+x)*a<0)
check('counter-rotating ratio',b>a,a>0,x>0,(x*b+(1+x)*a)*(1+x)<=((1+x)*b+x*a)*x)
check('balanced visibility',p>=0,p<=1,q>=0,q<=1,p*q+(1-p)*q!=q)
