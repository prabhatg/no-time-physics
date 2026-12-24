"""Finite slab, signed spin and scalar force transfer. SI where indicated."""
from math import sqrt, pi, exp, expm1, log
from statistics import NormalDist
import csv
from scipy.optimize import brentq
from scipy.integrate import quad
M=2.435e18;mp=.938272;mn=.939565;ga=1.2754
f=sqrt(M*mp);b=1/sqrt(6);P=.13498;F=.0921
m0=P*F/f;hc=1.973269804e-10 # GeV um
L0=hc/m0;phi=(1+sqrt(5))/2
L=L0*phi;H=L0/phi
w=1/(1+phi**2);r=1/sqrt(5)
g=ga*mn/(2*f);gs=b*mn/M
G=6.67430e-11;c=299792458.;h=6.62607015e-34
rho=19300.;D=50.;gamma=32.434e6;spin=-.90
# Positive acceleration towards slab, spin slope convention of report.
R=spin*ga*M/(4*pi*f*b*c)
base=2*pi*G*rho*(2*b*b)*1e-6
def slab(l,z,d=D,k=0):
    l=1/sqrt(1/l**2+k*k)
    return l*l/d*expm1(-d/l)**2*exp(-z/l)
def result(z,d=D,k=0):
    l=slab(L,z,d,k);h1=slab(H,z,d,k)
    return base*(w*l+(1-w)*h1),base*r*(l-h1)*R,base*r*(l+h1)*R
def coeff(x):
    return 1/(1+(1-x)**2)
def anchor(x):
    return x*(2-x)/(1-x)
def check(z):
    for l in [L,H]:
        val=quad(lambda x:quad(lambda y:exp(-(z+x+y)/l),0,D)[0],0,D)[0]/D
        assert abs(val/slab(l,z)-1)<1e-12
