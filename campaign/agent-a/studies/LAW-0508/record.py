"""Physical neutron and photoionization comparisons. Natural units eV, c=1."""
from math import pi,sqrt,exp,atan,asinh,log,hypot,erfc
from statistics import NormalDist
from scipy.integrate import quad
from scipy.optimize import brentq
import numpy as np
from scipy.special import roots_legendre
from scipy.stats import norm
me=510998.95
mp=938272088.
mrb=86.90918*931.4941e6
Q=782330.
alpha=1/137.035999206
mu=lambda M:me*M/(me+M)
p0=2*mu(mp)*alpha
r0=2*mu(mrb)*alpha
lam=1.27641
t,st=877.8,.3
tp,sp=888.1,2.
te,se=877.2,hypot(4,1.7)
crit=NormalDist().inv_cdf(1-.025/24)
z90=crit+NormalDist().inv_cdf(.9)
# integral of (1+u^2)^(-4) between 0 and x
def G(x):
    y=np.arctan(x)
    for n in range(2,5):y=((2*n-3)*y+x/(1+x*x)**(n-1))/(2*n-2)
    return y
def sample(n,g=lam,coul=True):
    # x=sqrt(T/Q). Split where electron and neutrino momenta coincide.
    z,w=roots_legendre(n)
    c=sqrt(Q/(2*(Q+me)))
    x=np.r_[c*(z+1)/2,c+(1-c)*(z+1)/2]
    y=np.r_[c*w,(1-c)*w]/2*2*x
    T=Q*x*x
    E=T+me
    p=np.sqrt(T*(T+2*me))
    q=Q-T
    beta=p/E
    a=(1-g**2)/(1+3*g**2)
    zeta=2*pi*alpha/beta
    F=zeta/(-np.expm1(-zeta)) if coul else 1.
    y*=p*E*q*q*F
    y/=y.sum()
    # substitute recoil magnitude k for electron-neutrino cosine
    l=abs(p-q)
    h=p+q
    k=(l[:,None]+h[:,None])/2+(h-l)[:,None]*z/2
    u=(k*k-(p*p+q*q)[:,None])/(2*p*q)[:,None]
    weight=(y*(h-l)/(4*p*q))[:,None]*w*k*(1+a*beta[:,None]*u)
    assert abs(weight.sum()-1)<1e-10
    return k,weight
def expected(k,w,scale,ax=1):
    x=k/scale*ax
    return (w*G(x)/x).sum()
def report():
    for n in [48,96,192,320]:
        k,w=sample(n)
        f=expected(k,w,p0)
        inv=(w/k).sum()
        print('nodes',n,'loss %.11g inverse %.11g tp %.10f'%(f,inv,t/(1-f)))
        if n==192:last=f
    assert abs(last-f)*1000<.001
    print('p0 %.9g r0 %.9g asymptotic loss upper %.10g'%(p0,r0,5*pi/32*p0*inv))
    # independent axis integral on selected recoil magnitudes
    for x in [.00001,.01,.3,1,10,150,300]:
        assert abs(G(x)/x-quad(lambda y:(1+(x*y)**2)**(-4),0,1,epsabs=1e-14)[0])<1e-12
    for g,c in [(1.27585,True),(1.27697,True),(lam,False)]:
        f1=expected(*sample(128,g,c),p0)
        print('lambda %.6g coulomb %d loss %.9g lifetime %.8f'%(g,c,f1,t/(1-f1)))
    for a,b in [(0.,1.),(0.,.9),(.1,1.),(.5,1.)]:
        z=k/p0
        y=np.sum(w*(G(b*z)-G(a*z))/((b-a)*z))
        print('absCos %.2f %.2f loss %.9g tp %.8f'%(a,b,y,t/(1-y)))
    for energy in [1.,10.,100.,400.,750.]:
        z=sqrt(2*energy*mp)/p0
        print('energy %.3g lost %.8g'%(energy,G(z)/z))
    observed=1-t/tp
    obsse=hypot(st/tp,t*sp/tp**2)
    print('required %.10g se %.10g'%(observed,obsse))
    for label,T,err,r in [('ordinary',tp,sp,0.),('initial',tp,sp,f),('electron',te,se,0.)]:
        z=(T-t/(1-r))/hypot(err,st/(1-r))
        print(label,'z %.9g p12 %.9g logL_rel %.9g'%(z,min(1,12*erfc(abs(z)/sqrt(2))),-.5*z*z))
    # Threshold-independent absolute time calibration check.
    print('critical %.9g target_s %.9g'%(crit,(t/(1-f)-t)/z90))
    hc=1239.841984
    ion=4.177128
    prob=45099/(196547-147845)
    lower=.926-.010*crit
    print('Rb corrected %.9g raw %.9g lower %.9g'%(prob,45099/196547,lower))
    for label,energy in [('780+473',hc*(1/780+1/473)),('778x3',3*hc/778.1066),('ceiling5',5.)]:
        e=energy-ion
        pmax=sqrt(e*(2*me+e))+energy
        visible=1-(1+(pmax/r0)**2)**(-4)
        print(label,'E %.9g pmax %.9g maxVisible %.9g'%(energy,pmax,visible))
    fixedmax=200.
    upper=lambda p:1-(1+(p/r0)**2)**(-4)
    print('cap %.8g max loss compatible p0 %.7g'%(upper(fixedmax),fixedmax/sqrt((1-lower)**(-.25)-1)))
    print('min impulse eV %.9g equiv energy eV %.9g'%(r0*sqrt((1-lower)**(-.25)-1),r0**2*((1-lower)**(-.25)-1)/(2*mrb)))
    for v,p in [(lower,200.),(.22,200.),(.89,300.),(.4,800.)]:
        fmax=pi*p*inv/sqrt(2*v)*mu(mp)/mu(mrb)
        print('logconcave p %.6g v %.9g fmax %.10g tmax %.9g z %.8g'%(p,v,fmax,t/(1-fmax),(observed-fmax)/obsse))
    print('p_required %.9g'%(observed*sqrt(2*lower)/pi/inv*mu(mrb)/mu(mp)))
    # Counterexample to monotonicity alone: narrow + broad centered Gaussian pointer.
    # phase argument p/s, s inverse spatial width. Mixture is in coordinate density.
    def loss(s):
        x=k/s
        from scipy.special import erf
        return sqrt(pi)/2*erf(x)/x
    s1=2.5
    s2=5e6
    sc=sqrt(2/(s1**-2+s2**-2))
    A,B,C=[(w*loss(s)).sum() for s in (s1,s2,sc)]
    def ff(d):return A*(1-d)**2+B*d*d+2*d*(1-d)*C
    d=brentq(lambda d:ff(d)-observed,0,1)
    ratio=mu(mp)/mu(mrb)
    def mark(p):return 1-((1-d)*exp(-.5*(p*ratio/s1)**2)+d*exp(-.5*(p*ratio/s2)**2))**2
    print('mixture calibrated weight %.9g loss %.9g visibility_at_180 %.9g'%(d,ff(d),mark(180.)))
    print("mixture isotropic_180 %.9g"%(quad(mark,0,180)[0]/180))
    # Original Coulomb response under forward electric extraction
    for energy in [1.e-4,.01,1.,.71*3800]:
        q=sqrt(energy*(2*mrb+energy))
        print('Rb gain_eV %.6g q %.10g ceiling %.9g'%(energy,q,upper(q)))
if __name__=='__main__':report()
