"""Arithmetic certificates for the single-clock approximation and a reduced ODE barrier."""
from flint import arb as A, ctx
from z3 import Reals, SolverFor, Or, sat, unsat, RealVal as R
from math import floor, log10

def bracket(x):
    p=floor(log10(abs(float(x))))-5
    scale=A(10)**p
    i=floor(float(x/scale))
    assert (i-1)*scale < x < (i+2)*scale
    return f"[{i-1},{i+2}]e{p}"

def run(bits):
    ctx.prec=bits
    M=A('2.435e27')
    H=A('1500e9')**2/(A(3).sqrt()*M)
    m=A('.005')
    u=H/m
    assert A('.106')<u<A('.107')
    P=1+4*u*u
    pi=A.pi()
    target=A('2.1e-9')
    q0=A('1e-16')
    l=(A(21).sqrt()-3)/2
    def norm(l):
        return (l*A(2).log()).exp()*(A('1.5')+l).gamma()/A('1.5').gamma()
    def phi(l):
        return norm(l)*H/(2*pi*l*target.sqrt())
    C=norm(l)
    A0=(C*H/(4*pi*l*M*q0))**2
    r=2*(H/M)**2/(P*pi*pi*target)
    x=A('.001')
    nu=l+A('1.5')
    hankel=(x.bessel_j(nu)**2+x.bessel_y(nu)**2).sqrt()
    rel=(pi*x**3/2).sqrt()*hankel*(l*x.log()).exp()/C-1
    assert abs(rel)<A('1e-5')
    assert (A0/target).log() < -A('.05') and 1-2*l < A('.94')
    assert (1/A0.sqrt())>A('1e15')
    mu=(u**(-2)-A('2.25')).sqrt()
    y=A(-15).exp()
    b=y*y/(4*(1+mu*mu).sqrt())
    heavy=H/(2*pi*P.sqrt())*(y**3*(pi*mu/2).coth()/mu).sqrt()*b.exp()
    # Spectator timing control, fixed separately from the real hilltop.
    s=A('.0175')
    control=(norm(s)*H/(2*pi*s*phi(s)))**2
    assert abs((control/target).log())<A('.05') and A('.94')<1-2*s<A('.99')
    # Enclose every allowed tilt simultaneously, not just the central value.
    band=A('0.0175','0.0125')
    # Simple conservative envelope to avoid dependency widening in the output.
    assert norm(band)<A('1.1') and H<A('.00054')
    assert 12>A(100)*(band*(3+band)).upper()
    pmax=A('1.1')*A('.00054')/(2*pi*A('.005')*(target*(-A('.05')).exp()).sqrt())
    assert pmax<A(500)
    qmax=A(500)/(10*M)
    minN=(A('.01')/qmax).log()/A('.038')
    assert minN>A(1400)
    # Exploratory extension: even the entire expansion from the pivot until today.
    k=A('.05')*A('1.973269804e-7')/A('3.0856775814913673e22')
    Nh=(A('1.1')*H/k).log()
    assert Nh < 63 and (A('.01')/qmax).log()>54
    out=dict(N_today_upper=Nh,H_J_eV=H,H_over_m=u,lambda_grow=l,ns=1-2*l,fNL=5*l/6,
        Cnu=C,Hankel_relative_correction=rel,A_upper=A0,A_gap_lower=target/A0,
        classical_drift_over_single_band=1/A0.sqrt(),required_phi_eV=phi(l),
        phi_initial_eV=2*M*q0,linear_N_to_percent=(A('.01')/q0).log()/l,
        N_before_q0_for_target=(2*M*q0/phi(l)).log()/l,
        Pt=r*target,r_normalized_to_observed=r,r_self_lower=r*target/A0,
        mu=mu,heavy_fluctuation_upper_eV=heavy,
        control_phi_eV=phi(s),control_A=control,control_fNL=5*s/6,
        band_phi_cap_eV=pmax,band_q_cap=qmax,band_minimum_N=minN)
    return {k:bracket(v) for k,v in out.items()}

a=run(128)
assert a==run(192)
for k,v in a.items():print(k,v)

def test(label,*conds,status=unsat):
    solver=SolverFor('QF_NRA')
    solver.set(timeout=5000)
    solver.add(*conds)
    result=solver.check()
    print(label,result)
    assert result==status
l,f,q,k,b,t,h,u,d,Y,V,g,z,B,Amp,p=Reals('l f q K b theta h u delta Y V g z B Amp p')
alpha=l*(3+l)
v=(1-q*q)**2
band=[l>=R('.005'),l<=R('.03')]
test('tilt',l>0,alpha==3,1-2*l>=R('.94'))
test('field_scale',*band,f>0,alpha*f*f==12,f<=10)
# Growing/decaying decomposition in units of q and d q/dN.
test('unique_growing',l>0,q==Amp+B,p==l*Amp-(3+l)*B,p==l*q,B!=0)
test('same_value_different_orbit',l>0,alpha==3,q==1,q==Amp+B,
     p==l*Amp-(3+l)*B,p==0,Amp<1,status=sat)
# Source budget including the sign of the kinetic contribution.
test('source',q>=0,100*q<=1,k>=0,b>=0,k+b+v<=1,-b<=t,t<=b,
    Or(4*v-2*k+t>4,4*v-2*k+t<4-12*q*q))
grow=[q>=0,100*q<=1,h>=R('.9'),h<=R('1.1'),g>=0,g<=q*q]
dz=alpha*(1-q*q)-(3*h+g)*z-z*z
test('lower_growth',*grow,l>=R('.005'),z==R('.0045'),dz<=0)
test('upper_growth',*grow,*band,z==R('.034'),dz>=0)
test('efold_growth',*grow,z<=R('.034'),z>=R('.038')*h)
test('scalaron_excursion',u<=R('.107'),u>0,0<=q,100*q<=1,
    6*u*q*q>=R('.0045')*R('.0144'))
# Use safe independent boxes for the two nonlinear constraint terms.
box=[u>=R('.106'),u<=R('.107'),Y>=R('.0305'),Y<=R('.0602'),
     V>=-R('.0144'),V<=R('.0144')]
test('Y_box',u>=R('.106'),u<=R('.107'),d>=-R('.0144'),d<=R('.0144'),
     Y==4*u*u+d,Or(Y<R('.0305'),Y>R('.0602')))
expr=4*u*u*((1+Y)*h*h-1)+4*u*V*h-Y*Y
test('lower_h',*box,h==R('.9'),expr>=-4*u*u*R('.0002'))
test('upper_h',*box,h==R('1.1'),expr<=0)
