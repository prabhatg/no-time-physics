from z3 import Reals, SolverFor, sat, unsat, RealVal as q
def check(name,want,*constraints):
    s=SolverFor("QF_NRA")
    s.add(*constraints)
    got=s.check()
    print(name,got)
    assert got==want
    if got==sat:
        witness=s.model()
        assert all(bool(witness.eval(i)) for i in constraints)
        print("c t u v",*(witness.eval(i) for i in (c,t,u,v)))
m,l,c,t,u,v=Reals('m l c t u v')
check('pulse_in_short_force_band',unsat,m>=q("1.60132"),m<=q("1.60133"),l*m==q("197.32698046"),l<=57)
check('zero_trace_nonzero_yield',unsat,m>0,t>0,m*m*t==c*c*(u*u+v*v),c==0)
check('smaller_wave_exactly_cancels',unsat,c*c+t*t>u*u+v*v,(c+u)**2+(t+v)**2==0)
check('equal_opposite_wave_cancels',sat,c*c+t*t==1,u*u+v*v==1,(c+u)**2+(t+v)**2==0)
