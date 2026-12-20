"""Synthetic material and static beam transfers. Units as in protocol.md."""
from math import sqrt,exp,hypot
import numpy as np
from flint import arb as A,ctx
ctx.prec=160
for phi in [0,.05]:
    n=exp(-phi)
    print('potential %.6g lapse %.10f'%(phi,n))
    for m in [0,1,2]:
        E=lambda k: hypot(n*m,n*n*k)
        lab=E(1/n)/hypot(m,1)
        print('mass %.0f rest %.10f fixed proper p %.10f fixed coordinate k %.10f'%(m,E(0),lab,E(1)/hypot(m,1)))
        assert abs(lab-n)<1e-10 and abs(E(0)-m*n)<1e-10
    # -n^3 Lap_x/(2M) - n^2 alpha/r_x. Exponential 1s state minimizes exactly.
    M=2/3; alpha=.1
    radius=n/(M*alpha)
    energy=n**3/(2*M*radius**2)-n*n*alpha/radius
    assert abs(energy/(-M*alpha**2/2)-n)<1e-10
    print('Coulomb coordinate radius, binding, ratio %.10f %.10f %.10f'%(radius,energy,energy/(-M*alpha**2/2)))
    print('coordinate frequency for unit proper gap hbar=1,1.01 radians %.10f %.10f'%(n,n/1.01))
    print('volume count factor, fixed proper T supported radiation, bare pressure source, vacuum local density source %.10f %.10f %.10f -2'%(1/n**2,n,2*n))
    print('at rest fresh register injection in asymptotic kT_local units %.10f'%(18.726390335554336*n))
# 0334 light-quark response and a separate equal-mass binding contrast. Not interchangeable.
def q(z,a):
    u=A(a);r=u.root(3)
    f=A(z)/u; b=1-2*f; c=f*(z-1)/r
    return A('.093')-A('.036')/r-A('.020')*b*b-A('.00014')*c
ti,pt=q(22,48),q(78,195)
sig=A('1e-15')*(A('2.3')**2+A('1.5')**2).sqrt()
for label,t,p in [('quark',ti,pt),('binding',A('8.72')/A('931.5'),A('7.92')/A('931.5'))]:
    print('equal mass proxy',label,t.str(9),p.str(9))
    for eps in (A(0),A('1e-10'),A('1e-12')):
        eta=eps*(t-p)/(1+eps*(t+p)/2)
        print('epsilon eta residual',eps.str(4),eta.str(10),((eta+A('1.5e-15'))/sig).str(8))
    upper=A('1.5e-15')+A('1.96')*sig
    print('outer epsilon', (upper/(abs(t-p)-upper*(t+p)/2)).str(10))
# Six azimuths. Fixed momentum perpendicular to the beam plane.
z=np.cos(np.arange(6)*np.pi/3)
K=(1-z[(np.arange(6)[:,None]-np.arange(6))%6])**2
print('six eigenvalues',' '.join('%.6f'%(v if abs(v)>1e-10 else 0) for v in np.linalg.eigvalsh(K)))
assert np.allclose(np.linalg.eigvalsh(K),[-6,-6,0,1.5,1.5,9],atol=1e-10)
print('operator errors scalar positive-part bound',np.max(abs(2-K)),-np.linalg.eigvalsh(K)[0])
# Conditional 3 quoted-error mapping with static Newtonian A=1/2 and nonnegative calibrated deficit.
for w0 in [.5,.01,1e-9]:
    gap=.5*9e-5
    print('floor, max shear excess, vector weight, parallel residue %.10g %.10g %.10g %.10g'%(w0,2*gap/w0,gap/w0,(1/w0-1)*gap))
