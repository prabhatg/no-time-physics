"""Arb enclosures of conditional conversions. No fitting of observational data."""
from flint import arb as A, ctx
ctx.prec=256
def show(title,*xs): print(title,*(x.str(11) for x in xs))
a=A(1)/2
M=A(4)/5*(1-a**5)/(1-a**4)
c0=(3/(A.pi()*(1-a**4)))**(A(1)/3)
C=c0**2*(A(5)/3).gamma()/(2*M)
D=c0**2*(A(7)/3).gamma()/(20*(A(5)/3).gamma())
show('mean duration fraction, C, D',M,C,D)
# Laboratory-derived Planck time. Sampled sensitivity at +/- one quoted standard uncertainty.
tp=A('5.391247e-44')
mpc_km=A(648000)*A(149597870700)*1000/A.pi()
def dimensionless(g): return A(g)/mpc_km*tp
def ratio(g,L): return (C*A(L)**(A(8)/3)/g)**(A(3)/11)
def clamped(g,F): return (g*A(F)**(A(11)/3)/C)**(A(3)/8)
def rate(F,L):
    y=(A(L)/F)**(A(8)/3)
    leading=C*y/F
    return leading*(1-D*y),leading
for case,val in [('study scale','1e-3'),('baseline best','1.57e-5'),('DES best','1.44e-4')]:
    g=dimensionless(val)
    F=ratio(g,1)
    other=(6/g)**(A(1)/5)
    show(case+' rate/s, rate*tP, F3, F1extrap, L at F=1e13',g/tp,g,F,other,clamped(g,'1e13'))
    low,high=rate(F,1)
    assert high.overlaps(g) and low<g and low>g*(1-A('1e-40'))
    assert rate(F*(1-A('1e-39')),1)[0]>g
    assert rate(F*(1+A('1e-39')),1)[1]<g
    for L in ['0.01','1','1e8']:
        f=ratio(g,L)
        assert rate(f,L)[1].overlaps(g)
        if case=='DES best':
            show('DES L='+L+' same leading rate F, scale ratio, fractional correction bound',f,f/A(L),D*(A(L)/f)**(A(8)/3))
g=dimensionless('1.44e-4')
show('DES F3 sensitivity high-tP then low-tP',*(ratio(g*(1+i*A('6.0e-49')/tp),1) for i in [1,-1]))
show('DES L at extrapolated F1, F3 in seconds',clamped(g,(6/g)**(A(1)/5)),tp*ratio(g,1))
# Independent integration of the exact hyperbolic one-step law at moderate density.
from math import sinh,pi,exp,gamma
from scipy.integrate import quad
for R in [3,10,30,100]:
    lam=pi/4*(1-.5**4)*R**4
    # E[cosh(chi)-1] = integral of sinh(x) times the survival function.
    # Rescale x to resolve a very small angle.
    t=(3/(4*lam))**(1/3)
    v=quad(lambda z:t*sinh(t*z)*exp(-lam*(sinh(2*t*z)-2*t*z)),0,8,epsabs=1e-15)[0]
    main=t*t*gamma(5/3)/2
    corr=t**4*gamma(7/3)/40
    assert main-corr<v<main
    print('numerical R, loss relative to leading, upper bound',R,'%.6g %.6g'%(1-v/main,corr/main))
# A hidden one-step contrast, and transfer to integrated nonrelativistic drift.
ratio4=(A(7)/3).gamma()/(A(5)/3).gamma()**2
show('3D radial quartic ratio, Brownian limit, component excess',ratio4,A(5)/3,A(9)/5*ratio4-3)
time=A(31557600)
v=A(299792458)*(2*g/tp*time).sqrt()
show('1 Julian year cold free speed rms (m/s), position rms (m)',v,v*time/A(3).sqrt())
# Additional exploratory test of white, uncorrelated centre-of-mass transfer.
c=A(299792458)
cap=3*A('1.84e-15')**2/(8*c**2)
show('Pathfinder prediction in SI, cap /s, relative cap, required Neff, leading L for F fixed',
     (8*c*c*g/tp/3).sqrt(),cap,cap*tp/g,g/(tp*cap),clamped(cap*tp,ratio(g,1)))
