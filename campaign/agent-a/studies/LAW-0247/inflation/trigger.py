"""Arb enclosures, not a fit of the thermal yield."""
from flint import arb as A,acb as C,ctx
from z3 import Reals,SolverFor,sat,unsat

def enclose(x):
    # Extract a five-digit decimal enclosure and verify both endpoints.
    from math import floor,log10
    p=floor(log10(abs(float(x))))-4
    b=A(10)**p
    i=floor(float(x/b))
    assert b*(i-1)<x<b*(i+2)
    return '[%d,%d]e%d'%(i-1,i+2,p)

def run(bits):
    ctx.prec=bits
    pi=A.pi()
    u=A(1)/10
    m=A('0.00543157422')
    H=u*m
    phi=1+4*u*u
    M=A('2.435e27')
    As=A('2.1e-9')
    a=A(7)/400
    Cnu=2**a*(A('1.5')+a).gamma()/A('1.5').gamma()
    s=Cnu*H/(2*pi*a*As.sqrt())
    n140=(A('2.35e-4')/A('1.4e11')*(A('3.91')/100)**(A(1)/3)*H/(A('.05')*A('6.395e-30'))).log()
    ne=n140-A('11.9512206')
    assert ne>15
    sc=s*(a*ne).exp()
    mass=H*(a*(3+a)).sqrt()
    r=2*(H/M)**2/(phi*pi*pi*As)
    f=5*a/6
    assert r<A('.033') and abs(f+A('.9'))<A('10.2')
    lo=H/sc
    hi=4*pi*mass/A('1e12')
    assert lo>A('1e-6') and hi<A('2e-15')
    result=dict(H_J_eV=H,H_E_eV=H/phi.sqrt(),root_vacuum_GeV=(3*M*M*H*H)**(A(1)/4)/10**9,
                abs_mass_eV=mass,normalization=Cnu,clock_pivot_eV=s,
                N_to_140=n140,N_to_trigger=ne,clock_trigger_eV=sc,
                stress_fraction_bound=((a*H)**2+mass**2)*sc**2/(6*M*M*H**2),
                fNL=f,gNL=25*a*a/27,tauNL=a*a,gap_fNL=A('5.1')/f,
                tensor=r,gap_tensor=A('.033')/r,
                epsilon_if_canonical=r/16,g_lower=lo,g_upper=hi,loop_factor=(lo/hi)**2)
    mu=(1/u**2-A('2.25')).sqrt()
    b=pi*mu
    scale=H/(2*pi*phi.sqrt())
    for N in [0,15]:
        x=A(-N).exp()
        # Direct complex evaluation independent of the analytic triangle estimate.
        def hankel(order):
            w=C(x)
            return (w.bessel_j(-order)-(-C(0,1)*pi*order).exp()*w.bessel_j(order))/(C(0,1)*(pi*order).sin())
        nu=C(0,mu)
        pref=scale*(pi/2*(-b).exp()*x**3).sqrt()
        mode=hankel(nu)
        slope=(nu+A('1.5'))*mode-x*hankel(nu+1)
        amp=pref*abs(mode)
        vel=pref*abs(slope)
        t=x*x/(4*(1+mu**2).sqrt())
        upper=scale*(x**3*(b/2).coth()/mu).sqrt()*t.exp()
        speed=(1/u+2*t)*upper
        assert amp<upper and vel<speed
        rmsY=phi*upper/(M*A('1.5').sqrt())
        rmsV=phi*u*speed/(M*A('1.5').sqrt())
        for k,v in [('q_eV',amp),('q_N_eV',vel),('q_bound_eV',upper),('q_N_bound_eV',speed),
                    ('deltaY_bound',rmsY),('deltaV_bound',rmsV),('S_bound_conditional',10*(rmsY+rmsV))]:
            result[k+'_'+str(N)]=v
    # Rounded inherited finite-difference data. Their numerical errors are separate.
    dn=A('14.9512037')-A('14.9512415')
    ds=(A('1.06088422')/A('1.06085771')).log()
    ratio=ds/dn
    beta=lambda y:y*y/(1+y*y)
    assert ratio< -A('.65') and beta(ratio/10)>A('.00095')
    result.update(rate_S_over_zeta=ratio,rate_beta=beta(ratio),tenth_beta=beta(ratio/10),
                  max_rate_fraction=(A('.00095')/(1-A('.00095'))).sqrt()/abs(ratio))
    return {k:enclose(v) for k,v in result.items()}

low=run(128)
high=run(192)
assert low==high
for key,value in high.items(): print(key,value)

g,t,q=Reals('g rate_weight ratio')
def check(name,clauses,expected):
    s=SolverFor('QF_NRA')
    s.add(*clauses)
    status=s.check()
    print(name,status)
    assert status==expected
check('unprotected_portal',[10**6*g>=1,10**15*g<=2],unsat)
ok=20000*(q*t)**2<=19*(1+(q*t)**2)
check('ten_percent',[100*t*t>=1,q*100 < -65,ok],unsat)
check('pure_translation',[t==0,q*100 < -65,ok],sat)