def output():
    print('f GeV, m0 meV, mL meV, mH meV, lambda um L,H')
    fmt=lambda *xs:print(*['%.9g'%x for x in xs])
    fmt(f,m0*1e12,m0/phi*1e12,m0*phi*1e12,L,H)
    print('scalar strengths, axial L,H abs, mixed abs, R Hz per m/s^2')
    fmt(w/3,(1-w)/3,g*sqrt(1-w),g*sqrt(w),gs*g*r,R)
    print('matched gL masses meV: equal-quark, physical susceptibility same axial coefficient, KSVZ proton only')
    fmt(m0*1e12/2*sqrt(1-w),.0755**2/f*1e12*sqrt(1-w),.0755**2/f*1e12*sqrt(1-w)*ga/(2*.47))
    print('z um, acceleration m/s2, signed Hz, equivalent T, same-sign Hz, normalized ratio')
    for z in [0,25,50,75,100,125,150]:
        check(z)
        a,y,t=result(z)
        fmt(z,a,y,y/gamma,t,y/(a*R))
    # Check the mixed formula independently with a monopole-dipole pair integration.
    # Integrate transverse plane, two surfaces, average receiver depth, adjacent spin.
    eV=1.602176634e-19
    n=rho*c*c/(mn*1e9*eV)
    y2=(gs*g*r*spin*n*(hc*1e-6)**2/(2*mn)*1e9*eV/h*
        (slab(L,25)-slab(H,25))*1e-6)
    print('direct Hz and discrepancy using rounded reduced Planck mass')
    fmt(y2,y2/result(25)[1]-1)
    assert abs(y2/result(25)[1]-1)<.001
    print('N terms, gap offset, scalar fraction, mixed fraction, ratio')
    scale=base*L0**2/D
    for z in [0,5,25,50]:
        for n in (2,4,8,12,24):
            a,y=[sum((i+1)*result(z+i*D)[j] for i in range(n)) for j in [0,1]]
            fmt(n,z,a/scale,y/(scale*R),y/(a*R))
            if z==0 and n==24: assert abs(y/(a*R)-1)<1e-10
    print('common infinite area equivalent m/s2, Hz');fmt(scale,R*scale)
    print('slab forecasts magnitude Hz, single-pole predicted, residual fraction of actual')
    ys=[abs(result(z)[1]) for z in [25,50,75,100]]
    for i,y in enumerate(ys):
        forecast=ys[0]*(ys[1]/ys[0])**i
        fmt(y,forecast,forecast/y-1 if i>1 else 0.)
    zsum=NormalDist().inv_cdf(.995)+NormalDist().inv_cdf(.99)
    print('99% power targets, zero bias: abs SE T at first, log contrast, equal log SD, equivalent gap rms um')
    def shape(y):
        return 2*log(y[1])-log(y[0])-log(y[2])
    curv=shape(ys);sd=curv/(sqrt(6)*zsum)
    fmt(ys[0]/gamma/zsum,curv,sd,L*sd)
    # Conservative exact rectangle against all single and positive mixtures, independent equal absolute SE.
    q=NormalDist().inv_cdf(1-.01/6)
    margin=(ys[1]**2-ys[0]*ys[2])/(2*ys[1]+ys[0]+ys[2])
    print('rectangle: 99% simultaneous q, limiting offset Hz, sufficient equal per-gap SE T for >=99% power')
    fmt(q,margin,margin/(2*q*gamma))
    ds=[a-bb for a,bb in zip(ys,ys[1:])]
    print('offset removed difference log contrast, sufficient original point SE T')
    m=(ds[1]**2-ds[0]*ds[2])/(2*ds[1]+ds[0]+ds[2])
    fmt(shape(ds),m/(4*NormalDist().inv_cdf(1-.01/8)*gamma))
    print('exploratory rotating density modulation k=2pi/mm, 50% cosine amplitude, z um, B amplitude T, ideal noise target T sqrt(s) at 1e6 s')
    for z in [25,75,100,150]:
        B=abs(result(z,k=2*pi/1000)[1])*.5/gamma
        fmt(z,B,B*1000/zsum)
    print('Lee single-pole screening: range, strength, best, sigma, absolute95, positive95, strength/abs')
    with open('lee.csv') as fh: data=[list(map(float,row)) for row in list(csv.reader(fh))[1:]]
    def interp(l,j):
        for aa,bb in zip(data,data[1:]):
            if aa[0]<=l<=bb[0]:
                return aa[j]*(bb[j]/aa[j])**(log(l/aa[0])/log(bb[0]/aa[0]))
        raise ValueError(l)
    norm=[];cross=0
    for l,al in [(L,w/3),(H,(1-w)/3)]:
        mean,sig,pos,ab=[interp(l,j) for j in range(1,5)]
        fmt(l,al,mean,sig,ab,pos,al/ab)
        norm.append(al/sig);cross+=al*mean/sig**2
    print('delta chi square vs null min/max template correlation')
    fmt((norm[0]-norm[1])**2-2*cross,sum(norm)**2-2*cross)
    print('exploratory delta: QCD equal, physical same axial, and Lee light template boundaries')
    for ref in [.5,.0755**2/(P*F)]:
        x=brentq(lambda x:x-ref**2*coeff(x),0,.5)
        fmt(x,anchor(x),L0/sqrt(x),(1-coeff(x))/3)
    x=brentq(lambda x:interp(L0/sqrt(x),4)-(1-coeff(x))/3,.06,.30)
    fmt(x,anchor(x),L0/sqrt(x),(1-coeff(x))/3)
    print('HB, red giant illustrative unit photon and electron coeff')
    fmt(1/137.036/(2*pi*f),.000511/f,1.3e-13*f/.000511)
if __name__=='__main__':output()

if __name__=='__main__':
    Z=NormalDist()
    z=Z.inv_cdf(.995)
    def detect(x):return Z.cdf(x-z)+Z.cdf(-x-z)
    print("late prospective 1% two-sided absolute rule: null, uniform 25 um and modulated 25/75/100/150 um at 1e-20 T SE")
    print(*["%.9g"%detect(s) for s in [0,abs(result(25)[1])/gamma/1e-20]+[
        abs(result(t,k=2*pi/1000)[1])*.5/gamma/1e-20 for t in (25,75,100,150)]])
    print("late hypothetical linear Lee matched test power range for arbitrary correlation")
    ratios=[(w/3)/.318771502,((1-w)/3)/42.543742]
    print(*["%.9g"%detect(s) for s in (ratios[0]-ratios[1],sum(ratios))])
