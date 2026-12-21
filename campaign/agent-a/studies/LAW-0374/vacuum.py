"""Free Dirac threshold in a fixed Einstein frame. All energies in eV."""
from decimal import Decimal as D, getcontext
from math import pi,sqrt,exp,expm1
import numpy as np
from numpy.polynomial.legendre import leggauss
getcontext().prec=96

def cutoff(s,R):
    # Euclidean integral of u log(1+y/u) for 0<u<L. Add +2 L y.
    y=(2*s).exp()
    L=D(R)**2
    return -L*L*(1+y/L).ln()+L*y+y*y*(1+L/y).ln()
def calc(s,R,h):
    a,b,c=[cutoff(s+i*h,R) for i in [-1,0,1]]
    return ((c-2*b+a)/(h*h)-2*(c-a)/h)/(-8*(4*s).exp())
print('R sigma power_subtracted_ratio')
for R in [2,10,100,1000]:
    for s in [D('-.1'),D(0),D('.1')]:
        x=calc(s,R,D('1e-12'))
        y=calc(s,R,D('1e-16'))
        ref=D(R)**2/(D(R)**2+(2*s).exp())
        assert abs(y-x)<D('1e-20') and abs(y-ref)<D('1e-28')
        if R==1000: assert abs(y-1)<D('.000002')
        print(R,str(s),format(y,'.14f'))

def impulse(N,boson=False):
    # x=m/T, y=physical momentum/T. Probe gas on a fixed radiation background.
    r,v=leggauss(N)
    x=(r[:,None]+1)*25
    y=(r[None,:]+1)*25
    E=np.hypot(x,y)
    trace=(v[:,None]*v[None,:]*x*y*y/E/(np.exp(E)+(-1 if boson else 1))).sum()*625
    return -3*(4/(2*pi*pi))*trace/(pi*pi*100/30)
for boson,ref in [(False,-.035),(True,-.04)]:
    vals=[impulse(i,boson) for i in (128,256)]
    print('thermal', 'bosons' if boson else 'fermion', *('%.9f'%x for x in vals))
    assert max(abs(x-ref) for x in vals)<1e-6

M=2.435e27
hc=1.973269804e-7
c=299792458.
H0=hc*67400/(c*3.085677581491367e22)
vac=3*.685*H0**2*M**2
ceil=[hc/6.371e6,hc/149597870700.,H0]
print('mass ceilings Earth AU Hubble, DE scale eV^4',*['%.8g'%x for x in ceil+[vac]])
def show(*args):
    print(*('%.9g'%x for x in args))
for name,m,n in [('electron',510998.95069,1),('heavy_triplet',173e9,3)]:
    A=n*m**4/(16*pi*pi)
    print(name,'A, vacuum mismatch after tadpole / rhoLambda')
    show(A,A/(2*vac))
    for d in [1e-6,1e-7]:
        mass=sqrt(8*A)*d/M
        ratios=[(mass/y)**2 for y in ceil]
        assert (min(ratios[:2])>1 if n==3 else max(ratios[:2])<1) and ratios[2]>1
        print('d |mass| scale_m mass_squared_over_Earth AU Hubble ceiling')
        show(d,mass,hc/mass,*ratios)
        print('delta_sigma log_electron_to_Lambda3_change signed_curvature_change/H0sq')
        for ds in [1e-12,-1e-12,-.035*d*d,-.075*d*d]:
            z=4*ds
            change=-(expm1(z)+z*exp(z))*ratios[-1]
            assert abs(change/(-8*ds*ratios[-1])-1)<1e-10
            assert abs(change)>1
            show(ds,7*ds/9,change)
        print('Hubble_budget_linear_sigma, equal_boson_fractional_mass_tolerance')
        show(1/(8*ratios[-1]),1/(4*ratios[-1]))
print('all prescribed threshold tests passed')
