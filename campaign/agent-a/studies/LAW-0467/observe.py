"""Crossed cold rates conditional on a reference population, no detector recast."""
from hot import *
from pathlib import Path
from scipy.stats import poisson
from numpy.polynomial.legendre import leggauss
mu=mn/2.4
me=sqrt(1.5)*mu
beta=.012
t=.5
v=t*Ts/sqrt(12)
q=1277.456
e=1.0888351003593169
w=1.05671535980573
Mball=q*e*v*v/mu
speed=1.e-3
yr=365.25*86400
cc=2.99792458e10
cm2=.38937937e-27
halo=.4
Nn=8/18*6.02214076e23*22.5e9
def beam(edge):return ((mp+edge)**2-md**2)/(2*md)
def phi2(s,a,b):
    return np.sqrt(np.maximum(0.,(s-(a+b)**2)*(s-(a-b)**2)))/(8*pi*s)
def response(E,n):
    # test kernel |M|^2 = |C_n|^2 (E_chi*/GeV) /GeV^2, GeV units
    x,z=leggauss(n)
    x=(1+x)/2
    z=z/2
    s=md**2+2*md*E
    W0=2*me+mu
    top=(sqrt(s)-mp)**2
    if top<=W0**2:return 0.
    def grid(l,h):return l+(h-l)*x,z*(h-l)/(2*pi)
    U,wU=grid(W0**2,top)
    tot=0.
    for U0,g0 in zip(U,wU):
        V,wV=grid(W0**2,U0)
        low=4*me**2
        high=(np.sqrt(V)-mu)**2
        Y=low+np.outer(high-low,x)
        I=((phi2(V[:,None],np.sqrt(Y),mu)*phi2(Y,me,me))@z)*(high-low)/(2*pi)
        tot+=g0*phi2(s,mp,sqrt(U0))*np.sum(wV*phi2(U0,np.sqrt(V),0.)*(U0-V)/(2*sqrt(U0))*I)
    return tot/(2*(s-md**2))*cm2/1.e-36
if __name__=='__main__':
    indata=Path('contact.log').read_text().splitlines()
    const=float(indata[-2].split()[3])
    assert 10<const<11
    out('Ts, Tc, mu, v, m0, Qphys, Mball GeV, half fm, W GeV',Ts,t*Ts,mu,v,me,q*v*v/mu**2,Mball,6.169499093*.19732698/mu,mn+2*w*mu)
    out('n density cm^-3, geometric flux per sr, Nn',halo/Mball,halo/Mball*speed*cc/(4*pi),Nn)
    # Retune only for inverse diagnostic, not a predicted cutoff.
    u=2*e*mu/mp
    tau=depth(5.36,u)
    fit=(scale(t)/tau)**.1
    out('finite u inferred depth and cutoff',u,tau,fit)
    for L in [fit,4000.,8000.]:
        C=beta/L**5
        sigv=C*C*v**4/mu**2*const*cm2
        rate=halo/Mball*sigv*cc*yr
        events=rate*Nn
        mean=sigv/speed*8/18*6.02214076e23*3000
        out('L Cn sigma cm2 per neutron yr per tank yr mean per 30m path',L,C,sigv/speed,rate,events,mean)
        if L==fit:
            out('proxy SNO fraction, tank years for one event',rate*9.e29,1/events)
            out('cutoff giving SNO proxy rate GeV (outside hot EFT)',L*(rate*9e29)**.1)
            out('ideal 1km3 ice events per year',events*.92*1e15/22.5e9)
    for name,edge in [('original stable max',mn*sqrt(1.5)),('original forward min',5.26*mp*12/37),
        ('odd fixed mass',mu*(1+sqrt(6))),('odd old max',mn*(1+sqrt(6))/2),
        ('odd reordered max',mn*(1+sqrt(6))/(2*b)),
        ('odd forward min',5.26*mp*12/37*(1+1/sqrt(6)))]:
        out(name,'edge beam',edge,beam(edge))
    for E in [.9,1.2,2.,2.5]:
        h=response(E,64)
        assert abs(h/response(E,36)-1)<.0001
        out('beam, max W, pb per unit reduced coupling squared, pb at inverse cutoff for unit nuclear response',
            E,sqrt(md**2+2*md*E)-mp,h,h*(beta/fit**5)**2)
    # Analytic power and illustrative bits for known means vs a simple alternative
    for bins,bg in [(1,.1),(10,1),(10,10)]:
        k=1
        while bins*poisson.sf(k-1,bg)>.01:k+=1
        S=brentq(lambda s:poisson.sf(k-1,s)-.99,0,1000)
        out('bins bmax threshold size bound required counts at bmin zero',bins,bg,k,bins*poisson.sf(k-1,bg),S)
    out('SK own template: 10mb flux90',2.3/(.136*pi*5000**2*4*pi*541.7*86400))
    out('SK ideal zero-background 99pct discovery events with 1-count rule',-log(.01))
    for t1 in [.25,.5,1.]:
        for R in [5.26,5.46]:
            z=depth(R,u)/(scale(t1)/1e30)
            out('finite branch t R L TeV SNO proxy',t1,R,z**(-.1),5.2273366723e-13*t1*t1*z)
