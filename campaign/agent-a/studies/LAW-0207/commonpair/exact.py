from z3 import *
p,q,k,w,z,r,a,b=Reals('p q k w z r a b')
def reject(tag,*cs):
    s=SolverFor('QF_NRA')
    s.add(*cs)
    assert s.check()==unsat
    print(tag,'unsat')
reject('static',p>0,q>0,k>0,p>5*q,p*k*99<=100*q*k)
reject('coupling',p>0,q>0,k>0,p>5*q,p*p*k<=25*q*q*k)
reject("static budget",p>5*q,q>0,k>0,z>0,z<=4*k,100*q*z>99*p*k)
reject('two atoms',a+b==w+z,4*a+b==4*w+z,a!=w)
