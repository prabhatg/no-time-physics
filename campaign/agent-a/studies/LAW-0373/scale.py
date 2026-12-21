"""Boundary map and matched finite static gate checks with Arb."""
from kernel import A,pi,root,eval4,shift,reduced
pair=2*A('.510999')**2/A('1.42e9')**2
crab=A('2.5e-20')
M=A('1.22089e19')
def report(name,*xs):print(name,*[x.str(11) if isinstance(x,A) else x for x in xs],flush=True)
K=pi/54/root*(pi/24)**(-A(7)/4)*(A(7)/4).gamma()
report('pair and K',pair,K)
for c,d in [(5,pair),(7,crab)]:
    U=48*pi*d/c
    report('route, a ceiling at unit shell, R proper leading',c,U,(c/(16*pi**2*d))**(A(1)/6))
    for i in (5,7,9):
        a=A(1)/10**i
        cap=(U/a).sqrt()
        report('a, conditional L, GeV, inverse, alpha1 ppm, Gcos, signed pulsar pass',a,cap,cap*M,1/cap,-4*a*10**6,1-2*a,int(4*a<=A('35e-6')))
        assert cap<1 and 4*a<A('43e-6')
        assert abs(cap/(A('8.84e-7' if c==5 else '2.32e-7')*10**((i-5)//2))-1)<A('.02')
        if i==5:assert 1/cap>570249
    report('maximum a at L=1/570249',U*570249**2)
Rf=(K/(6*pi*pair))**(A(1)/3)
Ro=32*K/A('43e-6')
report('forward leading R pair, orbit, ratio',Rf,Ro,Rf/Ro)
assert abs(Rf/Ro-1)<A('.2')
def forward(r):
    n=r**4
    f,b,c,H=[eval4(n,1,v) for v in ['f','b','c','H']]
    E=(b*b-f*c)/f**2
    gamma=b/f-1
    drag=E*f/(H+4*shift(n,1))
    a1=8*(drag-1)-4*(gamma-1)
    g=(1+gamma)**2/2-2*drag
    V=2*(E-drag)
    delta=(7*g-8*V)/(48*pi*r**2)
    report('forward R alpha1 ppm g0 V signed delta ratio to leading, orbit pair',r,a1*10**6,g,V,delta,-delta*6*pi*r**3/K,int(abs(a1)<A('43e-6')),int(delta> -pair))
    assert abs(-delta*6*pi*r**3/K-1)<A('.02')
    if r==600000: assert abs(a1)<A('43e-6') and delta> -pair
for r in [500000,570249,600000]:forward(r)
def proper(r):
    n=r**4
    x,y=(reduced(n,j,-6) for j in [0,1])
    J=x/(x-y)
    assert 0<J<1
    def blend(k):return (1-J)*reduced(n,0,k)+J*reduced(n,1,k)
    a=2*blend(-8)/blend(None)
    ratio=a*pi*n/3
    D=a/(48*pi*r**2)
    report('proper R a ratio to leading, signed shifts, orbit pair Crab',r,a,ratio,-5*D,7*D,int(4*a<A('43e-6')),int(5*D<pair),int(7*D<crab))
    assert abs(ratio-1)<A('.02')
    if r in (256,2048):assert (5*D<pair)==(7*D<crab)==(r==2048)
for r in [256,512,1024,2048]:proper(r)
# Free oscillator bath UV contribution for a sharp wave-number sphere.
for L in (A('1e-7'),A('1e-6')):
    # Vacuum energy of one luminal degree, in Mpl units. Variance per unit static response at omega=Lambda.
    report('L, zero point, omega/2 coth(omega/2T) at T=Lambda/10',L,L**4/(16*pi**2),L/2/A(5).tanh())
# Exploratory BPS power-counting stress test. eta=1/2 is a choice.
for c,d in [(5,pair),(7,crab)]:
    # a^2/(1-a/2) < C
    C=1536*pi**2*d/c
    limit=(C+C**2/16).sqrt()-C/4
    report('half BPS a limit alpha1 ppm R leading',limit,4*limit*10**6,(3/(pi*limit)).sqrt().sqrt())
for r in (64,128,256,2048):
    n=r**4
    x,y=(reduced(n,j,-6) for j in [0,1])
    J=x/(x-y)
    def blend(k):return (1-J)*reduced(n,0,k)+J*reduced(n,1,k)
    a=2*blend(-8)/blend(None)
    bps=(a/(8*pi*(1-a/2))).sqrt()
    D=a*bps**2/(192*pi)
    report('R a simple/BPS half-BPS GeV, negative and positive shift, pass',r,a,1/(r*bps),M*bps/2,-5*D,7*D,int(5*D<pair),int(7*D<crab))
