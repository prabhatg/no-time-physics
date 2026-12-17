from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat
ctx.prec=180
M=A('2.435e18');G=A('1555848.307');p=A('9059.32')/2
pi=A.pi();e=A('.5');f=(A('.938272')*M).sqrt();al=A('.06')
gs=4*pi*al;d=al/(2*pi*f);rho=e*G**4;H=(rho/3).sqrt()/M
n=rho/p;xi=6*pi*pi*n/(2*p)**3
s=n/H*5*d**4*p**2/(12*pi)
a=n/H*6*al*d*d/24
b=n/H*al*d*d/6*(2*A(3).log()-A('.75'))
# integral of (1-x+x²)²/[x(1-x)] = 1/x+1/(1-x)-2+x-x²
def primitive(x):
    return (x/(1-x)).log()-2*x+x**2/2-x**3/3
mult=n/H*al*d*d*3/8*(primitive(A('.75'))-primitive(A('.25')))
def show(tag,*arr):print(tag,*[A(v).str(10) for v in arr])
show('rho H n Xi gs²',rho,H,n,xi,gs)
show('aa ag aq aggg',s,a,b,mult)
for m in [A(0),mult]:
    ev=((m-a)+((m-a)**2+8*a*b).sqrt())/2
    show('multiplication eigenvalue',m,ev)
for h in [A(1),A('.1'),A('.01')]:
    for w in [A(1),A('.1')]:
        Z=h*xi/w
        upper=(h*s/3+18*h*b/Z)*(h*s*Z/24).exp()+36/Z
        show('h w parent_only_all_time',h,w,upper)
        if h>A('.5') and w>A('.5'):assert upper<A('3.4e-7')
    for eta in [A(1),A('.3')]:
        # r is the visible fraction of angular energy, y fraction of original number in color.
        cap=(3*eta**2/gs*p**4/(h*rho)).root(4)
        show('h eta cap_at_full one_way_max_energy_share',h,eta,cap,cap**4)
        for r in [A('.5'),A('.95'),A('.99')]:
            y=cap*r**A('.75')
            show('r maxY minPcolor_GeV maxPa_GeV',r,y,p*r/y,p*(1-r)/(1-y))
            if h>A('.5') and r>A('.9'):assert y<A('.005')
# Hypothetical 95% conversion by two-body color channel. If all surviving a remain decoupled afterwards.
for g in [A('106.75'),A('187.25')]:
    r=A('.95')
    T=(30*r*rho/(pi*pi*g)).root(4)
    entropy=(2*pi*pi/45)*g*T**3
    ma=A('3.72875e-12');cdm=A('4.4e-10')
    Y=A('.995')*n/entropy
    keep=A('.00151')*cdm/ma*entropy/n
    pnr=p*(1-r)/A('.995')
    nu=ma*A('1e9')/(pnr/T*(A('10.75')/g).root(3))
    show('g T Y_min fractionMin maxNumberAtPrior meanNR_Tnu_eV_floor',g,T,Y,Y*ma/cdm,keep,nu)
    assert Y*ma/cdm>A('.67')
# Positive-current inequalities using exact fixed coefficients.
x,y,z,t,Z,w=Reals("x y z t Z w")
def check(label,expected,*conds):
    s=Solver();s.add(*conds)
    assert s.check()==expected
    print(label,expected)
check('quark_lid',unsat,t>=0,t<=1,t*(1-t)>1/4)
check('pair_source_bound',unsat,x>=0,x<=1,y>=0,x+y<=1,z>=0,
      (x-y/16)*(x+y/16+z*y/8)>1+z*y/8)
check('equilibrium_reverse',unsat,t>=0,t>=1/2,Z>0,w>0,
      Z*w*(1-t)**2==t**2*(1+Z)*(1+w))
check('hard_cascade_without_softening',unsat,y<=.005,x>=.95,1-x>=1-y)
check('spectrum_escape',sat,x==.95,y==.001,t*(1-y)==1-x,t>0,t<.051)
# Monokinetic differential comparison over Δs=160 with arbitrary energy-conserving color reshuffling.
dt=160*H/(2*p)
ceiling=A('1e-10')
for width in [A(1),A('.1')]:
    Z=xi/width
    L=s*Z/8+a+mult*(1+Z*ceiling/16)
    assert L>b
    for initial in [A(0),A('1e-12')]:
        top=initial*(L*dt).exp()+s*((L*dt).exp()-1)/L
        assert top<ceiling
        if initial==0:assert top<A('5e-20')
        show('short width dtH L seed upper',width,dt,L,initial,top)
