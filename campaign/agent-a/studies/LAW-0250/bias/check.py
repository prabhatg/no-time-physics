from flint import arb as A, acb, ctx
from z3 import Solver,Reals,sat,unsat
def test(name,result,*constraints):
    s=Solver()
    s.set(timeout=5000)
    s.add(*constraints)
    print(name,s.check())
    assert s.check()==result
    if result==sat: print(s.model())
d,t,z,e,p,q,x,y,h,C,K=Reals('d t z e p q x y h C K')
test('unpaired bound',unsat,d>=0,z>=0,C>=K,K>=0,x>=-K,y<=C,h<=d*(y-x)+K*z,h>C*(2*d+z))
test('cancel heat',sat,t==1/2,z==0,e==0,d==1,e*t==z,d*(t-e*z)>0)
test('full screen',unsat,z==e*t,e*e==1,d*(t-e*z)!=0)
test('retention',unsat,e>=-.01,e<=.01,1-e*e<.9999)
test('opposite yield',sat,e==.001,t==-.001,z==e*t,z<0)
test('tanh cubic slope',unsat,t>=0,t<=x,t*t>x*x)
def out(*args): print(' '.join(x.str(10) if isinstance(x,A) else str(x) for x in args))
for bits in [128,192]:
    ctx.prec=bits
    print('bits',bits)
    c=A(4)/79
    beta=c/A.pi()**2
    for D in map(A,['.1','1','10','563']):
        P=c*D**2/2+beta*D**4/4
        n=c*D+beta*D**3
        slot=2*c*(2*D+2*A(2).log())/40
        heat=2*(D/2).tanh()/D
        out('D quartic_segment from_zero slot_segment heat_ratio rival_ratio',D,2*D*n/40,P/40,slot,heat,heat/(1+D**2))
        if D==563:assert heat<A('.00356') and slot>1
    T=A(135)
    g=A('106.75')
    M=A('2.435e18')
    H=(A.pi()**2*g/90).sqrt()*T**2/M
    b=A('.83')*T*H
    eta=A('6e-10')
    factor=3*2*c*A('7.04')/(2*A.pi()**2*g/45)
    Tstar=(A('147.7')+(b/(A(79)*T/8)).log())/A('.83')
    out('radiation H_meV b_meV Tstar prefactor',H*10**12,b*10**12,Tstar,factor)
    for omega in [A(0),A(6).sqrt()*A('.064')*5,A(5)]:
        r=omega/10**12/b
        weighted=acb(A(1),-r).gamma()
        amp=abs(weighted)
        phase=weighted.arg()
        out('omega_meV attenuation arg best_phase_minus_arg phase_half_range',omega,amp,phase,-phase,A('1.9')*r)
        for D in map(A,['.001','.00001','.0000001']):
            nominal=amp*D/2
            err=D**3/24
            eps=eta/(factor*nominal)
            out('D eta_max_at_1pct required_epsilon best_phase_error_frac',D,factor*A('.01')*nominal,eps,err/nominal)
            if A('.000009')<D<A('.000011'):assert (eps<A('.01')) == (omega<4)
            if D<A('.0000002'):assert eps>A('.01')
