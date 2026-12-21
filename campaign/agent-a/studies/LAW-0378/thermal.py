"""LAW-0377's bench potential and quadrature, plus robust noise and clock bounds."""
from flint import arb as B, acb as C, ctx
ctx.prec = 192
def show(label,*args):
    print(label,*(v.str(13) if isinstance(v,B) else v for v in args))
T=B(298)
L=B(65)
force=B('13.80649')*T/L
h=B(7)/5
left=-B(550)/L
# Same potential and passive tilt kernel as LAW-0377 bench.py
def pot(d):
    r=1050+L*d
    return 3*(B.pi()*r/400+B('2.8')).cos()/(r/500-B('0.8'))
def integral(s,p):
    assert abs(s)<B('2.9')
    def f(d,_):
        return d**p*(-d*d/4-pot(d)).exp()*(s*d/2).exp()
    v=C.integral(f,left,30,rel_tol=B('1e-29'),abs_tol=B('1e-29'))
    assert v.imag.contains(0)
    ans=v.real+B(0,'1e-71')
    assert ans.rad()<B('1e-17')
    return ans
def mean(f,g):
    s=g-f
    m=integral(s,1)/integral(s,0)
    if g.is_zero():
        assert abs(m+f)<3 and abs(left-m)<12 and left+f<0
    return (f+g+m)/2
zero=B(0)
y0=mean(zero,zero)
for a in [h,-h]:
    ref=force*(mean(a,zero)-y0)
    alt=force*(mean(a*4/5,-a*2/5)-y0)
    show("drive, passive, active fN",force*a,ref,alt)
    assert a*ref>0 and a*alt<0
pi=B.pi()
assert 500*pi/400+B('2.8')>2*pi and 600*pi/400+B('2.8')<5*pi/2
assert 3*65*(5*pi/400+B(25)/500)<18
factor=(pi.sqrt()+(2*pi.sqrt()+6)/2+36*(2+3*pi.sqrt())+12)/2
assert factor<200
assert 1050-L*h>600
stein=200*B(15).exp()
kb=B('1.380649e-23')
planck=B('6.62607015e-34')
hb=planck/(2*pi)
G=B('6.67430e-11')
u=B('1.66053906892e-27')
r=B('250e-9')
drag=6*pi*B('.001')*r
thermal=2*drag*kb*T
m=4*pi*r**3*1050/3
n=m/u
rc=B('1e-7')
R=B('1e-10')
lam=B('1e-16')
show('mass kg, nucleon proxy, thermal variance rate SI, Stein sup',m,n,thermal,stein)
def bead(name,S,correlated):
    eps=S/thermal*(2 if correlated else 1)
    f=2*force*stein*eps
    show(name+' per bead per axis S upper SI, relative noise cap, response error fN, multiplier to 1 fN',S,eps,f,1/f)
    assert f<B('.1')
bead("CSL",n*n*lam*hb**2/(2*rc**2),True)
bead("DP",G*hb*m*m/(6*pi.sqrt()*R**3),True)
bead("independent",n*lam*hb**2/(2*rc**2),False)
# Bragg contrast. Instantaneous pulses at 0, T, 2T, rubidium mass = 87 u.
t=B('.060')
N=B(87)
atom=N*u
v=B('0.0118')
def glen(r):
    a=v*t/(2*r)
    return 1-pi.sqrt()*a.erf()/(2*a)
shape=glen(rc)
A=v*t/(2*R)
res=(1+pi.sqrt()/2*A.log())/A
ex=2*t*G*atom**2/(pi.sqrt()*hb*R)
show("Rb separation m, CSL path factor, DP path lower",v*t,shape,1-res)
def contrast(name,d):
    loss=-(-d).expm1()
    show(name+' exponent, contrast loss, ratio to .018',d,loss,loss/B('.018'))
    assert loss<B('1e-12')
contrast("CSL",2*t*N**2*lam*shape)
contrast("independent",2*t*N*lam*shape)
contrast("DP",ex*(1-res).union(B(1)))
show("CSL illustrative one-bin 1.8 pp loss rate at rC=100nm, same at 10um",-B('.982').log()/(2*t*N**2*shape),-B('.982').log()/(2*t*N**2*glen(B('1e-5'))))
# Internal-state clock in optional rest-energy extension.
dm=planck*B('6.835e9')/299792458**2
show('Rb illustrative dm kg, 21s CSL exponent, DP exponent, independent exponent',dm,21*lam*(dm/u)**2/2,21*G*dm**2/(2*pi.sqrt()*hb*R),0)
# Rounded outward stresses from the accompanying conditional mechanical screen.
bead("LPF envelope CSL 4e-9",n*n*B('4e-9')*hb**2/(2*rc**2),True)
bead("LPF envelope independent .005",n*B('.005')*hb**2/(2*rc**2),False)
Dmin=B('5e-11')
Rmin=B('49e-15')
assert 2**14*Dmin>2*r
bead("LPF envelope DP 49 fm packing",G*hb*m*16*u*(1/(6*pi.sqrt()*Rmin**3)+250*14/Dmin**3),True)
