"""Conditional tests, fixed input summaries and no fitted particle reassignment."""
from math import sqrt,pi,hypot,log
from scipy.constants import hbar,h,c,m_e,m_p,alpha,e
from scipy.integrate import quad
from scipy.special import eval_genlaguerre,factorial
def show(tag,*numbers):
    print(tag,*(f'{z:.10g}' for z in numbers))
def point(tag,p,y,s,r):
    z=(p-y)/s
    show(tag+' prediction measured SD pull lnBF_vs_reference',p,y,s,z,.5*((r-y)/s)**2-.5*z*z)
def flexible(tag,p,y,s,lo,hi):
    # Integrate alternative in standard errors. Omitted tails beyond 12 sigma.
    prior=lambda x:1/(x*log(hi/lo)) if lo>0 else 1/hi
    from math import exp
    I=quad(lambda z:exp(-z*z/2)*prior(y+z*s),-12,12,epsabs=1e-16)[0]
    show(tag+' lnBF_vs_flexible',-.5*((p-y)/s)**2-log(s*I))
def radial(n,l,x):
    # Radial hydrogen eigenfunction in units of reduced-mass Bohr radius
    u=2*x/n
    from math import exp
    return (2/n)**1.5*sqrt(factorial(n-l-1)/(2*n*factorial(n+l)))*exp(-u/2)*u**l*eval_genlaguerre(n-l-1,2*l+1,u)
def ratio(n,q=1):
    S=n*n+q*q
    # regular half-line radial ordering, lowest n_radial=0
    return sqrt((S+2+sqrt(1+S*S))/(4+sqrt(5)))
if __name__=='__main__':
    m=m_e*c*c/e
    r=hbar/(m_e*c)
    show('electron eV, sqrt tension eV, loop radius fm',m,m/sqrt(8*pi),2*r*1e15)
    for q,n in [(0,1),(1,0),(1,1),(1,2),(1,3),(2,2)]:
        S=q*q+n*n
        show('Q N M/me R/fm a v J radial_M/me',q,n,sqrt(S/2),sqrt(2*S)*r*1e15,(n*n-q*q)/S,2*n*q/S,q*n,ratio(n,q))
    for name,n,y,s in [('muon',2,206.7682827,.0000046),('tau',3,3477.23,.23)]:
        point(name,sqrt((1+n*n)/2),y,s,y)
        flexible(name,sqrt((1+n*n)/2),y,s,1,10000)
        point(name+' most favorable stiffness limit',n,y,s,y)
        show(name+' local Fisher for winding fraction at .5',((n*n-1)/(2*s*sqrt((1+n*n)/2)))**2)
    point('electron moment',2.,1.00115965218059,.00000000000013,1.00115965218059)
    flexible('electron',2.,1.00115965218059,.00000000000013,0,3)
    rp=2*hbar/(m_p*c)*1e15
    point('opposite charge common scale size fm',2*r*1e15,.8406,.0015,.8406)
    point('opposite charge proton mass reset size fm',rp,.8406,.0015,.8406)
    flexible('proton common',2*r*1e15,.8406,.0015,.01,1000)
    flexible('proton mass reset',rp,.8406,.0015,.01,1000)
    point('Galileo anomaly',-2,.19e-5,2.48e-5,0)
    show('gravity fraction 95pct envelope for matched response',(.19+1.96*2.48)*1e-5/2)
    # neutron number weighted by nucleon mass, representative isotopes
    a,b=26/48,117/195
    point('Ti-Pt neutron proxy eta',2*(a-b)/(a+b),-1.5e-15,hypot(2.3,1.5)*1e-15,0)
    point('Rainville null',0,-1.4e-7,4.4e-7,0)
    # Exploratory: orientationally averaged rigid electron shell on a point proton.
    mr=m_e*m_p/(m_e+m_p)
    a0=hbar/(mr*c*alpha)
    b=2*r/a0
    unit=alpha**2*mr*c*c/h
    def shift(n,l):
        return unit*quad(lambda x:x*(1-x/b)*radial(n,l,x)**2,0,b,epsabs=1.e-25,epsrel=1e-11)[0]
    s2,s6=shift(2,0),shift(6,1)
    show('probe R/a, 2S, 6P, delta nu Hz, leading 2S Hz',b,s2,s6,s6-s2,unit*b*b/12)
    assert .97<s2/(unit*b*b/12)<1
    # Quantized radial gap symmetry
    for n in (1,2,3):
        f=lambda k:sqrt(n*n+1+4*k+2+sqrt(1+(n*n+1)**2))
        assert abs((f(1)-f(0))*(f(1)+f(0))-4)<1.e-12
    print('3 radial spectral products verified')
