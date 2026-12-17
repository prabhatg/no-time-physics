from z3 import Reals,SolverFor,unsat
y,e,a,k,t,q,l,d,c,b=Reals('y e a k t q l d c b')
def no(lbl,*args):
    s=SolverFor("QF_NRA")
    s.add(*args)
    assert s.check()==unsat
    print(lbl,'unsat')
no('clipped last pole',0<y,y<=e,e<=1,t>0,q>0,t/(t+e*e*q)>t/(t+y*y*q))
no('omitted interval',0<e,e<=1,t>0,q>0,t/(t+e*e*q)>1)
no('integrated leading moment',0<e,e<1,t>0,e*(e*t/(e*e)+t*(1/e-1))!=t*(2-e))
no('domination',q>0,l>=0,d>0,q*d<=1+l*q,d>1/q+l)
no('Gaussian overlap',k>0,k<=a,1/(a*a)+1/(4*k*k)>5/(4*k*k))
