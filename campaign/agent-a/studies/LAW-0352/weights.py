"""Bulk one-loop model, signed curvature, thermal and timing screens."""
from math import pi,sqrt,log10
from fractions import Fraction as F
from flint import arb,ctx
ctx.prec=192
def weight(sign,dim,tr):return sign*dim,sign*(dim-6*tr)
W=weight(-1,2,F(2,4));D=weight(-1,4,F(4,4))
V=tuple(a+b for a,b in zip(weight(1,4,1),weight(-2,1,0)))
assert W==(-2,1) and D==(-4,2) and V==(2,-4)
print('signed V C Weyl Dirac vector',W,D,V)
print('RH extra xi V C sharp-ratio exp-ratio required-xi-sharp')
for n,d in [(0,0),(3,0),(3,1),(0,4)]:
    for x in [0,F(1,24),F(1,6)]:
        H=weight(1,1,x)
        v,c=[(45+n+d)*W[j]+12*V[j]+4*H[j] for j in (0,1)]
        assert c==1+n+d-24*x and v==-62-2*n-2*d
        print(n,d,x,v,c,*['%.10g'%q for q in (c/(12*pi),c/(12*sqrt(2)*pi),(1+n+d-4*pi/3)/24)])
print('sharp target',4*pi/3,'A1 for C=4',pi/3,'fractional deficit',1-3/pi)
print('inflation sign translated',4+24*10000)
for nr in (0,3):
    feasible=[]
    for w in range(81):
        for g in range(81-w):
            s=62+2*nr+2*w-2*g
            if s<0:continue
            minimum=1+nr-4+s+w-4*g
            if minimum>0:feasible.append((s+w+g,s,w,g,minimum))
    print('least stable V=0 (cost,s,w,g,Cmin)',nr,min(feasible))
    print('least V=0 with Cmin>target',nr,min(x for x in feasible if x[-1]>4*pi/3))
def obs():
    # dimensionless rho_Lambda G^2 using ordinary Planck units
    h=67400/3.085677581491367e22
    value=3*.685*(h*5.391247e-44)**2/(8*pi)
    print('rho G^2 target %.10g'%value)
    for w in [3,4,1000,10**10]:
        b=arb(31)-90*arb('.000001')
        bound=9*b/(2*(2401+b*w))
        print('threshold floor',w,'%.10g'%float(bound.mid()))
        if w<=4: assert bound>arb('.055')
    print('critical fields %.8g'%(4.5/value-2401/30.99991))
    print('minimal light floors RH and RH+1',9*68/(4*16),9*70/(4*25))
    print('pulsar central and quoted error per yr',-1e-13,9e-13)
    e=2.408e-5/(2-2.408e-5)
    derivative=-2*e/(1-e)*h*31557600
    print('Cassini cap drift %.9g, absolute central/width %.6g, interval includes zero'%(derivative,1/9))
    assert -1e-13-9e-13<derivative<0<-1e-13+9e-13
    print('scalar decision RETIRE')
    # ideal Fermi gas, two helicities incl antiparticle
    r=(10.75/106.75)**(1/3)
    # 3/11 n_gamma neutrino+antineutrino, T_gamma=2.7255 K
    T=2.7255*8.617333262e-5
    ng=2*1.202056903159594/pi**2*(T/1.973269804e-5)**3
    n=ng*3/11*r**3
    rhoCrit=10536.7 # eV/cm^3 divided by h^2
    mass=1000.
    Omega=mass*n/rhoCrit
    print('T/Tnu, n/cm3, early extra Neff, Omega h2, tuned eV',*('%.8g'%x for x in (r,n,r**4,Omega,.120*mass/Omega)))
    assert Omega>.122 and 0<1.25
    for m in (mass,.120*mass/Omega):
        znr=m/(3.151*T*r*(4/11)**(1/3))-1
        eq=(.0224+m*n/rhoCrit)/(2.473e-5*(1+.2271*3.046))-1
        print('mass, zNR, approx equality z, velocity at equality',*('%.9g'%x for x in [m,znr,eq,(1+eq)/(1+znr)]))
    print('zero nongravitational scattering by assumption, Bullet screen only')
obs()
