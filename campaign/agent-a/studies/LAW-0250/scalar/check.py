from flint import arb as a,ctx
from z3 import Reals,Solver,sat,unsat
from math import comb
for bits in [112,172]:
    ctx.prec=bits
    D=sum((-1)**(5-j)*comb(5,j)*j**4*a(j*j).log() for j in range(1,6))/625
    A=a(1500)**4
    span=a('4.87e18')
    pi=a.pi()
    G=(32*64*pi**2*A/D).sqrt().sqrt()/span
    k2=G*(2*A).sqrt()
    frac=32*(k2**2/(4*pi**4)+k2*k2.sqrt()*G*span/(8*pi**3))/A
    print(bits,'D, g cap, linear yield cap N<=32',D,G,frac)
    assert G<a('8.60e-15') and frac<a('1e-19')
    print('barrier ratio N=16 L=1 and N=16 L=4',24/(32*pi*pi),384/(32*pi*pi))
    assert 384/(32*pi*pi)>a('1.21')
    # For |h|=10, tree potential relative to K, using v>10^6 and F<3000
    r=a('30000')/span
    V=2*A*(2*r+r*r)**2/a(10)**12
    shift=24/(32*pi*pi)
    assert V<a("1e-25") and shift>a(".075")
    def plateau(h,N,L):
        z=a(h).tanh()**2
        return N*L*L/(32*pi*pi)*(z*z*(z.log()-a(3)/2)+a(3)/2)
    print('tree cap at ten widths, vacuum at 8 and 10',V,plateau(8,16,4),plateau(10,16,1))
    assert plateau(8,16,4)<a('1e-6') and plateau(10,16,1)<a('1e-9')
    assert plateau(8,32,8)<a('6e-6')
ctx.prec=100
pi=a.pi()
for L in (1,2,4,8):
    # Monotone factors enclosed by interval arguments. Above 8, p²√(1+p²) < 2p³.
    s=(pi*(L*L-a(1)/4).sqrt()).cosh()**2
    E=a(0)
    for i in range(8192):
        p=a(2*i+1,1)/2048
        w=(1+p*p).sqrt()
        E+=p**2*w*s/(pi*L*w).sinh()**2
    b=2*pi*L
    tail=18*s*(-8*b).exp()*(512/b+192/b**2+48/b**3+6/b**4)
    cap=(E/1024+a(0,1)*tail)*L**2/pi**2
    print('fixed efficiency per species L',L,cap)
    assert cap>a('.0058') and cap<a('.023')
    if L==1:assert cap*16*a('.118')>a('.01')
def test(tag,*eq,yes=False):
    s=Solver()
    s.add(*eq)
    r=s.check()
    print(tag,r)
    assert r==(sat if yes else unsat)
v,e,h,k,t,z=Reals('v e h k t z')
test('barrier',v>=1.21,e>=0,h*h+e+v<=1.000001)
test('quartic residual',v>32,h>=v,e>=h,e<=32)
test('subtracted transit',v==0,e==.1,h>0,h*h+e+v==1,yes=True)
test('vacuum inversion',v>=.075,h<=1e-20,e>=0,e<=1e-9,v<=h+e)
test('kinetic support',v>=0,e>=0,h*h+e+v==1,e>1)
test('counterterm rival',k==1,t==1.2,z==1.2,v==t-z,k>=v,yes=True)
