"""Uniform analytic envelopes for expanding solutions. No rounded data feed Z3."""
from flint import arb, ctx
from z3 import Reals,SolverFor,Or,unsat,sat
ctx.prec=160
D=arb(195)/100
cap=500
e=arb(1)/10000
rmin=arb(10)**10
rmax=arb(10)**52
assert cap**2/(4*rmin)<e and cap*(4*D).exp()/(4*rmin)<e
assert (1+e)*(4*D).exp()<2500
assert 2*rmin*(-4*D).exp()>cap
for n,lo,hi in [(arb(1),1021,1022),(D,48718,48729)]:
    h=((4*n).exp()-(-n).exp())/5
    L=h/(1+e)-1+(-n).exp()
    U=h*(1+e)-1+(-n).exp()
    assert L>arb(lo)/100 and U<arb(hi)/100
    print('Arb Y interval (hundredths)',lo,hi)
assert (rmax+125)*arb(-124).exp()+arb(1)/8<1
assert 2500*arb(-31).exp()<1
print('Arb tail lag < 1, r < 1, p < 1 from N-D = 31 to 230')
b,y,p,f,t,r=Reals('B Y p F t r')
def check(name,clauses,expected=unsat):
    s=SolverFor('QF_NRA')
    s.add(*clauses)
    ans=s.check()
    print(name,ans)
    assert ans==expected
check('trace_floor',[b>0,f>=0,p==-2,f-y-(b+y/2)*p<=0])
check('negative_trace_escape',[b>0,f==-3*b,p==-2,f-y-(b+y/2)*p<0],sat)
check('acceleration',[t>=31,t<=230,y>480-2*t,b-y/4<=1,2*b>=y])
# (K+rho_rad,E)/U = [B*p²/(1+Y)+4*r]/Y²
check('potential_fraction',[y>=20, b>0,b-y/4<=1,p>=-2,p<=1,r>=0,r<=1,
                             50*(b*p*p+4*r*(1+y))>=y*y*(1+y)])
check('pure_radiation',[b>0,y==0,p==0,b*(1+y+p)==r+y*y/4,r==b,2*b>y],sat)
check('stationary_control',[b>0,y==4*b,p==0,b*(1+y+p)==r+y*y/4,r==b,2*b<y],sat)
