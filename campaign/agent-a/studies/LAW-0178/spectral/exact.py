"""Independent scalar exclusions after reduction to one transverse plane."""
import z3 as z

def query(name, clauses, expected=z.unsat, show=()):
    solver = z.SolverFor('QF_NRA')
    solver.set(timeout=5000)
    solver.add(*clauses)
    status = solver.check()
    print(name,status)
    if status==z.sat:
        print(' '.join(f'{x}={solver.model().eval(x)}' for x in show))
    if status==z.unknown:
        print(solver.reason_unknown())
    assert status == expected

r,c,h = z.Reals("q_squared cos sin")
phase = [r>0,r<=12,8*c==8-r]
query("flat-transverse",phase+[z.Or(c>=1,c<=-1)])
# Matrix [[c,-h],[h,c]], h=2s sqrt(1-s²), s²=r/16.
query("norm-error",phase+[64*h*h==r*(16-r),c*c+h*h!=1])
u,v = z.Reals("plus_weight minus_weight")
query("unequal-edge-weights",phase+[h>0,h*h+c*c==1,u+v==1,h*(u-v)==0,u!=v])
# D eigenvalue -i h on the exp(-i omega) convention. For v=(I+iD)A,
# negative frequency weight per transverse edge is (1-h)^2/2.
query("dressed-zero-away-from-quarter-turn",phase+[h>=0,h*h+c*c==1,(1-h)**2==0,r!=8])
query("dressed-zero-control",phase+[h>=0,h*h+c*c==1,(1-h)**2==0],z.sat,[r,c,h])
# One incidence of the origin face varies by real sign d. All single-edge
# records use only d². The squared star leakage to B is (1-d)²/96.
d,p = z.Reals("sign survival")
query("gradient-defect",[d*d==1,p==(1-(1-d)**2/48)**2,p<z.Q(99,100)],z.sat,[d,p])
