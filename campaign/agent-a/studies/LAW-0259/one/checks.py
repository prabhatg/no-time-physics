from flint import arb as A,ctx
import z3 as z
b,c,x,u,w,h,l,q,j=z.Reals("b c x u w h l q j")
def test(name,want,*args):
    s=z.Solver();s.add(*args);assert s.check()==want
    print(name,want)
test("light",z.unsat,b>=0,c>=0,x>=1,x<=3,b+c*x>b+3*c)
test("heavy",z.unsat,b>=0,c>=0,x>=3,3*(b+c*x)>(b+3*c)*x)
test("fast",z.unsat,b>=0,c>=0,b+3*c<=.018,u>=1.02,u<=35*(b+3*c))
test("reverse",z.sat,b<0,c>0,b+3*c==.018,b+c>0)
test("aligned",z.unsat,x*x+u*u==1,x==1,u!=0)
test("unit",z.sat,x*x+u*u==1,h==1,x==-1)
test("mismatch",z.unsat,x*x+u*u==1,x==1,x*h-u*w==1,h<1)
test("slope",z.unsat,j>=1.e-6,l>=.00000065,2*j*l<=2.1e-15)
test("shape",z.sat,j==.001,l==.001,h>0,h<1e-8,2*j*l*h==1.98e-15)
for ctx.prec in (160,256):
    def show(label,*args):print(ctx.prec,label,*(v.str(11) for v in args))
    M=A("2.435e18"); f=(M*A(".938272")).sqrt()
    mu=A(".018");pi=A.pi()
    r2=mu*f**4/(24*M*M*(1-mu*f*f/(4*M*M)))
    Hmax=2*pi*A("2.2e-9").sqrt()*r2.sqrt()*mu
    Gmax=(A(3).sqrt()*M*Hmax).sqrt()
    Nmax=A('26.077')+(Gmax/1500).log()
    Nmin=(A(3).log()/2+A(1)/2-A(3)/128)/mu
    show('radial_rstar_H_G_Nrad_N8',r2.sqrt(),Hmax,Gmax,Nmax,Nmin)
    assert r2.sqrt()*8<f and Nmax<35 and Nmin>56
    G=A('1552498.7','.1');a=A('.002022243','.000000001');H=G**2/(A(3).sqrt()*M)
    L=3*H**2*a
    y=A('.001');cond=A('.001')
    eta=L/(2*y*cond)
    rival=2*1000*A('1e-6')/(f*L)
    stress=4*(G/(4*pi*f))**2/eta
    m=y*f*(1+eta)
    show('slope_minTripletRatio_eta_mass_shellRatio',L,rival,eta,m,stress)
    assert rival>600 and stress>26
    # Two Dirac color triplets, nominal one-loop prefactor without logs
    loop=24*m**4/(64*pi**2*G**4)
    show('loop_relative_high_decoupling',loop,A(4)/7*(A('10.75')/A('106.75'))**(A(4)/3))
    assert loop>A('.03')
