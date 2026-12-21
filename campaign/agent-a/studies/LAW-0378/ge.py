"""Conditional white-noise radiation. Outward numerical evaluation of fixed decimal inputs."""
from flint import arb as R, ctx
ctx.prec=224
def out(*xs):
    print(*(x.str(13) if isinstance(x,R) else x for x in xs))
pi=R.pi()
hbar=R("6.62607015e-34")/(2*pi)
e=R("1.602176634e-19")
c=299792458
alpha=R(1)/R("137.035999177")
m=R("1.67262192595e-27")
G=R("6.67430e-11")
rc=R("1e-7")
lam=R("1e-16")
r0=R("1e-10")
Z=32
A=76
N=R("6.02214076e23")/R(".0757")  # representative enriched Ge molar mass kg/mol
B=Z**2+30
rate=R(".0368")
cap=R(".494")
C=86400*N*alpha*(hbar/(m*c))**2/pi
out('Ge reconstructed coefficient at nominal CSL limit, reported',C*cap*B,rate)
assert abs(C*cap*B/rate-1)<R('.01')
def heat(ratio):return 3*(hbar/m)**2*ratio/4
def dpheat(r):return G*hbar/(4*pi.sqrt()*r**3)
for name,b in [('MP coherent',B),('electrons',30),('free protons',Z),('rigid 76Ge',R(Z**2)/A)]:
    limit=cap*B/b
    out(name,'factor, ratio cap, rate cap/s, systematic rate shift, nominal / cap',b,limit,limit*rc**2,R('.015')*B/b*rc**2,lam/(limit*rc**2))
    out(name,'nominal dN/d(log E) per kg d, 19-100 keV per kg d',C*lam/rc**2*b,C*lam/rc**2*b*(R(100)/19).log())
out('baseline heat W/kg CSL, DP',heat(lam/rc**2),dpheat(r0))
dpGe=R('2.54e-10')/(8*pi).root(3)
out('Ge equivalent DP lower m, systematic shift, nominal/cap in rate',dpGe,dpGe*3/254,(dpGe/r0)**3)
out('DP nuclear coefficient check Diósi limit, original convention limit',C*Z**2*dpheat(dpGe)/heat(1),C*Z**2*(8*pi)*dpheat(R('2.54e-10'))/heat(1))
assert abs(C*Z**2*dpheat(dpGe)/heat(1)/rate-1)<R('.03')
for CL,x,y in [(90,'3e-3','4.9e-10'),(95,'3.7e-3','4.5e-10')]:
    capXe=R(x)
    cutXe=R(y)
    out('Xe CL, CSL lambda max, benchmark/cap, heat ceiling W/kg',CL,capXe*rc**2,lam/rc**2/capXe,heat(capXe))
    out('Xe DP cutoff m, inverse cube comparison, heat ceiling W/kg',cutXe,(cutXe/r0)**3,dpheat(cutXe))
assert dpGe<r0<cutXe and capXe<lam/rc**2<cap
for Ekev in [1,19,100,140]:
    k=Ekev*1000*e/(hbar*c)
    out('keV, inverse k m, k times 5fm, k times .1nm, omega/s, exponential pulse intensity 1fs',
        Ekev,1/k,k*R('5e-15'),k*R('1e-10'),c*k,1/(1+(c*k*R('1e-15'))**2))
out('single-nucleon kick per-axis rms eV/c and mean kinetic increase eV',hbar*c/(2*rc**2).sqrt()/e,3*hbar**2/(4*m*rc**2*e))
out('19-100 keV white soft radiation / kinetic injection per free proton',4*alpha*81000*e/(3*pi*m*c**2))
