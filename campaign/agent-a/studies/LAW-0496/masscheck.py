"""Independent Rainville observable and calibration audit. Standard library."""
from math import atan,pi,sqrt,fsum,erfc
from statistics import NormalDist
# Masses in u and energies in u c^2. p = m_u c^2 delta / hbar.
H=1.00782503223; D=2*H-.00154828629
neutron=1.00866491606
electron=.000548579909
M=3.990312716e-7/299792458*1e12 # convert inverse pm to u c^2 (2005)
eV=931494100
tunit=6.62607015e-34/(2*pi*eV*1.602176634e-19)
data={'S':(31.9720711744,.00843729682,.9997441643450,.143472991,2.1e-7,5.2e-7),
      'Si':(27.97692653465,.00825690198,.9997151241812,.146318275,-9.7e-7,8.0e-7)}
# Stable nonlinear remainder f(x)-x for small p
def rem(x,p):
    a=p*x
    if abs(a)<.2:
        return x*fsum((-a*a)**k/(2*k+1) for k in range(1,18))
    return atan(a)/p-x
def ion(i,p):
    x,m,R,*_=data[i]
    a=x+H-electron
    b=a*R
    u=a*(1-R)
    return (atan(p*u/(1+p*p*a*b))/p-u) if p else 0.
def correction(i,p,kind):
    x,m,*_=data[i]
    if kind=='neutral':
        return rem(x,p)-rem(x+H-m,p)+rem(D,p)-rem(H,p)
    if kind=='ion':
        return ion(i,p)+rem(D,p)-2*rem(H,p)
    if kind=='ionH2':
        return ion(i,p)+rem(D,p)-rem(2*H,p)
    raise ValueError(kind)
cut=NormalDist().inv_cdf(1-.0125/2)
def hit(f):
    lo=0.;hi=.001
    assert f(lo)<0<f(hi)
    for _ in range(70):
        x=(lo+hi)*.5
        if f(x)>0:hi=x
        else:lo=x
    return hi
events=[]
print('critical z %.9g unit seconds %.10g'%(cut,tunit))
for i,(x,m,R,w,v,s) in data.items():
    g=m-.00154828629
    E=M*(1/w-1/.557341007)
    print(i,'mass/energy %.12g %.12g printed-input residual %+.9g reported %+.4g z %+.5g p %.6g'%(g,E,1-g/E,v,v/s,erfc(abs(v/s)/sqrt(2))))
    assert abs(1-g/E-v)<s*.04
    Q=(x+H-electron)*(1-R)
    print('neutral minus ion correction eV %.7g individual capture mass gap %.12g (neutron supplied)'%((m-Q)*eV,m+neutron-H))
    events.append((g,E,v,s))
    for kind in ['neutral','ion','ionH2']:
        scale=g/(1-v)
        pmax=hit(lambda p:abs(correction(i,p,kind)/scale-v)-s*cut)
        print('%s p=1 Ecalc %.9g connected ceiling %.10g delta s %.10g'%(kind,g+correction(i,1,kind),pmax,pmax*tunit))
        # test root against direct reference in series range
        assert abs(abs(correction(i,pmax,kind)/scale-v)/s-cut)<1e-7
        if kind=='ion':
            a=x+H-electron
            assert abs(rem(a,pmax)-rem(a*R,pmax)-ion(i,pmax))<1e-16
(a,b,v,s),(a2,b2,v2,s2)=events
def delta(p):return ion('S',p)-ion('Si',p)
central=a*v/(1-v)-a2*v2/(1-v2)
sigma=a*s/(1-v)**2+a2*s2/(1-v2)**2
print('S minus Si gamma %.10g mass %.10g model at p=1 %.10g'%(b-b2,a-a2,a-a2+delta(1)))
print('residual eV %.9g worst sd eV %.9g'%(central*eV,sigma*eV))
for extra in [0.,10.]:
    limit=hit(lambda p: abs(delta(p)-central)-cut*sigma-extra/eV)
    print('extra eV %g conditional cross ceiling %.9g delta s %.9g'%(extra,limit,limit*tunit))
S,Si=data.values()
A=S[0]+H-electron; B=Si[0]+H-electron
j=A*(1-S[2]);k=B*(1-Si[2])
flip=sqrt((j-k)/(k*A*A*S[2]-j*B*B*Si[2]))
print('uncorrected differential sign flip p %.10g'%flip)
for p in [.00001,.001,.01,.1,1]:
    print('p %.8g ratio predicted/observed %.10g'%(p,(a-a2+delta(p))/(b-b2)))
# Conservative recoil variation: use p=1, k=photon energy/(u c²).
# E(k)-E(0) = acos(cos k/sqrt(1+x²))−atan x, x=product mass
from math import acos,cos
for mass,photons in [(32.97,[.8,2.4,5.4]),(28.98,[3.5,4.9]),(2.014,[2.2])]:
    d=0
    for ph in photons:
        k=ph/931.4941
        d+=(acos(cos(k)/sqrt(1+mass**2))-atan(mass)-k*k/(2*mass))*eV
    print('u %.5g rounded photon recoil difference vs quadratic eV %.8g'%(mass,d))
