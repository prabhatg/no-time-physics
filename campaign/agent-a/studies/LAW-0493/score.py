"""Author evaluation in SI and weak dimensionless x. Known archival scores, no fitted event parameters."""
from fringes import *
from math import log2,ceil,erfc
from statistics import NormalDist
import cmath
h=6.62607015e-34
hb=h/(2*pi)
B=2588572455.
force=2.207e-25*9.8
def fixed(d,t,j=B):
    w=force*d/hb
    phi=w/j
    a=phi/2
    D=4*j*sin(a/2)**2
    V=cos(a/2)**2*exp(-t*D)+sin(a/2)**2*exp(-4*j*cos(a/2)**2*t)
    assert D<=2*j
    return D,V,sin(a)/a
print('B check %.10g'%(sqrt(pi*force*299792458/(6*hb))/log(2)))
for name,series in scans().items():
    d,f=(3.9e-6,12700) if name=='Xu' else (1.9e-6,38700/(2*pi))
    data=series[-1]
    t=min(x[0] for x in data)
    D,V,r=fixed(d,t)
    print('%s D %.9g/s cap %.9g response %.12g'%(name,D,V,r))
    for w in (False,True):
        _,amp,S,p,_=fit(data,f,w,V)
        print('weight %d amplitude %.8g SSE %.8g conditional p %.9g'%(w,amp,S,p))
    # The uncharged k=2 cap for full phase response and arbitrary larger J follows by inversion.
    if name=='Xu':
        tau=(1+log(2))/D
        print('fitted crossing cap %.8g z %.8g conditional lnLR %.8g'%(tau,(8.4-tau)/.4,((8.4-tau)/.4)**2/2))
    # Common contact counter at a complete cell. Contrast is 1 before any ordinary losses.
    print('shared contact stop, integer cells',int(B*t),'ideal magnitude 1')
print('Xu spatial fits only, d(um) fitted and max crossing (s), no error bars')
for d,t in list(csv.reader(open('Xu2c.csv')))[1:]:
    D=fixed(float(d)*1e-6,0)[0]
    print('%s %s %.7g'%(d,t,(1+log(2))/D))
# Competition is geometric, no arrival times supplied.
x=.516*1.499
sx=sqrt(.516**2*(.013**2+.008**2)+1.499**2*(.008**2+.005**2)-2*x*.29*.013*.008)
def chi(x,model):
    p=(4*x)/(pi+4*x)
    if model=='smooth': return .5*x*x/(1+x*x)
    # First gap 1 or 2. Later gaps are coupled or marginally matched iid.
    if model=='iid':
        first=(p+p*p)/2
        f=(p+2*p*p+p**3)/4
        gain=1-first+1j*first*(1-f)/(1-1j*f)
    else:
        mass=1-p
        gain=0j
        for n in range(160):
            gain+=mass*(1j)**(n//2)*((1+1j)/2 if n%2 else 1)
            mass*=p
        assert mass<1e-30
        if model=='paid': gain=1-p+p*gain
    return (1-abs(gain)**2)/2
for label in ['smooth','paired','paid','iid']:
    c=chi(x,label)
    slope=(chi(x+1e-6,label)-chi(x-1e-6,label))/2e-6
    sd=hypot(hypot(.013,.014),sx*slope)
    z=(.198-c)/sd
    print('%s chi %.9f z %.6f p %.8g'%(label,c,z,erfc(abs(z)/sqrt(2))))
# Echo of a phase at contact 1 and contact 5. Matching marginals do not fix its value.
for theta in (pi/2,pi):
    v=abs((1+cmath.exp(1j*theta))/2)**2
    print('two-cell lag, angle %.9f fresh %.9f repeated 1'%(theta,v))
# Calibration sensitivity of the exploratory signal test, assuming a Gaussian covariance condition.
from memcheck import assess
for which in (5,10):
    for wt in (0,1):
        z=assess(which,wt,5.178e9,6,32)
        p=z[1]/1008
        k=sqrt((p**(-2/17)-1)/((1512/.0125)**(2/17)-1))
        print('Xu %d W%d m6 exploratory x1512 %.9g std stretch %.5f'%(which,wt,p*1512,k))
