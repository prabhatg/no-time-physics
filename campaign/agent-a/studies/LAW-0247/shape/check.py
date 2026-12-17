from z3 import Reals,SolverFor,sat,unsat
p,f,d,q=Reals('p f d q')
def check(name,expected,*domain):
    solver=SolverFor("QF_NRA")
    solver.add(*domain)
    result=solver.check()
    print(name,result)
    assert result==expected
    if result==sat:print('witness',*(solver.model()[i] for i in [p,f,d]))
check('u_lower_tangent',unsat,p>0,d<2*q*f-q*q*p,p*d>=f*f)
check('heat_bound',unsat,p>0,f>0,4*f+d>0,4*(3*p+f)+3*f+d<=3*(4*p+f))
check('u_decreasing_with_f_increasing',sat,p==10,f==1,20*d==1,p*d<f*f,4*f+d>0)
