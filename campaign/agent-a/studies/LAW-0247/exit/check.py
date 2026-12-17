from z3 import Reals, SolverFor, unsat, sat
from flint import arb,ctx
def test(label,expected,*claims):
    s=SolverFor('QF_NRA')
    s.add(*claims)
    result=s.check()
    print(label,result)
    assert result==expected

g,a,b,H,r,J,d,F=Reals('g a b H r J d F')
test('positive_transfer_gain_outside_band',unsat,g>0,
    a*(1+g*g)==9+16*g*g,(a<9)|(a>=16))
test('vacuum_trace_jump',sat,d==0,g>0,r>0,4*r==F,F>r)
test('energy_nonconservation',unsat,-J+(J-(3*H+g)*d)+(g*d-H*(4*b-F))!=-H*(3*d+4*b-F))
test('same_total_lower_trace',sat,r>0,d==r,4*r>d)
ctx.prec=128
for w in (0,2,4,6,8,10,12):
    gamma=arb(2)/5
    amp=((9+16*gamma**2)/(1+gamma**2)).sqrt()*(-arb(w)**2/2).exp()
    print('flat unit step amplitude',w,amp.str(14))
    if w==10:assert 6*arb('1e-22')<amp<7*arb('1e-22')
