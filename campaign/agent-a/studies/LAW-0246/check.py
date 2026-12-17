"""Exact nonlinear arithmetic on the normalized thermal system."""
from z3 import Reals,SolverFor,sat,unsat,Or,RealVal as Q
def query(name,target,*cs):
    s=SolverFor("QF_NRA")
    s.add(*cs)
    status=s.check()
    print(name,status)
    assert status==target
d,u,w,r,f,g,y,z,h,U,W,x,a,b,c=Reals('d u w r f g y z h U W x a b c')
query('equal_density_forcing',unsat,w<4,(4-w)*W==d*(4-u)*(g+w*r),
      (4-w)*(W-d*(g+u*r))!=(w-u)*d*(g+4*r))
query('wrong_extra_trace',sat,d>0,w>u,u>0,w<1,r>0,(4-w)*W==d*(4-u)*(g+w*r),
      (4-w)*(W-d*(g+u*r))!=(w-u)*d*(g+(4+u)*r))
query('relative_perturbation',unsat,u>=0,u<1,200*w>=197*u,200*w<=203*u,
      W*(4-w)==w-u,Or(W*597>3*u,-W*597>3*u))
# detuned perturbation can grow even if endpoint signs of the source don't change.
query('density_matched_rest',unsat,h>1,y>0,x>0,r>=0,h*h==r+y+x,
      (1+y)*h*h==r+y*y/4)
query('positive_trace_rest_outside',sat,h>1,y>0,x<0,r>0,h*h==r+y+x,
      (1+y)*h*h==r+y*y/4,y==u*r,u>0,u<1)
# Strongest possible local cancellation using any two-mode correlation.
query('log_variance_floor',unsat,a>=Q('.767'),a<=Q('.768'),
      b>=Q('5.045'),b<=Q('5.047'),c>=-1,c<=1,a*a+b*b+2*c*a*b<18)
