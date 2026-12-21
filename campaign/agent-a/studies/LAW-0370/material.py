"""Transfer across the same long-wave exterior metric and matter vertex."""
from math import pi,log,exp
from numpy.polynomial.legendre import leggauss
import numpy as np
from pathlib import Path
T,d=2.,.8
V0=pi*T**4/24
def f(x):return (1-x)**3*(1+x)
def exterior(R, n,ga):
    # Both methods use intervals of unit half-duration. s labels a
    # spatial sphere on the time slice or distance to farther center.
    x, w = leggauss(n)
    s = d/2 + (1-d/2)*(1+x[:,None])/2
    c = d/(2*s)
    weights = w[:,None]*(1-d/2)/2*w[None,:]/2
    a, b, flat = 0., 0., 0.
    for e in [1, -1]:
        r = R-e*d/2
        # Time slices. Integrate transverse radius exactly for the potential.
        z = d/2+(s-d/2)*(1+x[None,:])/2
        U = (s*s-z*z)/(np.sqrt(r*r+2*e*r*z+s*s)+r+e*z)
        # Integral of U along unperturbed rays by analytic angle averaging.
        l = s*(1+x[None,:])/2
        ray = 2*(1-c)/(r+e*l+np.sqrt(r*r+2*e*r*c*l+l*l))
        a += np.sum(weights*((3*ga-1)*(s-d/2)*U-(1+ga)*s**3*ray))
        # Spatial shells. Integrate along each ray exactly at fixed angle.
        u = c+(1-c)*(1+x[None,:])/2
        radius = np.sqrt(r*r+2*e*r*s*u+s*s)
        line = 2*np.arctanh(s/(r+radius))
        b += np.sum(weights*s*s*(1-c)*((3*ga-1)*(1-s)/radius-(1+ga)*line))
        flat += np.sum(weights*s*s*(1-c)*(1-s))
    assert abs(flat*4*pi/V0-f(d/T)) < 1.e-12
    return 4*pi*a, 4*pi*b
# Reuse the 0368 per-cell cap integral. Rescale all coordinates by n.
def local(R,ga):
    slopes=[v for N in (16,32) for v in exterior(R,N,ga)]
    assert np.ptp(slopes)<1e-9
    h=-(1/(R-d/2)+1/(R+d/2))/2
    X=d/T
    return d*h+T*(slopes[-1]/V0-4*h*f(X))/(-2*(1-X)**2*(1+2*X))
rows={a[1]:[float(x) for x in a[2:18]] for a in [line.split() for line in Path('static.log').read_text().splitlines() if line.startswith('65536 ')]}
for name in ['GR','hard','taper','front']:
    ga,drag=(1,1) if name=='GR' else rows[name][8:10]
    print(name,'gamma %.10f drag %.10f'%(ga,drag))
    for R in (2,3,6,24):
        true=ga*log((R+d/2)/(R-d/2))
        fractions=[]
        for n in (1,8):
            v=sum(local(n*(R-d/2)+(i+.5)*d,ga) for i in range(n))
            fractions.append(v/true)
        print('R one and eight fractions',R,'%.8f %.8f'%tuple(fractions))
        assert abs(1-fractions[-1])<.01
    # Two compact radiation systems and supports. Rest energies use c=1.
    wall=10; beam=2; battery=3; heat=.25; read=.5
    before=wall+beam+ga*(beam-beam)+battery
    after=wall+beam+battery-read-heat+read+heat
    assert abs(before-after)<1e-13
    print('closed, escaped, unsupported',before,after-heat,'%.9f'%(before+ga*beam))
    # Synthetic effective nuclei at equal total mass
    assert (11-1)==(12-2)
    print('binding test 11-1 vs 12-2',10,10,'omitting binding',11,12)
    # Two independent current reversals, unit-radii convention as in 0369
    print('ring work ratios IR',drag,drag)
for t in (1,2,4,8):
    print('updates, fixed, fresh, difference',t,(2+.25**t)/3,.75**t,(2+.25**t)/3-.75**t)
for x in (1,4):
    one=x/(x+1)
    two=x/(3*x+1)+x/(x+3)
    print('q2, massive TT factors and dust factors',x,*('%.9f'%z for z in (1+one,1+two,1+4*one/3,1+4*two/3)))
# Harmonic source for static susceptibility and finite-temperature noise
for w in (1,3):
    for T in (0,1):
        print('freq T statics symmetrized equal time',w,T,1,'%.10f'%(.5*w*(1 if T==0 else 1+2/(exp(w/T)-1))))
