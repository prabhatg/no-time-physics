"""Exact-real algebra only."""
from z3 import Reals,SolverFor,sat,unsat
def check(label,expected,*claims):
    s=SolverFor('QF_NRA')
    s.add(*claims)
    r=s.check()
    print(label,r)
    assert r==expected
h,d,b,a,g,y,v=Reals("h d b a g y v")
common=[d>0,b>=0,h>0,g>0,a<1,y==d+4*b,
        (1+y)*h*h+v*h==d+b+y*y/4]
track=v==-(3*h+(1-a)*g)*d
check('static_stays_on_trace',unsat,*common,v==0,track)
check('moving_denominator_nonpositive',unsat,*common,track,1+y<=3*d)
# d=.0036, b=0, a=0, gamma=.02. A heavy static launch moves off the trace.
check('static_heavy_lag',sat,*common,v==0,10000*d==36,b==0,a==0,
      100*g==2,h<1,10000*(3*h+g)*d>7)
# One scalar statistical measurement admits a nuisance direction.
t,u,dt,du=Reals('t u dt du')
check('unidentified_local_direction',sat,1000*t==25,u==1,dt==1,t*dt+u*du==0)
