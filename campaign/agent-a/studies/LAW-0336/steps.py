from flint import arb as A,ctx
from scipy.integrate import quad
import numpy as np
ctx.prec=192
def dec(z):return '%.9g'%float(z)
one=A(1)
def estimate(m,l,tau):
    B=5*A.pi()/16*(tau/l)**4
    low=(A(5)/3).gamma()/(B**(one*2/3))
    delta=A('1e-5') if tau>100000*l else one
    C=B*delta/(1+delta**2).sqrt()
    # ∫_{delta}^∞ 2 y exp(−C y²) dy; use exp(−s) ≤ 2/s² for huge s.
    t=C*delta**2
    tail=(2/t**2 if t>100 else (-t).exp())/C
    high=low*(1+delta**2)**(one/3)+tail
    scale=m*m/(6*tau*62/75)
    ka=low*scale;kb=high*scale
    if tau>100000*l:assert kb<ka*(1+A('1e-9'))
    else:assert low>A('.8')
    return ka,kb
def direct(u):
    from math import sinh,exp,pi,asinh,sqrt
    B=5*pi*u**4/16
    def f(r):
        y=r*B**(-1/3)
        H=1-3*y*y/10+9*y**4/56 if y<.0001 else 1.5*(y*sqrt(1+y*y)-asinh(y))/y**3
        return 2*r*exp(-r**3*H)
    return quad(f,0,20,epsabs=1e-12)[0]*B**(-2/3)
print('one cell exact numerical second moment',direct(1))
for ell in [A('11.545'),A('18.419')]:
    ratio=1/ell.sqrt()
    l=ratio/A('1.22089e19')
    print('G, ell/lP, ell GeV^-1',dec(ell),ratio.str(14),l.str(14))
    print('volume yardstick / observed',dec(ell/A('1.616e-35')**2/A('1.1e-52')))
    for name,m0 in [('nu','5e-11'),('electron','.000510999'),('proton','.938272'),('iron','52.164'),('dark','100'),('Na','21.424'),('cluster','160217')]:
        m=A(m0)
        cell=estimate(m,l,l)
        a,b=estimate(m,l,1/m)
        k10=estimate(m,l,10/m)[0]
        assert abs(float(a)/(direct(1/float(l*m))*float(m)**3/(6*62/75))-1)<1e-10
        print(name,'cell bracket',dec(cell[0]),dec(cell[1]),'Compton',a.str(12),'10x',dec(k10))
        if name in ['proton','nu']:
            lim=A('1e-44' if name=='proton' else '1e-61')
            print('required suppression',dec(cell[0]/lim),'Compton margin',dec(lim/b))
        if name=='proton':
            kp=a
            print('UHE fractional rms 1e11 GeV 100 Mpc',dec((2*a*A('1.029e16')/(A('6.58212e-25')*m*A('1e11'))).sqrt()))
        if name=='Na':kna=a
        if name=='dark':print('halo rms c in 10 Gyr',dec((6*a*A('3.156e17')/(m*m*A('6.58212e-25'))).sqrt()))
        if name=='cluster':
            for speed in (120,170):
                T=A('.983')/speed/A('6.58212e-25')
                dist=2*A.pi()*T/(m*(A('133e-9')/A('1.97327e-16')))
                price=2*T*dist**2/3
                print('speed peak nm k limit at V=.06',speed,dec(dist*A('1.97327e-7')),dec(-A('.06').log()/price))
                print('exponents whole, ten, Na, nucleons',*[dec(price*k) for k in (a,k10,kna*7478,kp*172000)])
                print('minimum tau*m',dec((a*price/(-A('.06').log()))**(A(3)/11)))
    # Intervals are conditional on the quoted rounded input endpoints.
for lo,hi in [('7.512','24.927'),('13.075','31.152')]:
    print('ell/lP interval',dec(1/A(hi).sqrt()),dec(1/A(lo).sqrt()))
