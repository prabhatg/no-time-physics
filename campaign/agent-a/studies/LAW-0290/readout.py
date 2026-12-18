from flint import arb as A,ctx
ctx.prec=180
def out(*args):print(*(x.str(11) if isinstance(x,A) else x for x in args))
M=512*A.pi()/3465
P=-M/100*(A(1)/2)
Q=-M/100*(A(1)/6+A(1)/2)
out('potentials and first-order P-Q, lapse ansatz ratio minus 1',P,Q,P-Q,(1+P)/(1+Q)-1)
out('Earth 1m illustrative',A('9.81')/299792458**2)
N=100
energies=[A(10)+A(990)*i/(N-1) for i in range(N)]
mean=sum(x*x for x in energies)/N
for S in [A(1),A(1)/2,A(1)/3]:
    out('S, LHAASO 6e-8 Planck and DisCan 1e13 conversions',S,*(x*(S/12).sqrt() for x in (A('1.22e19')*A('6e-8'),A('1e13'))))
    a=S/8
    T=A('1e17')
    sigma=A('0.1')
    fisher=(T*a/sigma)**2*sum((x*x-mean)**2 for x in energies)
    out('Fisher, std theta, 1sigma scale, Planck endpoint delay',fisher,1/fisher.sqrt(),fisher.sqrt().sqrt(),T*a*(1000**2-10**2)/A('1.22e19')**2)
    out('GW minus photon fractional speed at 100 keV and Planck lattice',a*(A('1e-4')/A('1.22e19'))**2)
    for p,m in [(A('2.3e6'),A('0.000511')),(A('1e11'),A('0.938')),(A('1e11'),A(52))]:
        out('p m soft-delta maximum and photon-only scale',p,m,m*m/(2*p*p),p*p/m*(4*S/(27*12)).sqrt())
