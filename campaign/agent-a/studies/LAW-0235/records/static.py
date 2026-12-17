"""Static, areal, test-limit calibration challenge. Dimensionless phase units."""
from flint import arb as A,ctx
from z3 import Reals,SolverFor,sat,unsat,Or
ctx.prec=144
p=A('.0086543123993')
gamma=(2+p)/(4-p)
R=[A(1000000)*2**i for i in range(3)]
def x(r):return r/(1-2/r).sqrt()
def slow(r):return 1/(r-2)
def freq(r):return 1/r.sqrt()**3
def light(a,b,g):
    # Integrate coefficients through cubic order. Tail <= geometric bound.
    T=b-a+(1+g)*(b/a).log()+(3+2*g+3*g**2)/2*(1/a-1/b)
    T+=(5+3*g+3*g**2+5*g**3)/4*(1/a**2-1/b**2)
    return T+A(0,((b-a)*(2/a)**4/(1-2/a)).upper())
def schwarz(a,b):return b-a+2*((b-2)/(a-2)).log()
def residual(a,b,g):return light(a,b,g)-(x(b)-x(a))
def show(*items):
    print(*(f'{float(v):.12g}' if isinstance(v,A) else v for v in items))
print('p, gamma',p,gamma)
for r in R:
    h=slow(r)
    assert (x(r)*h/(1+2*h)**A('1.5')).contains(1)
    assert ((x(r)*freq(r))**2-h).contains(0)
    show('r x v² ωφ',r,x(r),h,freq(r))
print('Bounds on one-way radial phase residual')
for g in [A(1),gamma]:
    for a,b in zip(R,R[1:]):
        diff=residual(a,b,g)
        assert abs(diff/((1+g)*A(2).log())-1)<A('1e-5')
        if g==1:assert light(a,b,g).contains(schwarz(a,b))
        print(diff)
print('Identifiability at constant phase. All numbers below are nominal.')
for a,b in zip(R,R[1:]):
    gap=schwarz(a,b)-light(a,b,gamma)
    threshold=gap/A('4.2815515655446')
    # first-order radius fluctuations from independent equal mean Poisson counts
    N=(x(a)**2+x(b)**2)/(9*threshold**2)
    show('a, gap, max phase rms (one-way), K per ring with exact phase',a,gap,threshold,N)
    show('if both phase and length use half of variance: maximum one-way rms, K',threshold/2**A('.5'),2*N)
    show('fractional bound if both radius errors arbitrary signs share threshold',threshold/(x(a)+x(b)))
print('Hidden spatial-gain rival. Infer coordinates from light time assuming GR.')
for r in R[1:]:
    T=light(R[0],r,gamma)
    a=R[0]
    lo,hi=r-2,r
    for _ in range(50):
        mid=(lo+hi)/2
        d=schwarz(a,mid)-T
        if d>0:hi=mid
        elif d<0:lo=mid
        else:break
    assert schwarz(a,lo)<T and schwarz(a,hi)>T
    bracket=lo.union(hi)
    gain=(x(bracket)/x(r))**3
    assert gain<1 and gain>A('.999998')
    drift=freq(bracket)/freq(r)-1
    assert drift>A('1e-7')
    show('r, inferred shift, mark gain-1, fractional phase frequency excess',r,bracket-r,gain-1,drift)
print('Conformal impostor, lambda=-1/2')
for r in R:
    # sigma = d ln conformal factor/d ln r
    h=slow(r)
    sig=-A('.5')/r*(1-R[0]/r)*(3*R[0]/r-1)
    other=(h+sig)/(1+sig)
    val=(1-(1+sig)**2*(1-2*gamma/r))*(1+2*other)/(2*other)
    if r==R[0]:assert (other-h).contains(0) and (val-gamma).contains(0)
    if r==R[1]:assert other/h<A('.88') and val>A('.71')
    show('r v² ratio local gamma',r,other/h,val)
print('Z3')
def test(name,want,*f):
    z=SolverFor("QF_NRA")
    z.add(*f)
    got=z.check()
    print(name,got)
    assert got==want
v,t,u,h,j,o,n,d,l,a,b,c,e,k=Reals("v t u h j o n d l a b c e k")
test('local radial optical derivative invariant',unsat,1+j>0,h<1,(1+j)*o==h+j,
     (1+j)*b==a,a>0,b>0,(1-o)*a!=(1-h)*b)
test('timelike measurement fixes dilation slope',unsat,h<1,1+j>0,(1+j)*h==h+j,j!=0)
test('common record scale',unsat,k>0,v>0,t>0,l>0,v==k*u,n==v**3*l**3,
     Or(v*t!=u*(k*t),n!=u**3*(k*l)**3))
test('unresolved proper time and distance',sat,k==2,v==2,u==1,l==1,t==1,
     v*t==u*(k*t),v**3*l**3==u**3*(k*l)**3,k*t!=t,k*l!=l)
test('mass normalization',unsat,u>0,u<1/3,h>0,h*(1-2*u)==u,
     (1+2*h)*u!=h)
test('same local light and slow response fixes gamma',unsat,h>0,h<1,
     a*(1+2*h)==1+2*h-2*v*h,b*(1+2*h)==1+2*h-2*u*h,
     (1-h)**2*a==(1-h)**2*b,v!=u)
test('redshift from static phase alone absent',unsat,t>0,l>0,a>0,b>0,a*v==b*u,v*a*t!=u*b*t)
print('Follow-up at source compactness 2.12e-6')
Rsource=1/A('2.12e-6')
r0=2*Rsource
for a,b in [(r0,2*r0),(2*r0,4*r0)]:
    U,V=1/a,1/b
    Z=((1-2*U)/(1-2*V)).sqrt()
    # ν_b/ν_a by a static proper clock. The scalar phase ratio on the same pulses is one.
    show('r0 units, redshift 1-Z, apparent shift versus scalar phase',a/r0,1-Z,A(0))
    show('orbits and optical sensitivity',freq(a),freq(b),schwarz(a,b)-light(a,b,gamma))
    assert Z<1 and abs((1-Z)/(U-V)-1)<A('1e-5')
# optically calibrated ideal cell charge cost at v≈1/M in the near zone.
print('Test stress example. M/Planck length factor multiplies the energy fraction.')
# local tiny cell x/r=1e-5, N=1e15. Compare shell stress to M/r³ at outermost site.
# 8π G ρprobe r³/M = (6π N/angle³)(ℓ_P/M)² /A.
factor=6*A.pi()*A('1e15')/A('1e-5')**3/(1-2/r0).sqrt()
show('upper stress coefficient, minimum M/Planck length for 1e-6 ratio',factor,(factor/A('1e-6')).sqrt())
