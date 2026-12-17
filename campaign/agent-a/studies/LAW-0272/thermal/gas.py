"""Matched thermal ideal gas. Decimal launch inputs; GeV units throughout."""
from flint import arb as A,ctx
import numpy as np
import warnings
warnings.filterwarnings('error')
from math import pi,log1p,exp,hypot,asinh,sinh,cosh,expm1
from scipy.integrate import quad
from scipy.special import kv
from scipy.optimize import brentq
ctx.prec=155
def row(name,*args):print(name,*(x.str(10) if isinstance(x,A) else x for x in args))
G=A('1555848.307');M=A('2.435e18');f2=M*A('.938272');g=A('106.75')
N=A('9059.320649');m=A(1100);y=A('.02549897756');v=A(246)
light=[(m,8,8),(N,2,2)]
hybrid=[(A(100000),36,12),(A(30000),48,0),(m,8,8)]
allbath=[(A(100000),36,36),(A(30000),48,48),*light]
Tmax=G*(15/(A.pi()**2*g))**A('.25')
row('Tmax',Tmax)
# Dimensionless energies are divided by G^4. The slope at z=0 is C*T².
def slope(rows):return sum(a*a*(nf+2*nb) for a,nf,nb in rows)/48
C=slope(allbath)
D=C*Tmax**2/G**4
row('max_Fshift_over_G4 min_Tfor_equal_endpoints',D,G*G/C.sqrt())
assert D<A('.003')
# x_i=m_i*sqrt(z)/T. For each gas degree the deficit relative to x=0
# in the energy-variable integral is <= x - x log(1-exp(-x)).
for name,spec in [('LN',light),('hybrid',hybrid),('all',allbath)]:
    c=slope(spec)
    zmax=c*Tmax**2/(4*G**4)
    x=spec[0][0]
    for a,_,_ in spec[1:]:
        if a>x:x=a
    # At z=1.01z0. Dominates x for every smaller z and T>0.
    xmax=x*(c*A('1.01')/4).sqrt()/G**2
    low=1-xmax*(1-(1-(-xmax).exp()).log())*12/A.pi()**2
    # For any x<=xmax the missing integral is bounded by the same expression,
    # by monotone decrease of the original integral.
    row(name+' C xmax min_slope_ratio',c,xmax,low)
    assert low>A('.95')
    assert A('1.01')*(1-(A('1.01')*zmax)**2)>1
    for T in (A(537000),A(6000)):
        z0=c*T**2/(4*G**4)
        mass2=2*c*T**2/f2
        # Hypothetical constant force, sourced by the cold matching of LAW-0266.
        shift=4*A('2992.89111')/(A(6).sqrt()*M*mass2)
        row(name+' T origin_mass barrier_r_over_f_lower upper shift_GeV',T,mass2.sqrt(),(A('.95')*z0).sqrt(),(A('1.01')*z0).sqrt(),shift)
# Exact response at z=t=0 of the fully occupied L,N pair sector.
gap=(((N-m)**2+2*y*y*v*v).sqrt()-(N-m))/2
for T in (A(537000),A(6000)):
    h=y*y*T*T/4
    assert (2*v*v*h/T**2-gap*(N-m+gap)).contains(0)
    row('T neutral_gap extra_Higgs_mass2 paired fermions_only',T,gap,h,h/3)
# Numerical finite-mass checks. Pressure / T^4 and dF/dm² divided by T².
def thermo(x,b,need_pressure):
    s=1 if b else -1
    def integrand(u):
        E=hypot(u,x)
        return -s*u*u*log1p(-s*exp(-E))
    P=quad(integrand,0,80,epsabs=3e-13,epsrel=3e-13)[0]/(2*pi*pi) if need_pressure else None
    J=quad(lambda h:(x*sinh(h))**2/(expm1(x*cosh(h))+(1-s)),0,asinh(80/x),
           epsabs=3e-13,epsrel=3e-13)[0]/(4*pi*pi)
    return P,J
def sums(t,z,spec,check):
    p=0;d=0;test=0
    for a,nf,nb in spec:
        mass=float(a)
        x=mass*z**.5/t
        for n,b in ((nf,False),(nb,True)):
            if n==0:continue
            P,J=thermo(x,b,check)
            if check:p+=n*((1 if b else .875)*pi*pi/90-P)
            d+=n*mass**2*J
            if check:
                j=np.arange(1,1+int(75/x))
                alt=1 if b else 1-2*(j%2==0)
                test+=n*((1 if b else .875)*pi*pi/90-np.sum(alt*kv(2,j*x)/(j*j))*x*x/(2*pi*pi))
    return p*(t/float(G))**4,d*t*t/float(G)**4,test*(t/float(G))**4
print('numerical tag T deltaF/G4 dFdz_at_1/G4 barrier_r/f Bessel_test')
for t in (537000,6000):
    for name,rows in [('LN',light),('hybrid',hybrid),('all',allbath)]:
        p,d,check=sums(t,1,rows,True)
        assert 0<p<float(slope(rows))*t*t/float(G)**4
        assert abs(check/p-1)<1e-6
        z0=float(slope(rows))*t*t/(4*float(G)**4)
        def eq(v):
            z=v*z0
            return sums(t,z,rows,False)[1]/(4*z0)-v*(1-z*z)
        zt=z0*brentq(eq,.95,1.01)
        row(name,t,'%.8g'%p,'%.8g'%d,'%.8g'%(zt**.5),'pass')
# Test occupation counterexample without calling a thermal source.
for k in [A('.25'),A(1)]:
    r=A('.5')*((1+1/k**2).sqrt()-1)
    row('fixed_occupations p_over_m work_G4',k,r)
    assert (r>1 if k<1 else r<1)
# Review extension, frozen separately.
B=y*y*(m*m+N*N+m*N)/(8*A.pi()**2)
mu2=A(125)**2/2
cT=A('.4')
peak=B/A(1).exp()
trough=-B*A(2).sqrt()*A(2).log()/2
row("B peak trough mu2",B,peak,trough,mu2)
assert peak<mu2
trial=((mu2-peak/2)/cT).sqrt()
def bound(T):return y*y*T*T*N/(4*(N-m))
row('trial_T matched_thermal_abs_bound',trial,bound(trial))
assert bound(trial)<peak/2
def corr(z,temp,paired):
    if z==0:return float(y)**2*temp**2/(4 if paired else 12)
    def D(mass):
        return sum(2*thermo(mass*z**.5/temp,b,False)[1] for b in ([0,1] if paired else [0]))
    a,b=float(m),float(N)
    return 4*float(y)**2*temp*temp*(b*D(b)-a*D(a))/(b-a)
print('z  paired_Tshift fermion_Tshift net_paired net_fermion')
for z in [0,exp(-1),.5,1,2**.5]:
    p,h=(corr(z,float(trial),paired) for paired in [True,False])
    cold=-float(B)*z*np.log(z) if z else 0.
    row(*['%.7g'%j for j in (z,p,h,p-float(peak)/2,h+cold-float(peak)/2)])
    assert p<float(peak)/2
    assert (h+cold>float(peak)/2)==(0<z<1)
